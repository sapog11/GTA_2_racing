# GDC Vault: что полезно для «ÚSTÍ – Město andělů»

Источник: только описания (Overview) бесплатных докладов на gdcvault.com, GDC 2022–2026 (каталог ~5000 сессий, отобрано ~113 по темам игры). Видео и слайды не смотрел (часть закрыта для не-членов), поэтому выводы = то, что заявлено в аннотациях. Ссылки: https://gdcvault.com/play/<ID>/

## Что взять, по темам игры

### 1. Миссии, побочки, открытый мир
- **10 Key Quest Design Lessons from Witcher 3 and Cyberpunk 2077** (Pawel Sasko, CDPR, 1028897): 10 универсальных правил дизайна квестов. Подходит как чек-лист для наших миссий («Útěk po loupeži» и др.).
- **Rebuilding the Open World Loop in Marvel's Spider-Man 2** (Insomniac, 1034218): почему пришлось переделать цикл открытого мира и какие элементы работают у других игр. Нам: как выстроить цикл «поездка → активность → награда» вместо кругов по городу.
- **Level and Quest Design Collaboration from Skyrim to Starfield** (1034611) и **The Flame: multi-quest arc** (Insomniac, 1034615): как строить многоквестовые арки из побочек. Нам: сюжетные арки (Kája, Doktor Rap) из серии коротких миссий.
- **Pitching and Workshopping Side Quests for Horizon Forbidden West** (Guerrilla, 1029126): процесс питча побочек в маленькой команде.
- **Time-Limited Open Worlds for Summer Events** (Genshin, 1034374): события на ограниченное время поверх готового мира. Нам: сезонные события в Ústí (Vánoce, Ústecké slavnosti).
- **Making Player Choices Feel Like They Matter** (1028017) и **Let Players Break Your Story** (1027952): как давать выбор без раздувания сценария.

### 2. Живой город, NPC, трафик
- **Supporting Thousands of NPCs in Kingdom Come: Deliverance 1/2** (Warhorse, 1035718): ~2400 NPC с распорядком дня, симуляция вокруг игрока. Нам: уровни детализации поведения пешеходов (далеко = простая логика).
- **The Secret Lives of NPCs: Wayward Strand** (1029194): NPC заняты своими делами, а не ждут игрока.
- **Building Night City: The Technology of Cyberpunk 2077** (1028981) и **The Job System in Cyberpunk 2077** (1034234): как масштабировать город на CPU.
- **Distant-City LODs in Spider-Man 2** (Insomniac, 1034403): автоматизация LOD для далёких кварталов (нам: дальний город дешёвыми упрощёнными блоками).
- **Living in Procedural Worlds: Creature Movement and Spawning** (Nightingale, 1028930): правила спавна, чтобы мир не «ломался» перед глазами игрока.

### 3. Машины, гонки, баланс
- **Reinforcement Learning for Efficient Cars and Tracks Design in Racing Games** (NetEase, 1028060): ИИ проверяет, как каждая машина проходит каждую трассу. Нам: автотест баланса 16 машин на маршрутах.
- **Achieving High-Quality 90fps Realism in a Mobile Game (ACE Racer)** (NetEase, 1028909): как держать частоту кадров в реалистичной гоночной игре на телефоне.
- **Farming Simulator Vehicle Integration Pipeline** (GIANTS, 1034645): конвейер от статичной 3D-модели до управляемой машины с анимацией (части, колёса, двери). Прямая аналогия нашему делению машин на Body_/Wheel_/Glass_.
- **Chaos Physics in LEGO Fortnite** (1034659) и **Dynamic Destruction in UE5** (1035357), **PUBG MOBILE: Fully Destructible World On Mobile** (1035374): разрушаемость на мобильных; пригодится для урона и обломков при таране.

### 4. Онбординг, удержание, экономика
- **Start Right, Start Fun: Onboarding (A-G-E model)** (Tencent, 1034824): методика по данным 100+ мобильных F2P-игр. Нам: первые 2 минуты (меню → первая миссия), где у нас сейчас баг с миссией.
- **Teaching Complex Games: Onboarding Redesign for Rainbow Six Siege** (1034331): как не перегрузить новичка механиками (у нас их много: оружие, самолёты, тюнинг).
- **F2P Indie Acquisition, Retention, Monetization Tactics** (Kooapps, 1029073): тактики для инди на мобайле.
- **Wordscapes: How Design and Analytics Keep a Blockbuster Growing** (1029426): связка дизайна и аналитики для долгой жизни.
- **Playtesting your Game Economy: Marvel Strike Force** (1029078): как тестировать экономику до релиза. Нам: цены машин/улучшений и доход за миссии.
- **1000 Hours of Difficulty: How Destiny Builds Systemic Challenge** (1028239) и **8 Flavors of Difficulty** (1035713): виды сложности, а не одна «ручка».
- **Empower Your Players: Difficulty Modes into Accessibility** (1034204): режимы сложности как доступность.
- **PAYDAY 2: Telemetry to Increase Engagement** (1028026): сообщество-челленджи на основе телеметрии.

### 5. Производство маленькой командой
- **Playtesting Process for Ultra Small Teams** (1035935) и **Never Skip Playtest Day** (1029191), **Too Much Playtesting?** (1034414): лёгкий повторяемый процесс 1-на-1 тестов. Нам: регулярные тесты на реальных телефонах.
- **Testing Empowered: ML-based playtesting** (1034179): автоматические прогоны для малых команд.
- **The Most Important Question in Game Development** (Obsidian, 1029358): один вопрос для решений при конфликте целей.
- **Developing Large Procedural Systems with Low Friction** (Epic, 1035643) и **The Procedural Way: Mega City** (Tencent, 1035413): процедурное создание больших городов; нам: наши квартальные генераторы.
- **Rethinking Mobile Game Discovery & Growth** (1034206) и **Winning the Launch** (1028165): рост без большого бюджета.

## Что НЕ нам (чтобы не тратить время)
Ray tracing (Intel/NVIDIA/AMD), Meta Quest/VR, блокчейн/NFT, серверное масштабирование на сотни тысяч игроков.

## Предложения для нашей игры (только из материалов выше)
1. Прогнать миссии по 10 урокам квест-дизайна CDPR и переписать цели миссий (ясная цель, награда, отдельный маркер).
2. Построить цикл открытого мира по разбору Spider-Man 2: активности вокруг маршрута, а не круги по городу.
3. Пересобрать первые 2 минуты по модели онбординга Tencent (A-G-E) и поэтапно вводить механики (оружие, самолёты, тюнинг), как в R6 Siege.
4. Автотест баланса машин: симулировать прохождение маршрутов каждой машиной (идея NetEase RL; на старте без RL, просто прогон ботов по маршруту).
5. NPC с упрощёнными уровнями поведения по расстоянию (Warhorse) и упрощённым дальним городом (Insomniac).
6. Лёгкий регулярный плейтест на 3–5 людях (идеи малых студий) плюс простая телеметрия: где игроки бросают.
7. Сезонные события (Genshin): временные миссии/декорации поверх мира.
8. Режимы сложности как доступность (AbleGamers).
