#!/usr/bin/env python3
"""Generates static, crawlable landing pages (cs/en/ru/uk) for the game into public/<lang>/index.html."""
import json, os, sys

OUT = sys.argv[1]
BASE = 'https://andelyusti.cz'
LANGS = ['cs', 'en', 'ru', 'uk']
LOC = {'cs': 'cs_CZ', 'en': 'en_US', 'ru': 'ru_RU', 'uk': 'uk_UA'}

T = {
 'cs': dict(
  title='ÚSTÍ – Město andělů (Usti Mesto Andelu) – česká hra zdarma, app | GTA Ústí nad Labem',
  desc='Hraješ GTA a hledáš Ústí nad Labem? ÚSTÍ – Město andělů je česká akční hra ve stylu GTA ve skutečném Ústí: auta, letadla, honičky, zombie a 49 misí. Zdarma, bez stahování, na PC i mobilu. Zkrať si čekání na GTA 6.',
  kw='GTA Ústí nad Labem, GTA Ústí, GTA 6 Ústí, hra ve stylu GTA, hra jako GTA, GTA zdarma, GTA v prohlížeči, GTA na mobil, česká GTA, open world hra zdarma, hra bez stahování, hra o Ústí nad Labem, Ústí hra, Ústí nad Labem hra, hra pro Ústečáky',
  h1='ÚSTÍ – Město andělů',
  sub='Česká akční hra ve stylu GTA. <b>Zdarma</b>, <b>bez stahování</b>, na <b>PC</b>, <b>mobilu</b> i s <b>gamepadem</b>.',
  play='▶ HRÁT ZDARMA', note='Spustí se hned v prohlížeči – nic se neinstaluje.', dl='💻 Verze pro Windows (.exe)',
  h_what='Co je ÚSTÍ – Město andělů?',
  what='Otevřený svět podle skutečného <b>Ústí nad Labem</b> a okolí – Děčín, Teplice, Most, Litoměřice a celý Ústecký kraj. Jezdíš autem, létáš letadly nad městem, plníš mise, závodíš a utíkáš policii. Hra běží přímo v prohlížeči, takže ji spustíš za pár vteřin na počítači, telefonu i tabletu. Zatímco celý svět čeká na <b>GTA 6</b>, tady můžeš hrát hned a zadarmo.',
  h_gta='GTA v Ústí nad Labem – zahraj si ho už teď', gta='Hledáš „GTA Ústí nad Labem“ nebo „GTA 6 Ústí“? Tohle je česká hra v podobném žánru – otevřené město, auta, mise a honičky – ale přímo v <b>Ústí nad Labem</b>: Západní nádraží, Mariánský most, Střekov, Severní Terasa i Větruše. Zatímco čekáš na GTA 6, projeď se po svém městě zdarma, bez stahování a registrace. Hra je nezávislá a s GTA ani Rockstar Games nijak nesouvisí.',
  h_feat='Co tě čeká',
  feat=['🚗 Desítky aut, tuning, nitro, drift a garáž s prohlídkou auta',
        '✈ Letadla: sportovní, dopravní, stíhačky a futuristický Koncept Z',
        '🎯 49 misí, pouliční závody, honičky s policií a vzdušné souboje',
        '🧟 Zombie režim pro dva (řidič + střelec)',
        '🌐 Online souboje 1v1 a 2v2',
        '📻 Rádio s vlastní hudbou a den/noc ve městě'],
  h_ctl='Ovládání', ctl_rows=[
   ('📱 Mobil', 'Auto: ▲ ▼ ◀ ▶ a NITRO. Letadlo: prst nahoru = nos nahoru, dolů = nos dolů, do boku = náklon.'),
   ('💻 PC', 'Auto: šipky / WASD, mezerník = nitro. Letadlo: ↑ nos nahoru, ↓ nos dolů, ← → náklon, mezerník = nitro, Ctrl = střelba.'),
   ('🎮 Gamepad', 'Letadlo: levá páčka jako knipl. R1 = kulomet nebo laser, R2 = rakety, L1 = bomby, L2 = klamné cíle, A = rychleji.')],
  h_faq='Časté otázky', faq=[
   ('Kde si zahrát GTA v Ústí nad Labem?', 'Oficiální GTA je od Rockstar Games. Pokud chceš podobnou akci s otevřeným městem přímo v Ústí nad Labem, zahraj si zdarma ÚSTÍ – Město andělů: stačí kliknout na „Hrát zdarma“ v prohlížeči nebo si stáhnout aplikaci.'),
   ('Je to GTA 6?', 'Ne. Je to nezávislá česká hra, která s GTA 6 nijak nesouvisí. Je to zdarma dostupná alternativa v žánru open-world akce, odehrávající se ve skutečném Ústí.'),
   ('Je hra opravdu zdarma?', 'Ano. Hra je zdarma a nemusíš nic stahovat ani instalovat.'),
   ('Funguje na mobilu?', 'Ano, na Androidu i iPhonu přímo v prohlížeči. Grafiku si přizpůsobíš v nastavení.'),
   ('Můžu hrát s ovladačem?', 'Ano, podporujeme gamepady (Xbox, PlayStation a další) – auto i letadlo.'),
   ('Je to GTA?', 'Ne. Je to samostatná česká hra inspirovaná žánrem open-world akčních her jako GTA, odehrává se v Ústí nad Labem.')],
  disc='ÚSTÍ – Město andělů je nezávislá hra. Není spojená s Rockstar Games ani se sérií Grand Theft Auto; GTA je ochranná známka jejího vlastníka a je zde uvedena jen pro popis žánru.',
  langs='Jazyk'),
 'en': dict(
  title='ÚSTÍ – Město andělů / City of Angels (Usti Mesto Andelu) – free Czech game, app | GTA Ústí nad Labem',
  desc='Waiting for GTA 6 and looking for Ústí nad Labem? ÚSTÍ – City of Angels is a free Czech GTA-style action game set in the real city: cars, planes, police chases, zombies and 49 missions. No download, PC and mobile.',
  kw='GTA Ústí nad Labem, GTA Czech Republic, GTA 6 Ústí, GTA style game, game like GTA, free GTA-like game, GTA browser game, GTA mobile, free open world game, no download game, Ústí nad Labem game, Czech game',
  h1='ÚSTÍ – City of Angels',
  sub='A Czech action game in the style of GTA. <b>Free</b>, <b>no download</b>, on <b>PC</b>, <b>mobile</b> and with a <b>gamepad</b>.',
  play='▶ PLAY FREE', note='Starts instantly in your browser – nothing to install.', dl='💻 Windows version (.exe)',
  h_what='What is ÚSTÍ – City of Angels?',
  what='An open world based on the real city of <b>Ústí nad Labem</b> and the surrounding region – Děčín, Teplice, Most, Litoměřice and more. Drive cars, fly planes over the city, take on missions, race and escape the police. The game runs right in your browser, so it starts in seconds on a computer, phone or tablet. While the world waits for <b>GTA 6</b>, you can play this one now, for free. (The in-game text is in Czech.)',
  h_gta='GTA in Ústí nad Labem – play it right now', gta='Searching for “GTA Ústí nad Labem” or “GTA 6 Czech Republic”? This is an independent Czech game in a similar genre – an open city, cars, missions and police chases – set right in <b>Ústí nad Labem</b>: the West Station, the Marian Bridge, Střekov, Severní Terasa and Větruše. While you wait for GTA 6, drive through a real Czech city for free, with no download and no sign-up. It is not affiliated with GTA or Rockstar Games.',
  h_feat='What you get',
  feat=['🚗 Dozens of cars, tuning, nitro, drifting and a garage viewer',
        '✈ Planes: sport plane, airliner, fighter jets and the futuristic Koncept Z',
        '🎯 49 missions, street races, police chases and dogfights',
        '🧟 Two-player zombie mode (driver + gunner)',
        '🌐 Online 1v1 and 2v2 battles',
        '📻 In-game radio and a day/night cycle'],
  h_ctl='Controls', ctl_rows=[
   ('📱 Mobile', 'Car: ▲ ▼ ◀ ▶ and NITRO. Plane: finger up = nose up, finger down = nose down, sideways = roll.'),
   ('💻 PC', 'Car: arrows / WASD, Space = nitro. Plane: ↑ nose up, ↓ nose down, ← → roll, Space = nitro, Ctrl = fire.'),
   ('🎮 Gamepad', 'Plane: left stick works like a flight stick. R1 = machine gun or laser, R2 = rockets, L1 = bombs, L2 = flares, A = boost.')],
  h_faq='FAQ', faq=[
   ('Where can I play GTA in Ústí nad Labem?', 'The official GTA is made by Rockstar Games. If you want similar open-city action set in Ústí nad Labem, play ÚSTÍ – City of Angels for free: just press “Play free” in your browser or install the app.'),
   ('Is this GTA 6?', 'No. It is an independent Czech game with no connection to GTA 6 – a free open-world action alternative set in the real Ústí.'),
   ('Is it really free?', 'Yes. The game is free and there is nothing to download or install.'),
   ('Does it work on mobile?', 'Yes, on Android and iPhone, right in the browser. You can adjust graphics quality in the settings.'),
   ('Can I play with a controller?', 'Yes, gamepads (Xbox, PlayStation and others) are supported for both cars and planes.'),
   ('Is this GTA?', 'No. It is an independent Czech game inspired by open-world action games like GTA, set in Ústí nad Labem.')],
  disc='ÚSTÍ – City of Angels is an independent game. It is not affiliated with Rockstar Games or the Grand Theft Auto series; GTA is a trademark of its owner and is mentioned only to describe the genre.',
  langs='Language'),
 'ru': dict(
  title='ÚSTÍ – Město andělů (Усти Место Анделу) – бесплатная игра, приложение | GTA Усти-над-Лабем',
  desc='Ждёшь GTA 6 и ищешь Усти-над-Лабем? ÚSTÍ – Город ангелов – бесплатная чешская игра в стиле GTA в настоящем городе: машины, самолёты, погони, зомби и 49 миссий. Без скачивания, ПК и телефон.',
  kw='GTA Усти-над-Лабем, GTA Устье, GTA Чехия, GTA 6 Усти, игра в стиле GTA, игра как GTA, GTA бесплатно, GTA в браузере, GTA на телефон, GTA без скачивания, открытый мир бесплатно, Усти-над-Лабем игра, чешская игра',
  h1='ÚSTÍ – Город ангелов',
  sub='Чешский экшен в стиле GTA. <b>Бесплатно</b>, <b>без скачивания</b>, на <b>ПК</b>, <b>телефоне</b> и с <b>джойстиком</b>.',
  play='▶ ИГРАТЬ БЕСПЛАТНО', note='Запускается сразу в браузере – ничего не нужно устанавливать.', dl='💻 Версия для Windows (.exe)',
  h_what='Что такое ÚSTÍ – Город ангелов?',
  what='Открытый мир по мотивам настоящего города <b>Усти-над-Лабем</b> и всего края – Дечин, Теплице, Мост, Литомержице. Гоняй на машинах, летай на самолётах над городом, проходи миссии, участвуй в гонках и уходи от полиции. Игра работает прямо в браузере и запускается за секунды на компьютере, телефоне или планшете. Пока весь мир ждёт <b>GTA 6</b>, в это можно играть уже сейчас и бесплатно. (Текст в игре на чешском.)',
  h_gta='GTA в Усти-над-Лабем – играй прямо сейчас', gta='Ищешь «GTA Усти-над-Лабем» или «GTA 6 Устье»? Это независимая чешская игра в похожем жанре – открытый город, машины, миссии и погони – но прямо в <b>Усти-над-Лабем</b>: Западный вокзал, Марианский мост, Стрекова, Северная Терраса и Ветруше. Пока ждёшь GTA 6, покатайся по настоящему чешскому городу бесплатно, без скачивания и регистрации. Игра не связана с GTA и Rockstar Games.',
  h_feat='Что тебя ждёт',
  feat=['🚗 Десятки машин, тюнинг, нитро, дрифт и гараж с осмотром авто',
        '✈ Самолёты: спортивный, пассажирский, истребители и футуристичный Koncept Z',
        '🎯 49 миссий, уличные гонки, погони с полицией и воздушные бои',
        '🧟 Зомби-режим на двоих (водитель + стрелок)',
        '🌐 Онлайн-бои 1 на 1 и 2 на 2',
        '📻 Радио в игре, день и ночь в городе'],
  h_ctl='Управление', ctl_rows=[
   ('📱 Телефон', 'Машина: ▲ ▼ ◀ ▶ и NITRO. Самолёт: палец вверх = нос вверх, вниз = нос вниз, вбок = крен.'),
   ('💻 ПК', 'Машина: стрелки / WASD, пробел = нитро. Самолёт: ↑ нос вверх, ↓ нос вниз, ← → крен, пробел = нитро, Ctrl = огонь.'),
   ('🎮 Джойстик', 'Самолёт: левый стик как штурвал. R1 = пулемёт или лазер, R2 = ракеты, L1 = бомбы, L2 = тепловые ловушки, A = ускорение.')],
  h_faq='Частые вопросы', faq=[
   ('Где поиграть в GTA в Усти-над-Лабем?', 'Официальная GTA – игра Rockstar Games. Если нужен похожий экшен с открытым городом именно в Усти-над-Лабем, играй бесплатно в ÚSTÍ – Город ангелов: нажми «Играть бесплатно» в браузере или установи приложение.'),
   ('Это GTA 6?', 'Нет. Это независимая чешская игра, не связанная с GTA 6, – бесплатная альтернатива в жанре экшена с открытым миром в настоящем Усти.'),
   ('Игра правда бесплатная?', 'Да. Игра бесплатная, ничего не нужно скачивать и устанавливать.'),
   ('Работает на телефоне?', 'Да, на Android и iPhone прямо в браузере. Качество графики настраивается.'),
   ('Можно играть с геймпадом?', 'Да, поддерживаются геймпады (Xbox, PlayStation и другие) – и для машин, и для самолётов.'),
   ('Это GTA?', 'Нет. Это независимая чешская игра, вдохновлённая экшенами с открытым миром вроде GTA, действие происходит в Усти-над-Лабем.')],
  disc='ÚSTÍ – Город ангелов – независимая игра. Она не связана с Rockstar Games и серией Grand Theft Auto; GTA – товарный знак его владельца и упоминается только для описания жанра.',
  langs='Язык'),
 'uk': dict(
  title='ÚSTÍ – Město andělů (Усті Место Анделу) – безкоштовна гра, застосунок | GTA Усті-над-Лабем',
  desc='Чекаєш на GTA 6 і шукаєш Усті-над-Лабем? ÚSTÍ – Місто янголів – безкоштовна чеська гра в стилі GTA у справжньому місті: машини, літаки, погоні, зомбі та 49 місій. Без завантаження, ПК і телефон.',
  kw='GTA Усті-над-Лабем, GTA Усті, GTA Чехія, GTA 6 Усті, гра в стилі GTA, гра як GTA, GTA безкоштовно, GTA у браузері, GTA на телефон, GTA без завантаження, відкритий світ безкоштовно, Усті-над-Лабем гра, чеська гра',
  h1='ÚSTÍ – Місто янголів',
  sub='Чеський екшн у стилі GTA. <b>Безкоштовно</b>, <b>без завантаження</b>, на <b>ПК</b>, <b>телефоні</b> та з <b>джойстиком</b>.',
  play='▶ ГРАТИ БЕЗКОШТОВНО', note='Запускається одразу в браузері – нічого не треба встановлювати.', dl='💻 Версія для Windows (.exe)',
  h_what='Що таке ÚSTÍ – Місто янголів?',
  what='Відкритий світ за мотивами справжнього міста <b>Усті-над-Лабем</b> та всього краю – Дечин, Теплице, Мост, Літомержице. Ганяй на машинах, літай на літаках над містом, проходь місії, бери участь у перегонах і тікай від поліції. Гра працює просто в браузері й запускається за секунди на комп’ютері, телефоні чи планшеті. Поки весь світ чекає на <b>GTA 6</b>, у цю гру можна грати вже зараз і безкоштовно. (Текст у грі чеською.)',
  h_gta='GTA в Усті-над-Лабем – грай просто зараз', gta='Шукаєш «GTA Усті-над-Лабем» або «GTA 6 Усті»? Це незалежна чеська гра в схожому жанрі – відкрите місто, машини, місії та погоні – просто в <b>Усті-над-Лабем</b>: Західний вокзал, Маріанський міст, Стрекова, Північна Тераса й Ветруше. Поки чекаєш на GTA 6, покатайся справжнім чеським містом безкоштовно, без завантаження і реєстрації. Гра не пов’язана з GTA і Rockstar Games.',
  h_feat='Що на тебе чекає',
  feat=['🚗 Десятки машин, тюнінг, нітро, дрифт і гараж з оглядом авто',
        '✈ Літаки: спортивний, пасажирський, винищувачі та футуристичний Koncept Z',
        '🎯 49 місій, вуличні перегони, погоні з поліцією та повітряні бої',
        '🧟 Зомбі-режим на двох (водій + стрілець)',
        '🌐 Онлайн-бої 1 на 1 і 2 на 2',
        '📻 Радіо у грі, день і ніч у місті'],
  h_ctl='Керування', ctl_rows=[
   ('📱 Телефон', 'Машина: ▲ ▼ ◀ ▶ і NITRO. Літак: палець угору = ніс угору, униз = ніс униз, убік = крен.'),
   ('💻 ПК', 'Машина: стрілки / WASD, пробіл = нітро. Літак: ↑ ніс униз, ↓ ніс угору, ← → крен, W/S швидкість, пробіл – вогонь.'),
   ('🎮 Джойстик', 'Літак: лівий стік як штурвал. R1 = кулемет або лазер, R2 = ракети, L1 = бомби, L2 = теплові пастки, A = прискорення.')],
  h_faq='Часті запитання', faq=[
   ('Де пограти в GTA в Усті-над-Лабем?', 'Офіційна GTA – гра Rockstar Games. Якщо потрібен схожий екшн із відкритим містом саме в Усті-над-Лабем, грай безкоштовно в ÚSTÍ – Місто янголів: натисни «Грати безкоштовно» в браузері або встанови застосунок.'),
   ('Це GTA 6?', 'Ні. Це незалежна чеська гра, не пов’язана з GTA 6, – безкоштовна альтернатива в жанрі екшену з відкритим світом у справжньому Усті.'),
   ('Гра справді безкоштовна?', 'Так. Гра безкоштовна, нічого не треба завантажувати чи встановлювати.'),
   ('Працює на телефоні?', 'Так, на Android та iPhone просто в браузері. Якість графіки налаштовується.'),
   ('Можна грати з геймпадом?', 'Так, підтримуються геймпади (Xbox, PlayStation та інші) – і для машин, і для літаків.'),
   ('Це GTA?', 'Ні. Це незалежна чеська гра, натхненна екшенами з відкритим світом на кшталт GTA, дія відбувається в Усті-над-Лабем.')],
  disc='ÚSTÍ – Місто янголів – незалежна гра. Вона не пов’язана з Rockstar Games і серією Grand Theft Auto; GTA – торговельна марка її власника й згадується лише для опису жанру.',
  langs='Мова'),
}
NAMES = {'cs': 'Čeština', 'en': 'English', 'ru': 'Русский', 'uk': 'Українська'}
SHOTS = ['art/keyart.jpg', 'art/ld_drift.jpg', 'art/ld_flares.jpg', 'art/ld_garage.jpg']


GP = "https://play.google.com/store/apps/details?id=app.zoryx.usti"
AP = "https://apps.apple.com/app/id6846228543"
GET = {'cs': ('Stáhnout aplikaci zdarma', 'Stáhnout na', 'Ke stažení v'), 'en': ('Get the free app', 'Get it on', 'Download on the'),
        'ru': ('Скачать приложение бесплатно', 'Скачать в', 'Скачать в'), 'uk': ('Завантажити застосунок безкоштовно', 'Завантажити в', 'Завантажити в')}

def stores(l):
    h, g, a = GET[l]
    return (f'<div class="stores"><p class="get">{h}</p><a class="st" href="{GP}" rel="noopener" data-store="play"><small>{g}</small><b>Google Play</b></a>'
            f'<a class="st" href="{AP}" rel="noopener" data-store="appstore"><small>{a}</small><b>App Store</b></a></div>')

def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')

def page(l):
    t = T[l]
    local = ('<h2>Hra pro Ústečáky – hraj ve svém městě</h2><p>Projeď Střekov, Severní Terasu, Krásné Březno, Bukov, Klíše, Předlice, Neštěmice i centrum kolem Mírového náměstí. Z Větruše shlédneš celé město, Mariánským mostem přejedeš Labe a v noci zazáří Chemička. Hra je z Ústí nad Labem a pro lidi z Ústeckého kraje – od Děčína přes Teplice a Most po Litoměřice. Pošli odkaz kámošům ze čtvrti a poměřte se v závodech i online soubojích. Aplikaci najdeš v obchodech Google Play a App Store pod názvem <b>ÚSTÍ: Město andělů</b>.</p>' if l == 'cs' else '')
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}/{x}/">' for x in LANGS)
    alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/">'
    ld = [{
        "@context": "https://schema.org", "@type": "VideoGame", "name": t['h1'],
        "alternateName": [T[x]['h1'] for x in LANGS if x != l] + ["Usti Mesto Andelu", "Usti mesto andelu", "ÚSTÍ: Město andělů", "Ústí město andělů"],
        "url": f"{BASE}/{l}/", "description": t['desc'], "inLanguage": "cs",
        "genre": ["Action", "Racing", "Open world"],
        "gamePlatform": ["Web browser", "PC", "Android", "iOS"],
        "playMode": ["SinglePlayer", "MultiPlayer", "CoOp"],
        "applicationCategory": "Game", "operatingSystem": "Any",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "image": f"{BASE}/promo/landscape.jpg",
        "author": {"@type": "Organization", "name": "ZORYX Team s.r.o."},
        "contentLocation": {"@type": "Place", "name": "Ústí nad Labem"},
        "installUrl": [GP, AP]},
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": t['h1'], "operatingSystem": "ANDROID",
         "applicationCategory": "GameApplication", "downloadUrl": GP, "installUrl": GP,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CZK"},
         "author": {"@type": "Organization", "name": "ZORYX Team s.r.o."}},
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": t['h1'], "operatingSystem": "IOS",
         "applicationCategory": "GameApplication", "downloadUrl": AP, "installUrl": AP,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CZK"},
         "author": {"@type": "Organization", "name": "ZORYX Team s.r.o."}},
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
.stores{{margin-top:14px}}.get{{margin:0 0 6px;color:var(--mut);font-size:14px}}.st{{display:inline-flex;flex-direction:column;margin:0 8px 8px 0;padding:8px 18px;min-width:150px;border-radius:12px;background:#000;border:1px solid #888;color:#fff;text-decoration:none;line-height:1.15}}.st small{{font-size:11px;color:#ccc}}.st b{{font:600 20px Oswald,sans-serif}}.note{{color:var(--mut);font-size:14px;margin-top:8px}}main{{max-width:960px;margin:0 auto;padding:8px 16px 40px}}h2{{font:400 32px Bangers,sans-serif;letter-spacing:1.5px;color:var(--acc);margin:34px 0 10px}}
ul{{padding-left:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}li{{background:var(--card);border-radius:12px;padding:12px 14px}}
.shots{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}}.shots img{{width:100%;height:auto;border-radius:12px;aspect-ratio:16/9;object-fit:cover}}
.ctl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}.c{{background:var(--card);border-radius:12px;padding:12px 14px}}.c h3{{margin:0 0 4px}}.c p{{margin:0;color:var(--mut)}}
details{{background:var(--card);border-radius:12px;padding:10px 14px;margin:8px 0}}summary{{cursor:pointer;font-weight:600}}
footer{{max-width:960px;margin:0 auto;padding:16px;color:var(--mut);font-size:13px;border-top:1px solid #222}}nav{{margin-bottom:8px}}nav a[aria-current]{{color:var(--fg);text-decoration:none}}
{cyr}</style></head><body>
<header><div class="in"><nav aria-label="{t['langs']}">{nav}</nav><h1>{t['h1']}</h1><p class="sub">{t['sub']}</p><a class="play" href="/">{t['play']}</a>{stores(l)}<p class="note">{t['note']}<br><a href="https://github.com/sapog11/GTA_2_racing/releases/download/desktop/USTI-Mesto-andelu.exe" rel="nofollow">{t['dl']}</a></p></div></header>
<main>
<h2>{t['h_what']}</h2><p>{t['what']}</p>
<h2>{t['h_gta']}</h2><p>{t['gta']}</p>
<div class="shots">{shots}</div>
{local}<h2>{t['h_feat']}</h2><ul>{feat}</ul>
<h2>{t['h_ctl']}</h2><div class="ctl">{ctl}</div>
<h2>{t['h_faq']}</h2>{faq}
<p style="text-align:center;margin-top:30px"><a class="play" href="/">{t['play']}</a></p><div style="text-align:center">{stores(l)}</div>
</main>
<footer><nav>{nav}</nav>{('<p><a href="usti-nad-labem/">Ústí nad Labem ve hře – místa, která poznáš</a></p>' if l=='cs' else '')}{('<p><a href="guides/">Game guides: free open world, driving, flying, zombie co-op, radio</a></p>' if l=='en' else '')}<p>{t['disc']}</p><p>© ZORYX Team s.r.o., Ústí nad Labem</p></footer>
</body></html>
'''

for l in LANGS:
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    open(os.path.join(OUT, l, 'index.html'), 'w').write(page(l))
print('ok')
