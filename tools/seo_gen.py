#!/usr/bin/env python3
"""Generates static, crawlable landing pages (cs/en/ru/uk) for the game into public/<lang>/index.html."""
import json, os, sys

OUT = sys.argv[1]
BASE = 'https://gta-2-racing.web.app'
LANGS = ['cs', 'en', 'ru', 'uk']
LOC = {'cs': 'cs_CZ', 'en': 'en_US', 'ru': 'ru_RU', 'uk': 'uk_UA'}

T = {
 'cs': dict(
  title='ÚSTÍ – Město andělů | Hra ve stylu GTA zdarma, bez stahování – PC, mobil, gamepad',
  desc='Akční hra ve stylu GTA ze skutečného Ústí nad Labem. Zdarma a bez stahování přímo v prohlížeči na PC i mobilu, s podporou gamepadu. Auta, letadla, honičky, závody, zombie a 49 misí. Zkrať si čekání na GTA 6.',
  kw='hra ve stylu GTA, GTA Ústí, GTA zdarma, GTA online v prohlížeči, hra jako GTA, GTA 6, open world hra zdarma, hra bez stahování, hra na mobil, hra na PC, hra s gamepadem, Ústí nad Labem hra, česká hra',
  h1='ÚSTÍ – Město andělů',
  sub='Česká akční hra ve stylu GTA. <b>Zdarma</b>, <b>bez stahování</b>, na <b>PC</b>, <b>mobilu</b> i s <b>gamepadem</b>.',
  play='▶ HRÁT ZDARMA', note='Spustí se hned v prohlížeči – nic se neinstaluje.', dl='💻 Verze pro Windows (.exe) – nejvyšší grafika',
  h_what='Co je ÚSTÍ – Město andělů?',
  what='Otevřený svět podle skutečného <b>Ústí nad Labem</b> a okolí – Děčín, Teplice, Most, Litoměřice a celý Ústecký kraj. Jezdíš autem, létáš letadly nad městem, plníš mise, závodíš a utíkáš policii. Hra běží přímo v prohlížeči, takže ji spustíš za pár vteřin na počítači, telefonu i tabletu. Zatímco celý svět čeká na <b>GTA 6</b>, tady můžeš hrát hned a zadarmo.',
  h_feat='Co tě čeká',
  feat=['🚗 Desítky aut, tuning, nitro, drift a garáž s prohlídkou auta',
        '✈ Letadla: sportovní, dopravní, stíhačky a futuristický Koncept Z',
        '🎯 49 misí, pouliční závody, honičky s policií a vzdušné souboje',
        '🧟 Zombie režim pro dva (řidič + střelec)',
        '🌐 Online souboje 1v1 a 2v2',
        '📻 Rádio s vlastní hudbou a den/noc ve městě'],
  h_ctl='Ovládání', ctl_rows=[
   ('📱 Mobil', 'Auto: ▲ ▼ ◀ ▶ a NITRO. Letadlo: joystick dopředu = nos dolů, k sobě = nos nahoru, do boku = náklon.'),
   ('💻 PC', 'Auto: šipky / WASD, mezerník = nitro. Letadlo: ↑ nos dolů, ↓ nos nahoru, ← → náklon, W/S rychlost, mezerník střelba.'),
   ('🎮 Gamepad', 'Letadlo: levá páčka jako knipl. R1 = kulomet nebo laser, R2 = rakety, L1 = bomby, L2 = klamné cíle, A = rychleji.')],
  h_faq='Časté otázky', faq=[
   ('Je hra opravdu zdarma?', 'Ano. Hra je zdarma a nemusíš nic stahovat ani instalovat.'),
   ('Funguje na mobilu?', 'Ano, na Androidu i iPhonu přímo v prohlížeči. Grafiku si přizpůsobíš v nastavení.'),
   ('Můžu hrát s ovladačem?', 'Ano, podporujeme gamepady (Xbox, PlayStation a další) – auto i letadlo.'),
   ('Je to GTA?', 'Ne. Je to samostatná česká hra inspirovaná žánrem open-world akčních her jako GTA, odehrává se v Ústí nad Labem.')],
  disc='ÚSTÍ – Město andělů je nezávislá hra. Není spojená s Rockstar Games ani se sérií Grand Theft Auto; GTA je ochranná známka jejího vlastníka a je zde uvedena jen pro popis žánru.',
  langs='Jazyk'),
 'en': dict(
  title='ÚSTÍ – City of Angels | Free GTA-style game, no download – PC, mobile, gamepad',
  desc='A GTA-style action game set in the real Czech city of Ústí nad Labem. Free, no download – play in your browser on PC or mobile, with gamepad support. Cars, planes, police chases, races, zombies and 49 missions. Something to play while you wait for GTA 6.',
  kw='GTA style game, free GTA-like game, GTA browser game, game like GTA, GTA 6, free open world game, no download game, mobile browser game, PC browser game, gamepad browser game, Czech game',
  h1='ÚSTÍ – City of Angels',
  sub='A Czech action game in the style of GTA. <b>Free</b>, <b>no download</b>, on <b>PC</b>, <b>mobile</b> and with a <b>gamepad</b>.',
  play='▶ PLAY FREE', note='Starts instantly in your browser – nothing to install.', dl='💻 Windows version (.exe) – max graphics',
  h_what='What is ÚSTÍ – City of Angels?',
  what='An open world based on the real city of <b>Ústí nad Labem</b> and the surrounding region – Děčín, Teplice, Most, Litoměřice and more. Drive cars, fly planes over the city, take on missions, race and escape the police. The game runs right in your browser, so it starts in seconds on a computer, phone or tablet. While the world waits for <b>GTA 6</b>, you can play this one now, for free. (The in-game text is in Czech.)',
  h_feat='What you get',
  feat=['🚗 Dozens of cars, tuning, nitro, drifting and a garage viewer',
        '✈ Planes: sport plane, airliner, fighter jets and the futuristic Koncept Z',
        '🎯 49 missions, street races, police chases and dogfights',
        '🧟 Two-player zombie mode (driver + gunner)',
        '🌐 Online 1v1 and 2v2 battles',
        '📻 In-game radio and a day/night cycle'],
  h_ctl='Controls', ctl_rows=[
   ('📱 Mobile', 'Car: ▲ ▼ ◀ ▶ and NITRO. Plane: joystick forward = nose down, pull back = nose up, sideways = roll.'),
   ('💻 PC', 'Car: arrows / WASD, Space = nitro. Plane: ↑ nose down, ↓ nose up, ← → roll, W/S throttle, Space fire.'),
   ('🎮 Gamepad', 'Plane: left stick works like a flight stick. R1 = machine gun or laser, R2 = rockets, L1 = bombs, L2 = flares, A = boost.')],
  h_faq='FAQ', faq=[
   ('Is it really free?', 'Yes. The game is free and there is nothing to download or install.'),
   ('Does it work on mobile?', 'Yes, on Android and iPhone, right in the browser. You can adjust graphics quality in the settings.'),
   ('Can I play with a controller?', 'Yes, gamepads (Xbox, PlayStation and others) are supported for both cars and planes.'),
   ('Is this GTA?', 'No. It is an independent Czech game inspired by open-world action games like GTA, set in Ústí nad Labem.')],
  disc='ÚSTÍ – City of Angels is an independent game. It is not affiliated with Rockstar Games or the Grand Theft Auto series; GTA is a trademark of its owner and is mentioned only to describe the genre.',
  langs='Language'),
 'ru': dict(
  title='ÚSTÍ – Город ангелов | Бесплатная игра в стиле GTA без скачивания – ПК, телефон, джойстик',
  desc='Экшен в стиле GTA в настоящем чешском городе Усти-над-Лабем. Бесплатно и без скачивания – играй в браузере на ПК и телефоне, с поддержкой джойстика. Машины, самолёты, погони, гонки, зомби и 49 миссий. Есть во что поиграть, пока ждёшь GTA 6.',
  kw='игра в стиле GTA, игра как GTA, GTA бесплатно, GTA в браузере, GTA онлайн без скачивания, GTA 6, открытый мир бесплатно, игра без скачивания, игра на телефон, игра на ПК, игра с джойстиком, Чехия игра',
  h1='ÚSTÍ – Город ангелов',
  sub='Чешский экшен в стиле GTA. <b>Бесплатно</b>, <b>без скачивания</b>, на <b>ПК</b>, <b>телефоне</b> и с <b>джойстиком</b>.',
  play='▶ ИГРАТЬ БЕСПЛАТНО', note='Запускается сразу в браузере – ничего не нужно устанавливать.', dl='💻 Версия для Windows (.exe) – максимальная графика',
  h_what='Что такое ÚSTÍ – Город ангелов?',
  what='Открытый мир по мотивам настоящего города <b>Усти-над-Лабем</b> и всего края – Дечин, Теплице, Мост, Литомержице. Гоняй на машинах, летай на самолётах над городом, проходи миссии, участвуй в гонках и уходи от полиции. Игра работает прямо в браузере и запускается за секунды на компьютере, телефоне или планшете. Пока весь мир ждёт <b>GTA 6</b>, в это можно играть уже сейчас и бесплатно. (Текст в игре на чешском.)',
  h_feat='Что тебя ждёт',
  feat=['🚗 Десятки машин, тюнинг, нитро, дрифт и гараж с осмотром авто',
        '✈ Самолёты: спортивный, пассажирский, истребители и футуристичный Koncept Z',
        '🎯 49 миссий, уличные гонки, погони с полицией и воздушные бои',
        '🧟 Зомби-режим на двоих (водитель + стрелок)',
        '🌐 Онлайн-бои 1 на 1 и 2 на 2',
        '📻 Радио в игре, день и ночь в городе'],
  h_ctl='Управление', ctl_rows=[
   ('📱 Телефон', 'Машина: ▲ ▼ ◀ ▶ и NITRO. Самолёт: джойстик вперёд = нос вниз, на себя = нос вверх, вбок = крен.'),
   ('💻 ПК', 'Машина: стрелки / WASD, пробел = нитро. Самолёт: ↑ нос вниз, ↓ нос вверх, ← → крен, W/S скорость, пробел – огонь.'),
   ('🎮 Джойстик', 'Самолёт: левый стик как штурвал. R1 = пулемёт или лазер, R2 = ракеты, L1 = бомбы, L2 = тепловые ловушки, A = ускорение.')],
  h_faq='Частые вопросы', faq=[
   ('Игра правда бесплатная?', 'Да. Игра бесплатная, ничего не нужно скачивать и устанавливать.'),
   ('Работает на телефоне?', 'Да, на Android и iPhone прямо в браузере. Качество графики настраивается.'),
   ('Можно играть с геймпадом?', 'Да, поддерживаются геймпады (Xbox, PlayStation и другие) – и для машин, и для самолётов.'),
   ('Это GTA?', 'Нет. Это независимая чешская игра, вдохновлённая экшенами с открытым миром вроде GTA, действие происходит в Усти-над-Лабем.')],
  disc='ÚSTÍ – Город ангелов – независимая игра. Она не связана с Rockstar Games и серией Grand Theft Auto; GTA – товарный знак его владельца и упоминается только для описания жанра.',
  langs='Язык'),
 'uk': dict(
  title='ÚSTÍ – Місто янголів | Безкоштовна гра в стилі GTA без завантаження – ПК, телефон, джойстик',
  desc='Екшн у стилі GTA у справжньому чеському місті Усті-над-Лабем. Безкоштовно і без завантаження – грай у браузері на ПК і телефоні, з підтримкою джойстика. Машини, літаки, погоні, перегони, зомбі та 49 місій. Є у що пограти, поки чекаєш на GTA 6.',
  kw='гра в стилі GTA, гра як GTA, GTA безкоштовно, GTA у браузері, GTA онлайн без завантаження, GTA 6, відкритий світ безкоштовно, гра без завантаження, гра на телефон, гра на ПК, гра з джойстиком, Чехія гра',
  h1='ÚSTÍ – Місто янголів',
  sub='Чеський екшн у стилі GTA. <b>Безкоштовно</b>, <b>без завантаження</b>, на <b>ПК</b>, <b>телефоні</b> та з <b>джойстиком</b>.',
  play='▶ ГРАТИ БЕЗКОШТОВНО', note='Запускається одразу в браузері – нічого не треба встановлювати.', dl='💻 Версія для Windows (.exe) – максимальна графіка',
  h_what='Що таке ÚSTÍ – Місто янголів?',
  what='Відкритий світ за мотивами справжнього міста <b>Усті-над-Лабем</b> та всього краю – Дечин, Теплице, Мост, Літомержице. Ганяй на машинах, літай на літаках над містом, проходь місії, бери участь у перегонах і тікай від поліції. Гра працює просто в браузері й запускається за секунди на комп’ютері, телефоні чи планшеті. Поки весь світ чекає на <b>GTA 6</b>, у цю гру можна грати вже зараз і безкоштовно. (Текст у грі чеською.)',
  h_feat='Що на тебе чекає',
  feat=['🚗 Десятки машин, тюнінг, нітро, дрифт і гараж з оглядом авто',
        '✈ Літаки: спортивний, пасажирський, винищувачі та футуристичний Koncept Z',
        '🎯 49 місій, вуличні перегони, погоні з поліцією та повітряні бої',
        '🧟 Зомбі-режим на двох (водій + стрілець)',
        '🌐 Онлайн-бої 1 на 1 і 2 на 2',
        '📻 Радіо у грі, день і ніч у місті'],
  h_ctl='Керування', ctl_rows=[
   ('📱 Телефон', 'Машина: ▲ ▼ ◀ ▶ і NITRO. Літак: джойстик уперед = ніс униз, на себе = ніс угору, убік = крен.'),
   ('💻 ПК', 'Машина: стрілки / WASD, пробіл = нітро. Літак: ↑ ніс униз, ↓ ніс угору, ← → крен, W/S швидкість, пробіл – вогонь.'),
   ('🎮 Джойстик', 'Літак: лівий стік як штурвал. R1 = кулемет або лазер, R2 = ракети, L1 = бомби, L2 = теплові пастки, A = прискорення.')],
  h_faq='Часті запитання', faq=[
   ('Гра справді безкоштовна?', 'Так. Гра безкоштовна, нічого не треба завантажувати чи встановлювати.'),
   ('Працює на телефоні?', 'Так, на Android та iPhone просто в браузері. Якість графіки налаштовується.'),
   ('Можна грати з геймпадом?', 'Так, підтримуються геймпади (Xbox, PlayStation та інші) – і для машин, і для літаків.'),
   ('Це GTA?', 'Ні. Це незалежна чеська гра, натхненна екшенами з відкритим світом на кшталт GTA, дія відбувається в Усті-над-Лабем.')],
  disc='ÚSTÍ – Місто янголів – незалежна гра. Вона не пов’язана з Rockstar Games і серією Grand Theft Auto; GTA – торговельна марка її власника й згадується лише для опису жанру.',
  langs='Мова'),
}
NAMES = {'cs': 'Čeština', 'en': 'English', 'ru': 'Русский', 'uk': 'Українська'}
SHOTS = ['art/keyart.jpg', 'art/ld_drift.jpg', 'art/ld_flares.jpg', 'art/ld_garage.jpg']

def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')

def page(l):
    t = T[l]
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}/{x}/">' for x in LANGS)
    alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/">'
    ld = [{
        "@context": "https://schema.org", "@type": "VideoGame", "name": t['h1'],
        "alternateName": [T[x]['h1'] for x in LANGS if x != l],
        "url": f"{BASE}/{l}/", "description": t['desc'], "inLanguage": "cs",
        "genre": ["Action", "Racing", "Open world"],
        "gamePlatform": ["Web browser", "PC", "Android", "iOS"],
        "playMode": ["SinglePlayer", "MultiPlayer", "CoOp"],
        "applicationCategory": "Game", "operatingSystem": "Any",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "image": f"{BASE}/promo/landscape.jpg",
        "author": {"@type": "Organization", "name": "ZORYX Team s.r.o."},
        "contentLocation": {"@type": "Place", "name": "Ústí nad Labem"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]}]
    feat = ''.join(f'<li>{f}</li>' for f in t['feat'])
    ctl = ''.join(f'<div class="c"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['ctl_rows'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    shots = ''.join(f'<img src="../{s}" alt="{esc(t["h1"])} – {i+1}" loading="lazy" width="480" height="270">' for i, s in enumerate(SHOTS))
    nav = ' · '.join(f'<a href="../{x}/" hreflang="{x}"{" aria-current=page" if x == l else ""}>{NAMES[x]}</a>' for x in LANGS)
    cyr = 'h1,h2,.play{font-family:Oswald,sans-serif!important;font-weight:600!important;letter-spacing:.5px!important}' if l in ('ru','uk') else ''
    return f'''<!doctype html>
<html lang="{l}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="keywords" content="{esc(t['kw'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{BASE}/{l}/">{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(t['h1'])}"><meta property="og:locale" content="{LOC[l]}">
<meta property="og:title" content="{esc(t['title'])}"><meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{BASE}/{l}/"><meta property="og:image" content="{BASE}/promo/landscape.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(t['title'])}"><meta name="twitter:description" content="{esc(t['desc'])}"><meta name="twitter:image" content="{BASE}/promo/landscape.jpg">
<meta name="theme-color" content="#07080c"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bangers&family=Oswald:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{--bg:#07080c;--fg:#f2f2f7;--mut:#b9b6c8;--acc:#ffcc1a;--pur:#a35cff;--card:#141522}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Oswald,system-ui,sans-serif}}
a{{color:var(--acc)}}header{{position:relative;min-height:62vh;display:flex;align-items:flex-end;background:#000 url(../art/keyart.jpg) center/cover}}
header:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,8,12,.1),rgba(7,8,12,.95))}}
.in{{position:relative;z-index:1;max-width:960px;margin:0 auto;padding:24px 16px}}h1{{font:400 clamp(40px,8vw,76px)/1 Bangers,sans-serif;letter-spacing:2px;margin:0 0 10px;color:var(--acc);text-shadow:0 4px 0 #000}}
.sub{{font-size:clamp(17px,2.6vw,22px);margin:0 0 18px}}.play{{display:inline-block;padding:14px 30px;border-radius:14px;background:linear-gradient(135deg,#ff3d6e,#a35cff);color:#fff;text-decoration:none;font:400 28px Bangers,sans-serif;letter-spacing:2px;border:2px solid #fff;box-shadow:0 6px 24px rgba(163,92,255,.5)}}
.note{{color:var(--mut);font-size:14px;margin-top:8px}}main{{max-width:960px;margin:0 auto;padding:8px 16px 40px}}h2{{font:400 32px Bangers,sans-serif;letter-spacing:1.5px;color:var(--acc);margin:34px 0 10px}}
ul{{padding-left:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}li{{background:var(--card);border-radius:12px;padding:12px 14px}}
.shots{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}}.shots img{{width:100%;height:auto;border-radius:12px;aspect-ratio:16/9;object-fit:cover}}
.ctl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}.c{{background:var(--card);border-radius:12px;padding:12px 14px}}.c h3{{margin:0 0 4px}}.c p{{margin:0;color:var(--mut)}}
details{{background:var(--card);border-radius:12px;padding:10px 14px;margin:8px 0}}summary{{cursor:pointer;font-weight:600}}
footer{{max-width:960px;margin:0 auto;padding:16px;color:var(--mut);font-size:13px;border-top:1px solid #222}}nav{{margin-bottom:8px}}nav a[aria-current]{{color:var(--fg);text-decoration:none}}
{cyr}</style></head><body>
<header><div class="in"><nav aria-label="{t['langs']}">{nav}</nav><h1>{t['h1']}</h1><p class="sub">{t['sub']}</p><a class="play" href="/">{t['play']}</a><p class="note">{t['note']}<br><a href="https://github.com/sapog11/GTA_2_racing/releases/download/desktop/USTI-Mesto-andelu.exe" rel="nofollow">{t['dl']}</a></p></div></header>
<main>
<h2>{t['h_what']}</h2><p>{t['what']}</p>
<div class="shots">{shots}</div>
<h2>{t['h_feat']}</h2><ul>{feat}</ul>
<h2>{t['h_ctl']}</h2><div class="ctl">{ctl}</div>
<h2>{t['h_faq']}</h2>{faq}
<p style="text-align:center;margin-top:30px"><a class="play" href="/">{t['play']}</a></p>
</main>
<footer><nav>{nav}</nav><p>{t['disc']}</p><p>© ZORYX Team s.r.o., Ústí nad Labem</p></footer>
</body></html>
'''

for l in LANGS:
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    open(os.path.join(OUT, l, 'index.html'), 'w').write(page(l))
print('ok')
