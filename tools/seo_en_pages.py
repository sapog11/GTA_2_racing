#!/usr/bin/env python3
"""Generates English (US-oriented) topic landing pages: public/en/<slug>/index.html + public/en/guides/index.html + sitemap entries.
Run:  python3 tools/seo_en_pages.py public
Each page has its own angle/text (not a doorway template): intro, 3 sections, FAQ (JSON-LD), related links."""
import json, os, re, sys, html

OUT = sys.argv[1] if len(sys.argv) > 1 else 'public'
BASE = 'https://andelyusti.cz'
PLAY = 'https://play.google.com/store/apps/details?id=app.zoryx.usti'
APPS = 'https://apps.apple.com/app/id6846228543'
DISC = 'ÚSTÍ – City of Angels is an independent Czech game made by Zoryx Studio. It is not affiliated with or endorsed by Rockstar Games, Take-Two or any other game publisher; all other names belong to their owners.'

P = []  # pages

def page(slug, title, desc, h1, sub, img, alt, sections, faq, related, kw=''):
    P.append(dict(slug=slug, title=title, desc=desc, h1=h1, sub=sub, img=img, alt=alt, sections=sections, faq=faq, related=related, kw=kw))

page('free-open-world-games-no-download',
 'Free Open World Game You Can Play in Your Browser (No Download) | ÚSTÍ – City of Angels',
 'Looking for a free open world game with no download? ÚSTÍ – City of Angels runs in your browser on phone or PC: drive cars, fly planes, take missions in a real European city.',
 'Free Open World Game – No Download', 'Open a link, press play, and you are driving through a whole city in a few seconds.', 'keyart.jpg', 'Open world city at night in ÚSTÍ – City of Angels',
 [('What “open world” means here', '<p>Most free browser games are a single track or a single screen. ÚSTÍ – City of Angels is a full city you can roam: streets, bridges, a river, hills, an industrial district, housing blocks and old town squares. You are not locked into a level – you pick where to go, what to drive and what to do when you get there.</p><p>The map is built from real OpenStreetMap data of <b>Ústí nad Labem</b>, a city in the Czech Republic, so the street layout, the bridges over the Elbe river and even the hills are based on the real place.</p>'),
  ('Why there is nothing to install', '<p>The whole game is a web page. It loads 3D graphics in your browser, so it works on a laptop, a phone or a tablet without an app store. If you like it, you can also install the free app for Android or iOS – but you never have to.</p><p>On a phone, tap “Add to Home Screen” in your browser menu and the game opens full screen like a normal app.</p>'),
  ('What you can do after the first minute', '<ul><li>🚗 Drive dozens of cars and tune them in the garage</li><li>✈ Fly a sport plane, an airliner or a fighter jet</li><li>🎯 Play 49 missions, street races and police chases</li><li>📻 Listen to an in-game radio with 17 stations</li></ul>')],
 [('Do I need an account?', 'No. You can start playing right away. Progress is saved on your device.'),
  ('Is it really free?', 'Yes, the game is free to play in the browser and in the mobile apps.'),
  ('Will it run on my phone?', 'Yes. It is made mobile-first, with touch controls, and also supports keyboard and gamepad on a computer.'),
  ('Is the game in English?', 'The in-game text is mostly Czech because the city is Czech, but the controls are simple and the guides on this site explain everything.')],
 ['free-car-games-for-phone', 'real-city-driving-game-openstreetmap', 'play-games-on-iphone-without-app-store'], 'free open world game, no download game, browser open world game, free city game, play in browser')

page('free-car-games-for-phone',
 'Free Car Games for iPhone and Android – Open City Driving | ÚSTÍ – City of Angels',
 'A free car game for iPhone and Android with an open city, nitro, drifting, tuning and police chases. Play in the browser or install the free app.',
 'Free Car Games for iPhone & Android', 'Touch-friendly driving with nitro, drift, garage tuning and a whole city to explore.', 'ld_garage.jpg', 'Car garage and tuning screen',
 [('Built for thumbs, not just keyboards', '<p>The driving controls are four big arrows and a nitro button, placed where your thumbs rest. There is an optional autopilot for new players and a short on-screen tutorial that shows the first steps with a pulsing ring around each button.</p>'),
  ('A garage that actually matters', '<p>Cars are not just skins. You can change paint, wheels, spoilers, window tint and performance parts, and each car feels different on the road: heavy trucks, light hot hatches, fast sports cars. A close-up viewer lets you walk around the car before you drive it.</p>'),
  ('More than driving in circles', '<ul><li>Taxi, courier, drift and speed-camera jobs that pay in-game money</li><li>Street races across town</li><li>Police chases (the police chase you, you cannot shoot them)</li><li>Rain, night and a winter snow season</li></ul>')],
 [('What is the best free car game for phones?', 'It depends on what you want. If you want an open city with missions, tuning and planes in one game that needs no download, this is a good one to try.'),
  ('Does it work offline?', 'The game needs to load once. The radio page also lets you save songs for offline listening.'),
  ('Can I use a controller?', 'Yes, gamepads are supported on computers and many phones.')],
 ['drift-racing-game-free', 'police-chase-game-online', 'free-driving-simulator-online'], 'free car games, car game iphone, car game android, driving game phone, free racing game mobile')

page('police-chase-game-online',
 'Police Chase Game Online – Free, Play in Your Browser | ÚSTÍ – City of Angels',
 'Play a free police chase game online: escape patrol cars through a real city, with sirens, roadblocks, nitro and rain. No download needed.',
 'Police Chase Game Online', 'Sirens, roadblocks and a real city to lose them in.', 'panel_cutoff.jpg', 'Cars racing through the city at night',
 [('How the chase works', '<p>When you cause trouble in the open city, patrol cars start to follow you. They cut corners, try to box you in and call for backup. Your job is to out-drive them: use nitro on straights, slip through narrow streets, cross bridges and break their line of sight.</p>'),
  ('Chase missions and free-roam chases', '<p>Some missions are scripted chases – you follow a stolen vehicle or run from a patrol with a time limit. In free roam, chases can start at any time, so you always have to watch the mirrors. There is no shooting at police in this game: it is about driving skill.</p>'),
  ('Tips for escaping', '<ul><li>Use the hills: patrol cars slow down on slopes more than sports cars.</li><li>Rain makes roads slippery – brake earlier.</li><li>Take the car with the best acceleration for short chases and the fastest top speed for long ones.</li></ul>')],
 [('Can I shoot the police?', 'No. Players cannot shoot police in this game.'),
  ('Is the game violent?', 'It is a cartoon-style action game with car chases. There is no gore.'),
  ('Do I need to download it?', 'No, it runs in the browser.')],
 ['free-car-games-for-phone', 'racing-game-no-download-instant', 'free-driving-simulator-online'], 'police chase game, police chase online, cop chase game free, escape police game')

page('drift-racing-game-free',
 'Drift Racing Game – Free Online Drifting Game for Phone and PC | ÚSTÍ – City of Angels',
 'Free drift racing game: drift challenges, street races and tuning in a real city. Plays in your browser on phone or PC.',
 'Drift Racing Game (Free)', 'Slide through real streets, collect drift points and earn money for tuning.', 'ld_drift.jpg', 'Drifting a car at night',
 [('Drift jobs in open streets', '<p>A drift job marks a circle on the map. Drive in, throw the car sideways and keep the slide going to fill the score bar before the timer runs out. Rain and snow change grip, so the same circle feels different on a wet night.</p>'),
  ('Tuning for drifting', '<p>Rear-wheel-drive cars with a strong engine and soft grip are fun to drift. The garage lets you add performance parts and nitro, and you can change the look separately.</p>'),
  ('Soundtrack', '<p>The in-game radio has a Phonk Drift station and heavy rock, lo-fi, jungle and more – all original songs made for the game, so you can drift to a beat that fits.</p>')],
 [('Which button drifts?', 'On a phone, steer hard at speed and release the gas; on a keyboard use arrows or WASD and hold Shift to drift.'),
  ('Is there a drift score?', 'Yes, drift jobs show a points bar and pay in-game money when you finish.'),
  ('Can I play it without installing?', 'Yes, open the game in your browser.')],
 ['free-car-games-for-phone', 'lofi-phonk-radio-free-offline', 'racing-game-no-download-instant'], 'drift game, drifting game online, free drift racing, phonk drift game')

page('airplane-flying-game-browser',
 'Free Airplane Flying Game in Your Browser – Jets, Airliner and More | ÚSTÍ – City of Angels',
 'Fly a sport plane, an airliner or a fighter jet over a real city in your browser. Free flying game with missions and dogfights, no download.',
 'Airplane Flying Game in Your Browser', 'Take off from the city, fly over a river valley and finish pilot missions.', 'plane_jet.jpg', 'Fighter jet over the city',
 [('Planes with different personalities', '<p>You can fly a light sport plane, a large airliner, a fighter jet and a futuristic concept plane with a violet laser. Each handles differently: the airliner is slow and stable, the jet is fast and twitchy.</p>'),
  ('Natural controls', '<p>On a phone you tilt with your finger: finger up means nose up, finger down means nose down, sideways rolls the plane. On a computer use the arrow keys or a gamepad stick like a real flight stick.</p>'),
  ('Pilot missions', '<ul><li>Fly through rings above the river</li><li>Pass low under the bridges</li><li>Destroy targets with bombs, rockets or guns</li><li>Chase a fast ground vehicle</li><li>Night attack against drones</li></ul>')],
 [('Do I have to land?', 'You can land back in the city. An autopilot helps new players.'),
  ('Is it a realistic simulator?', 'No, it is an arcade game – easy to start, fun to fly.'),
  ('Does it work on a phone?', 'Yes, with touch controls.')],
 ['free-open-world-games-no-download', 'free-driving-simulator-online', 'free-car-games-for-phone'], 'airplane game browser, flying game online, fighter jet game free, plane simulator browser')

page('zombie-survival-game-free',
 'Free Zombie Survival Game – 2 Player Co-op in Your Browser | ÚSTÍ – City of Angels',
 'Play a free 2-player zombie game: one drives, the other shoots. Survive waves of zombies in a city you can drive through. Browser and mobile.',
 'Free Zombie Survival Game (Co-op)', 'One player drives, the other shoots. Survive the night.', 'zombie.jpg', 'Zombie mode in the city',
 [('Driver and gunner', '<p>Zombie mode is built for two players. One person drives the car through the streets while the other aims the gun. Waves of zombies get tougher, and special types appear – tanks, hunters and exploding ones.</p>'),
  ('Play with a friend', '<p>The mode is made for two players: one drives, one shoots. Open the game with a friend and pick the zombie mode.</p>'),
  ('Upgrade between waves', '<ul><li>Stronger weapons</li><li>Traps on the road</li><li>Nitro boosts for escapes</li></ul>')],
 [('Why two players?', 'The driver and the gunner have different jobs, which makes the mode a team game.'),
  ('Is it free?', 'Yes.'),
  ('Does it need a download?', 'No, it works in the browser.')],
 ['police-chase-game-online', 'free-open-world-games-no-download', 'free-car-games-for-phone'], 'zombie game free, zombie co-op, 2 player zombie game, zombie survival browser')

page('free-driving-simulator-online',
 'Free Driving Simulator Online – Drive a Real City in Your Browser | ÚSTÍ – City of Angels',
 'A free driving game with hills, rain, night and real streets. Drive trucks, hatchbacks and sports cars through a city built from real map data.',
 'Free Driving Simulator Online', 'Hills, rain, bridges and night driving in a city modeled from real map data.', 'bridge.jpg', 'Bridge over the Elbe river',
 [('Real terrain', '<p>The game uses real elevation data. Cars slow down on uphill roads and gain speed downhill, and the camera follows the car smoothly. Go from the river valley up to the housing estates on the hills and feel the difference.</p>'),
  ('Weather and time of day', '<p>Rain, night and a snowy winter season change how the city looks and how the car grips. Street lamps turn on and headlights light up the road.</p>'),
  ('Not a hardcore sim', '<p>This is an arcade-style driving game: easy to start, fun to master. If you want a realistic gearbox simulator, this is not it, but if you want to relax with a car in a living city, it works.</p>')],
 [('Can I free roam?', 'Yes. Open the game and just drive.'),
  ('Are the cars licensed brands?', 'No, cars are original designs without real manufacturer logos.'),
  ('Does it work offline?', 'You need an internet connection to load it the first time.')],
 ['real-city-driving-game-openstreetmap', 'free-car-games-for-phone', 'airplane-flying-game-browser'], 'driving simulator online, free driving game, car driving simulator browser, open city driving')

page('real-city-driving-game-openstreetmap',
 'A Driving Game Set in a Real City – Built from OpenStreetMap | ÚSTÍ – City of Angels',
 'Drive through a game city built from real OpenStreetMap data: Ústí nad Labem, Czech Republic. Real streets, bridges and hills.',
 'A Driving Game in a Real City', 'Ústí nad Labem, Czech Republic – rebuilt from open map data.', 'bridge.jpg', 'Marian Bridge and the river',
 [('Why a real city?', '<p>Fantasy cities are fun, but real cities have personality. Ústí nad Labem sits in a river valley with steep hills on both sides, a big chemical plant, a medieval castle on a rock and a modern cable-stayed bridge. All of this is in the game.</p>'),
  ('How the map was built', '<p>Roads, buildings and water come from OpenStreetMap, an open map made by volunteers around the world. Buildings are placed where the real ones are, shops and cafes are named, and the height of the ground comes from public elevation data.</p>'),
  ('Local color', '<p>You will see the West Station, the Marian Bridge, the Střekov castle, tall housing blocks on Severní Terasa and the Větruše viewpoint. The people in the street talk in Czech – “Dobrý den, pane” (good day, sir) – so you also pick up a bit of the language.</p>')],
 [('Where is Ústí nad Labem?', 'It is in the northwest of the Czech Republic, about 90 km from Prague and close to the German border.'),
  ('Is it a copy of the real city?', 'It is inspired by the real city. Some streets and buildings are simplified.'),
  ('Do I need to know Czech?', 'No. The controls are simple and the guides explain the rest.')],
 ['free-driving-simulator-online', 'czech-games-free-online', 'free-open-world-games-no-download'], 'real city game, openstreetmap game, drive real city game, Czech city game')

page('czech-games-free-online',
 'Free Czech Indie Games You Can Play Online | ÚSTÍ – City of Angels',
 'A free indie action game from the Czech Republic: open city, cars, planes and an original soundtrack. Play it in your browser or on mobile.',
 'A Free Czech Indie Game You Can Play Now', 'Made by a small studio in Ústí nad Labem – with local humor and a soundtrack of original songs.', 'keyart.jpg', 'Key art',
 [('Made in a small city', '<p>ÚSTÍ – City of Angels is created by Zoryx Studio, a small team in the Czech Republic. The goal: an action game that feels like the place it is set in, with real district names, local slang and a bit of dark humor.</p>'),
  ('A soundtrack made for the game', '<p>The in-game radio has 17 stations: rock, phonk, disco, jungle, lo-fi, old-school hip-hop and more. All songs are original, made for the game with the help of AI music tools, and you can listen to them on a free web player too.</p>'),
  ('Why try it', '<ul><li>No download, no account</li><li>Runs on many phones</li><li>New content added often – even a snowy Christmas season</li></ul>')],
 [('Who made this game?', 'Zoryx Studio, from Ústí nad Labem in the Czech Republic.'),
  ('Do I need to speak Czech?', 'No. You can enjoy it without any Czech.'),
  ('Where can I follow updates?', 'Check this site and the game’s pages in the app stores.')],
 ['real-city-driving-game-openstreetmap', 'lofi-phonk-radio-free-offline', 'free-open-world-games-no-download'], 'Czech game, indie game Czech Republic, game from Czech studio')

page('lofi-phonk-radio-free-offline',
 'Free Phonk, Lo-fi and Rock Radio Online – Save Songs Offline | ÚSTÍ RÁDIO',
 'Free online radio with 66 original songs across 17 stations: phonk drift, heavy rock, lo-fi, disco, jungle and old-school hip-hop. Save songs for offline listening.',
 'Free Radio: Phonk, Lo-fi & Rock', '66 original songs, 17 stations, free. Save them offline on your phone.', 'usti_radio_cover.jpg', 'ÚSTÍ RÁDIO cover art',
 [('What you can listen to', '<p>The ÚSTÍ RÁDIO web player has Macht FM, Rock Rádio, Phonk Drift, Disco Ústí, Jungle Střekov, Chemička 174 (drum and bass), old-school hip-hop, lo-fi beats and more. Songs were written and produced for the game with AI music tools.</p>'),
  ('A retro-style player', '<p>The player looks like a classic desktop music player: LCD timer, spectrum equalizer, seek bar and big buttons. It floats on screen while you scroll the song list.</p>'),
  ('Offline on your phone', '<p>Tap the phone icon next to a song, or “Offline all”, and the files are saved in your browser, so they play without a connection.</p>')],
 [('Is the music free?', 'Yes, you can listen and save offline for personal use. Please credit “Music: Zoryx Studio – ÚSTÍ RÁDIO” if you use it in videos.'),
  ('Can I sell the songs?', 'No, commercial use and reuploading as your own is not allowed.'),
  ('Is there an app?', 'You can use the web player on any device. The songs also play inside the game.')],
 ['drift-racing-game-free', 'czech-games-free-online', 'free-car-games-for-phone'], 'free radio online, phonk music free, lofi radio, free music download offline, game soundtrack')

page('play-games-on-iphone-without-app-store',
 'How to Play Games on iPhone Without the App Store (PWA Guide) | ÚSTÍ – City of Angels',
 'Play 3D games on iPhone from Safari: add to Home Screen, full screen, no App Store download needed. Example: a free open-world driving game.',
 'Play Games on iPhone Without the App Store', 'Open the link in Safari, tap Share, then “Add to Home Screen”.', 'ld_lock.jpg', 'Phone lock screen with music controls',
 [('Steps', '<ol><li>Open andelyusti.cz in Safari.</li><li>Tap the Share icon.</li><li>Choose “Add to Home Screen”.</li><li>Open the new icon – it runs full screen like an app.</li></ol>'),
  ('Why use a web game?', '<p>Web games start instantly, take no storage and update by themselves. This game also keeps music playing with the screen locked, with next and previous buttons on the lock screen.</p>'),
  ('If it feels slow', '<p>Close other tabs, lower the graphics in the pause menu and keep the phone cool. Newer iPhones run the game smoothly.</p>')],
 [('Is it safe?', 'Yes. It is a normal web page; you do not install anything.'),
  ('Is there an iOS app?', 'Yes, you can also get it from the App Store.'),
  ('Does it work on Android?', 'Yes, in Chrome or from Google Play.')],
 ['free-car-games-for-phone', 'free-open-world-games-no-download', 'racing-game-no-download-instant'], 'play games iphone without app store, pwa game, add to home screen game, web game iphone')

page('racing-game-no-download-instant',
 'Instant Racing Game – Play in the Browser, No Download | ÚSTÍ – City of Angels',
 'An instant racing game: street races, drift, nitro and police chases. Open the link and play, no download or account.',
 'Instant Racing Game – No Download', 'Open the page. Press play. Race.', 'racestart.jpg', 'Street race start',
 [('Street races', '<p>Races start from marked points across the city. Beat rivals to a finish line, take shortcuts and use nitro at the right moment. A rival may trash-talk you in Czech – you will understand “Seš pomalej jak trolejbus!” (you are slow as a trolleybus) soon enough.</p>'),
  ('Online versus', '<p>There are 1v1 and 2v2 online battles, plus co-op modes.</p>'),
  ('Quick sessions', '<p>Missions are short, so you can play a race in a coffee break or a long open-world session in the evening.</p>')],
 [('How do I start?', 'Open the home page and press Play.'),
  ('Is it free?', 'Yes.'),
  ('Can I play with friends?', 'Yes, via online versus and co-op modes.')],
 ['drift-racing-game-free', 'police-chase-game-online', 'free-car-games-for-phone'], 'racing game no download, instant racing game, browser racing game, street racing online')

page('games-like-gta-for-mobile',
 'Games Like GTA for Phone – Free Open World Alternative You Can Try Now | ÚSTÍ – City of Angels',
 'Looking for free open world action games for your phone? ÚSTÍ – City of Angels is an independent Czech game with cars, planes, missions and police chases. No download.',
 'Free Open World Action Game for Phone', 'If you like open-city action games, here is a free independent one you can try in your browser.', 'street.jpg', 'Street scene',
 [('What this is and is not', '<p>This is an independent Czech game in the open-city action genre: driving, missions, police, planes and a living city. It is not a clone and not affiliated with any big publisher. It is free, small and made by a tiny studio, so do not expect a blockbuster budget – expect a lot of personality.</p>'),
  ('How it differs', '<ul><li>It is set in a real Czech city, not a fictional America</li><li>It runs in a browser and on many phones</li><li>Humor is local: Czech phrases, pub talk and district names</li><li>No shooting at police and no gore</li></ul>'),
  ('Content', '<p>49 missions, dozens of cars, several planes, a zombie co-op mode, online battles, a garage and an original radio with 17 stations.</p>')],
 [('Is this made by a big publisher?', 'No. It is made by Zoryx Studio, a small independent team.'),
  ('Do I need to install?', 'No, play in the browser or use the free app.'),
  ('Can I play on iPhone?', 'Yes.')],
 ['free-open-world-games-no-download', 'free-car-games-for-phone', 'czech-games-free-online'], 'open world games for phone, free action games mobile, open city games')

page('city-of-angels-game',
 'ÚSTÍ – City of Angels (Město andělů) – Official Game Page | Zoryx Studio',
 'Official page of ÚSTÍ – City of Angels (Město andělů): a free open-world action game set in Ústí nad Labem. Play in the browser, get the app, listen to the radio.',
 'ÚSTÍ – City of Angels', 'The official home of the game: play, download, listen.', 'keyart.jpg', 'Key art',
 [('What it is', '<p>ÚSTÍ – City of Angels (Czech: Město andělů) is a free open-world action game set in the real city of Ústí nad Labem, Czech Republic. Cars, planes, missions, police chases, a zombie co-op mode, online versus and a 17-station original radio.</p>'),
  ('Where to play', '<ul><li><a href="/">Play in the browser</a></li><li><a href="' + PLAY + '" rel="noopener">Google Play</a></li><li><a href="' + APPS + '" rel="noopener">App Store</a></li><li><a href="https://github.com/sapog11/GTA_2_racing/releases/download/desktop/USTI-Mesto-andelu.exe" rel="nofollow">Windows (.exe)</a></li></ul>'),
  ('Guides', '<p>See all our <a href="/en/guides/">game guides</a> for controls, tips and the story of the city.</p>')],
 [('How do you say the name?', '“OOST-ee MYES-to AN-del-oo.” It means “Ústí – City of Angels”.'),
  ('Who makes it?', 'Zoryx Studio, Czech Republic.'),
  ('Is it free?', 'Yes.')],
 ['free-open-world-games-no-download', 'czech-games-free-online', 'lofi-phonk-radio-free-offline'], 'Usti Mesto Andelu, City of Angels game, Usti game, Zoryx Studio')

SLUGS = {p['slug']: p for p in P}

CSS = """:root{--bg:#07080c;--fg:#f2f2f7;--mut:#b9b6c8;--acc:#ffcc1a;--card:#141522}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 Oswald,system-ui,sans-serif}a{color:var(--acc)}
header{position:relative;min-height:52vh;display:flex;align-items:flex-end;background:#000 center/cover}header:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,8,12,.15),rgba(7,8,12,.96))}
.in{position:relative;z-index:1;max-width:900px;margin:0 auto;padding:22px 16px;width:100%}h1{font:400 clamp(36px,7vw,64px)/1.02 Bangers,sans-serif;letter-spacing:2px;margin:0 0 10px;color:var(--acc);text-shadow:0 4px 0 #000}
.sub{font-size:clamp(17px,2.6vw,21px);margin:0 0 16px}.play{display:inline-block;padding:13px 28px;border-radius:14px;background:linear-gradient(135deg,#ff3d6e,#a35cff);color:#fff;text-decoration:none;font:400 27px Bangers,sans-serif;letter-spacing:2px;border:2px solid #fff}
.st{display:inline-flex;flex-direction:column;margin:12px 8px 0 0;padding:7px 16px;min-width:140px;border-radius:12px;background:#000;border:1px solid #888;color:#fff;text-decoration:none;line-height:1.15}.st small{font-size:11px;color:#ccc}.st b{font:600 19px Oswald,sans-serif}
main{max-width:900px;margin:0 auto;padding:6px 16px 36px}h2{font:400 30px Bangers,sans-serif;letter-spacing:1.5px;color:var(--acc);margin:30px 0 8px}ul,ol{padding-left:22px}li{margin:4px 0}
details{background:var(--card);border-radius:12px;padding:10px 14px;margin:8px 0}summary{cursor:pointer;font-weight:600}.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;padding:0;list-style:none}.rel li{background:var(--card);border-radius:12px;padding:12px 14px}
footer{max-width:900px;margin:0 auto;padding:16px;color:var(--mut);font-size:13px;border-top:1px solid #222}nav{font-size:14px;margin-bottom:8px}nav a{color:var(--mut)}"""

def e(s): return html.escape(s, quote=True)

def head(title, desc, url, kw, img, extra_ld=''):
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(kw)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ÚSTÍ – City of Angels"><meta property="og:locale" content="en_US"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/art/{img}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}/art/{img}">
<meta name="theme-color" content="#07080c"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{extra_ld}<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bangers&family=Oswald:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
'''

def build(p):
    url = f'{BASE}/en/{p["slug"]}/'
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p['title'], "url": url, "description": p['desc'], "inLanguage": "en",
           "isPartOf": {"@type": "WebSite", "name": "ÚSTÍ – City of Angels", "url": BASE + "/"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/en/"},
              {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/en/guides/"},
              {"@type": "ListItem", "position": 3, "name": p['h1'], "item": url}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]
    h = head(p['title'], p['desc'], url, p['kw'], p['img'], '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
    h += f'<header style="background-image:url(/art/{p["img"]})"><div class="in"><nav><a href="/en/">Home</a> › <a href="/en/guides/">Guides</a></nav><h1>{e(p["h1"])}</h1><p class="sub">{e(p["sub"])}</p><a class="play" href="/">▶ PLAY FREE</a><br><a class="st" href="{PLAY}" rel="noopener"><small>Get it on</small><b>Google Play</b></a><a class="st" href="{APPS}" rel="noopener"><small>Download on the</small><b>App Store</b></a></div></header>\n<main>\n'
    for t, body in p['sections']:
        h += f'<h2>{e(t)}</h2>{body}\n'
    h += '<h2>FAQ</h2>' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq']) + '\n'
    h += '<h2>More guides</h2><ul class="rel">' + ''.join(f'<li><a href="/en/{s}/">{e(SLUGS[s]["h1"])}</a><br><small>{e(SLUGS[s]["sub"])}</small></li>' for s in p['related']) + '</ul>\n'
    h += f'</main><footer>{DISC}<br>© 2026 Zoryx Studio • <a href="/en/">Home</a> • <a href="/en/guides/">All guides</a> • <a href="/radio">Radio</a> • <a href="/privacy/">Privacy</a></footer></body></html>\n'
    d = os.path.join(OUT, 'en', p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)

def hub():
    url = BASE + '/en/guides/'
    title = 'Game Guides: Free Open World, Driving, Flying, Zombie and Music | ÚSTÍ – City of Angels'
    desc = 'Guides and landing pages for ÚSTÍ – City of Angels, a free open-world action game from the Czech Republic: controls, cars, planes, zombie mode, radio and more.'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "inLanguage": "en"},
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{BASE}/en/{p["slug"]}/', "name": p['h1']} for i, p in enumerate(P)]}]
    h = head(title, desc, url, 'free open world game, free car games, police chase game, drift game, zombie game, flying game, free radio', 'keyart.jpg', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
    h += f'<header style="background-image:url(/art/keyart.jpg)"><div class="in"><nav><a href="/en/">Home</a></nav><h1>Game Guides</h1><p class="sub">Everything about ÚSTÍ – City of Angels, a free open-world action game.</p><a class="play" href="/">▶ PLAY FREE</a></div></header><main><ul class="rel">'
    h += ''.join(f'<li><a href="/en/{p["slug"]}/"><b>{e(p["h1"])}</b></a><br><small>{e(p["sub"])}</small></li>' for p in P)
    h += f'</ul></main><footer>{DISC}<br>© 2026 Zoryx Studio • <a href="/en/">Home</a> • <a href="/radio">Radio</a></footer></body></html>\n'
    d = os.path.join(OUT, 'en', 'guides'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)

def sitemap():
    p = os.path.join(OUT, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'<url><loc>https://andelyusti\.cz/en/(guides|[a-z0-9-]+)/</loc>.*?</url>', '', s, flags=re.S) if False else s
    # drop previously generated entries then re-add
    s = re.sub(r'<url><loc>' + re.escape(BASE) + r'/en/[a-z0-9-]+/</loc><lastmod>[^<]*</lastmod><changefreq>monthly</changefreq><priority>0\.7</priority></url>', '', s)
    s = re.sub(r'<url><loc>' + re.escape(BASE) + r'/en/guides/</loc>.*?</url>', '', s)
    add = f'<url><loc>{BASE}/en/guides/</loc><lastmod>2026-12-22</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>'
    add += ''.join(f'<url><loc>{BASE}/en/{p["slug"]}/</loc><lastmod>2026-12-22</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' for p in P)
    s = s.replace('</urlset>', add + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)

for p in P: build(p)
hub(); sitemap()
print(len(P), 'pages')
