"""Sends the newest processed TestFlight build to App Review, without a sign-in
to App Store Connect. Runs in Codemagic with the key of the "ZORYX team"
integration:  $(head -1 $(which app-store-connect) | cut -c3-) tool/app_store_submit.py

APP_ID       Apple ID of the app
RELEASE      MANUAL | AFTER_APPROVAL, only for a version created here
REVIEW_NOTE  added once to the notes for the reviewer
NOTES_JSON   optional file {locale: what's new}; "en-US" is the fallback
"""
import json
import os
import sys
import time

from codemagic.apple.app_store_connect import AppStoreConnectApiClient

E = os.environ
APP = E['APP_ID']


def secret(name):
    # Codemagic may store a pointer (@file:, @env:) instead of the value.
    v = E[name].strip()
    if v.startswith('@file:'):
        v = open(os.path.expanduser(v[6:]), encoding='utf-8').read()
    elif v.startswith('@env:'):
        v = E[v[5:]]
    if '\\n' in v and '\n' not in v:
        v = v.replace('\\n', '\n')
    return v.strip()


API = 'https://api.appstoreconnect.apple.com/v1'
key = secret('APP_STORE_CONNECT_PRIVATE_KEY')
if 'PRIVATE KEY' not in key:
    raw = E['APP_STORE_CONNECT_PRIVATE_KEY']
    sys.exit(f'unknown key format: {len(raw)} characters, {raw.count(chr(10))} line breaks, starts with @: {raw[:1] == "@"}')
s = AppStoreConnectApiClient(secret('APP_STORE_CONNECT_KEY_IDENTIFIER'),
                             secret('APP_STORE_CONNECT_ISSUER_ID'),
                             key).session


def get(path, **params):
    return s.get(API + path, params=params).json()


def body(kind, id=None, attributes=None, **rel):
    d = {'type': kind}
    if id:
        d['id'] = id
    if attributes:
        d['attributes'] = attributes
    if rel:
        d['relationships'] = {k: {'data': {'type': t, 'id': i}} for k, (t, i) in rel.items()}
    return {'data': d}


def patch(kind, id, attributes=None, **rel):
    return s.patch(f'{API}/{kind}/{id}', json=body(kind, id, attributes, **rel))


def post(kind, attributes=None, **rel):
    return s.post(f'{API}/{kind}', json=body(kind, None, attributes, **rel)).json()['data']


def submissions():
    return get('/reviewSubmissions', **{'filter[app]': APP, 'filter[platform]': 'IOS'})['data']


def state(x):
    return x['attributes'].get('state')


def version_state(id):
    return get(f'/appStoreVersions/{id}')['data']['attributes']['appVersionState']


builds = get('/builds', **{'filter[app]': APP, 'filter[expired]': 'false', 'sort': '-uploadedDate',
                           'include': 'preReleaseVersion', 'limit': 1})
build = builds['data'][0]
number = builds['included'][0]['attributes']['version']
print(f"build {number} ({build['attributes']['version']}) {build['attributes']['processingState']}")
if build['attributes']['processingState'] != 'VALID':
    sys.exit('Apple has not processed the build yet')

if any(state(x) in ('WAITING_FOR_REVIEW', 'IN_REVIEW') for x in submissions()):
    sys.exit('A version is already with App Review, left alone')

live = ('READY_FOR_DISTRIBUTION', 'REPLACED_WITH_NEW_VERSION', 'REMOVED_FROM_SALE')
versions = get(f'/apps/{APP}/appStoreVersions', **{'filter[platform]': 'IOS'})['data']
current = next((v for v in versions if v['attributes']['appVersionState'] not in live), None)
if current is None:
    current = post('appStoreVersions',
                   {'platform': 'IOS', 'versionString': number, 'releaseType': E.get('RELEASE', 'MANUAL')},
                   app=('apps', APP), build=('builds', build['id']))
    print('created version', number)
else:
    if current['attributes']['versionString'] != number:
        sys.exit(f"open version is {current['attributes']['versionString']}, the build is {number}")
    print('version', number, version_state(current['id']))
    try:
        patch('appStoreVersions', current['id'], build=('builds', build['id']))
    except Exception as error:
        if 'returned 403' in str(error):
            sys.exit('The API key may not submit: it needs the App Manager role')
        # A version held by a rejected submission is locked: take that one back.
        print('locked, taking back the old submission:', str(error)[:300])
        for x in submissions():
            if state(x) in ('UNRESOLVED_ISSUES', 'READY_FOR_REVIEW'):
                patch('reviewSubmissions', x['id'], {'canceled': True})
        for _ in range(40):
            if version_state(current['id']) != 'READY_FOR_REVIEW':
                break
            time.sleep(3)
        print('version is now', version_state(current['id']))
        patch('appStoreVersions', current['id'], build=('builds', build['id']))
VERSION = current['id']
print('build attached:', get(f'/appStoreVersions/{VERSION}/build')['data']['attributes']['version'])

if E.get('NOTES_JSON'):
    notes = json.load(open(E['NOTES_JSON'], encoding='utf-8'))
    for loc in get(f'/appStoreVersions/{VERSION}/appStoreVersionLocalizations')['data']:
        name = loc['attributes']['locale']
        patch('appStoreVersionLocalizations', loc['id'], {'whatsNew': notes.get(name, notes['en-US'])})
        print('what is new:', name, '' if name in notes else '(English)')

if E.get('REVIEW_NOTE'):
    detail = get(f'/appStoreVersions/{VERSION}/appStoreReviewDetail').get('data')
    # The notes may hold a test account: never print them.
    old = (detail or {}).get('attributes', {}).get('notes') or ''
    if detail and E['REVIEW_NOTE'] not in old:
        patch('appStoreReviewDetails', detail['id'], {'notes': (E['REVIEW_NOTE'] + '\n\n' + old).strip()[:4000]})
        print('note for the reviewer added')

target = next((x for x in submissions() if state(x) in ('UNRESOLVED_ISSUES', 'READY_FOR_REVIEW')), None)
if target is None:
    target = post('reviewSubmissions', {'platform': 'IOS'}, app=('apps', APP))
items = get(f"/reviewSubmissions/{target['id']}/items", include='appStoreVersion')['data']
held = [(i.get('relationships', {}).get('appStoreVersion', {}).get('data') or {}).get('id') for i in items]
if VERSION not in held:
    post('reviewSubmissionItems', reviewSubmission=('reviewSubmissions', target['id']),
         appStoreVersion=('appStoreVersions', VERSION))
patch('reviewSubmissions', target['id'], {'submitted': True})
time.sleep(5)
end = get(f"/reviewSubmissions/{target['id']}")['data']
print('SUBMISSION', end['id'], state(end), '| version', version_state(VERSION))
if state(end) not in ('WAITING_FOR_REVIEW', 'IN_REVIEW'):
    sys.exit('not submitted')
