# Story ledger for news-image-20261203, ROUTE B (top-story-led).
# Every story was verified against at least one real source on 3 Dec 2026
# (see stories.md for URLs + first-reported times). Dates are the dates the
# event happened or was first reported; NOTHING is presented as 3 Dec unless
# it happened / was first reported on 3 Dec. Items dated 1-2 Dec are the
# latest developments still leading the news on the morning of 3 Dec, and
# each carries its true date in the image.
#
# Copy budget (measured against DejaVu at render sizes, 246px cards):
#   headline <= 50 chars (2 lines), summary <= 72 chars (2 lines),
#   why <= 34 chars (1 line), one-liner <= 58 chars, number label <= 20.
#
# Source-label levels:
#   OFFICIAL - stated by a government, agency, or the family concerned
#   REPORTED - corroborated by multiple independent outlets
#   CLAIM    - stated by one side/source, not yet independently confirmed
#   SOURCES  - "sources say" / unnamed-source reporting

HERO = {
    "kicker": "TOP STORY  ·  EAST ASIA  ·  DIPLOMACY",
    "headline": "KIM HEADS HOME AFTER HISTORIC BEIJING SUMMIT",
    "sub": ("North Korea's Kim Jong Un closes his first state visit to China in 44 years: "
            "a 21-gun salute, two hours of talks with Xi Jinping on Tue 2 Dec, a state "
            "banquet — and, Seoul expects, the train home today, Thu 3 Dec."),
    "why": "WHY IT MATTERS: Beijing reasserts itself as Pyongyang's patron — days before the G20.",
    "facts": "21-GUN SALUTE  ·  2-HOUR TALKS  ·  7TH TRIP SINCE 2018  ·  FIRST STATE VISIT IN 44 YEARS",
}

# 12 illustrated cards: region, field, date label, headline, summary, why,
# source label + outlet.
CARDS = [
    {
        "region": "EUROPE", "field": "WAR", "date": "TUE 1 DEC",
        "headline": "KYIV HIT IN DAYLIGHT; UK ENVOY'S HOME STRUCK",
        "summary": "4 ballistic + 36 cruise missiles, ~100 drones; 6 killed, 60+ hurt.",
        "why": "WHY: A rare daytime barrage.",
        "label": "REPORTED", "outlet": "AP / BBC / Reuters",
        "icon": "burst", "color": "#16324f",
    },
    {
        "region": "WEST AFRICA", "field": "MIGRATION", "date": "1-2 DEC",
        "headline": "100+ FEARED DEAD AS MIGRANT BOAT CAPSIZES",
        "summary": "Boat left Senegal with ~300 aboard for Spain; ran out of food, water.",
        "why": "WHY: 2026's worst Atlantic wreck.",
        "label": "CLAIM", "outlet": "IOM / Reuters — toll disputed",
        "icon": "boat", "color": "#1e6b52",
    },
    {
        "region": "GLOBAL", "field": "DEFENCE", "date": "1-2 DEC",
        "headline": "PENTAGON CONFIRMS CHINA TESTED SPACE WEAPON",
        "summary": "Reuters: a kinetic weapon tested in low orbit in late October.",
        "why": "WHY: Space is now a battlefield.",
        "label": "SOURCES", "outlet": "Reuters / AP / Pentagon",
        "icon": "satellite", "color": "#3b2f6b",
    },
    {
        "region": "MIDDLE EAST", "field": "SANCTIONS", "date": "1-2 DEC",
        "headline": "EU BOARDS SHADOW-FLEET TANKER, LETS IT SAIL ON",
        "summary": "Spanish commandos fast-roped onto Soufia 1; ATALANTA's first boarding.",
        "why": "WHY: Easier to board than to stop.",
        "label": "OFFICIAL", "outlet": "EUNAVFOR ATALANTA",
        "icon": "tanker", "color": "#7a4a12",
    },
    {
        "region": "EUROPE", "field": "FILM", "date": "TUE 1 DEC",
        "headline": "MICHAEL CAINE DIES AT 93, CINEMA ICON",
        "summary": "Two Oscars, ~200 films, Alfie to Batman. Died peacefully at home.",
        "why": "WHY: Seven decades on screen.",
        "label": "OFFICIAL", "outlet": "Family statement",
        "icon": "reel", "color": "#16324f",
    },
    {
        "region": "EAST ASIA", "field": "HERITAGE", "date": "TUE 1 DEC",
        "headline": "CHINESE CUISINE JOINS UNESCO HERITAGE LIST",
        "summary": "Inscribed in Xiamen; China now leads the world with 46 items.",
        "why": "WHY: Food as living heritage.",
        "label": "OFFICIAL", "outlet": "UNESCO / Xinhua",
        "icon": "bowl", "color": "#a31621",
    },
    {
        "region": "MIDDLE EAST", "field": "POLITICS", "date": "MON 1 DEC",
        "headline": "TRUMP AND EISENKOT TALK IRAN IN FIRST CALL",
        "summary": "30 minutes on Iran, Hamas and the Accords. Eisenkot must form a govt.",
        "why": "WHY: Israel's next PM decided.",
        "label": "REPORTED", "outlet": "AP / Reuters / Yashar",
        "icon": "phone", "color": "#7a4a12",
    },
    {
        "region": "MIDDLE EAST", "field": "TECH", "date": "28 NOV-2 DEC",
        "headline": "DID IRAN FIGHT THE US WITH STARLINK?",
        "summary": "WaPo says Iran used it for drone strikes; SpaceX: 'patently false'.",
        "why": "WHY: A civilian net in a war row.",
        "label": "CLAIM", "outlet": "WaPo — denied by SpaceX",
        "icon": "dish", "color": "#7a4a12",
    },
    {
        "region": "SOUTHERN AFRICA", "field": "JUSTICE", "date": "WED 2 DEC",
        "headline": "122 BODIES FOUND IN CAPE TOWN FUNERAL PROBE",
        "summary": "122 bodies in cemeteries and a store; 30 identified. Wood ash alleged.",
        "why": "WHY: Four fraud cases opened.",
        "label": "OFFICIAL", "outlet": "SAPS / Western Cape police",
        "icon": "gavel", "color": "#1e6b52",
    },
    {
        "region": "SOUTH ASIA", "field": "PARLIAMENT", "date": "TUE 1 DEC",
        "headline": "INDIA VOTES TO EXPAND PARLIAMENT TO 850",
        "summary": "Lok Sabha passes delimitation bills 363-166, with a 33% women's quota.",
        "why": "WHY: Indian democracy redrawn.",
        "label": "OFFICIAL", "outlet": "Lok Sabha / PRS",
        "icon": "dome", "color": "#b45309",
    },
    {
        "region": "SOUTH ASIA", "field": "SPORT", "date": "TUE 1 DEC",
        "headline": "RAIN SAVES INDIA AS NZ TEST ENDS DRAWN",
        "summary": "Christchurch washed out; series 0-0. KL Rahul is player of the series.",
        "why": "WHY: Unbeaten in NZ since 2009.",
        "label": "REPORTED", "outlet": "Reuters / Hindustan Times",
        "icon": "bat", "color": "#b45309",
    },
    {
        "region": "SPACE", "field": "SPACE SCIENCE", "date": "TODAY 3 DEC",
        "headline": "EUROPA CLIPPER SWINGS PAST EARTH TODAY",
        "summary": "NASA craft flies ~3,200 km over Africa at 20:14 UTC; Jupiter in 2030.",
        "why": "WHY: Slingshot to an alien ocean.",
        "label": "OFFICIAL", "outlet": "NASA",
        "icon": "probe", "color": "#3b2f6b",
    },
]

# 27 one-line stories: each <= 58 chars (fits a 330px column at 10px).
ONELINERS = [
    ("ALASKA M7.5 — tsunami warning, later lifted (30 Nov)", "SEISMOLOGY"),
    ("MEXICO M6.8 — Chiapas quake, 4 hurt, no deaths (30 Nov)", "SEISMOLOGY"),
    ("CALIFORNIA M5.0 — third quake in three days (29 Nov)", "SEISMOLOGY"),
    ("'SLOPAGANDA' — Oxford Word of the Year 2026 (1 Dec)", "LANGUAGE"),
    ("SUPA DEBUTS — Metaplanet Bitcoin firm lists today (3 Dec)", "MARKETS"),
    ("CHRISTMAS TREE — 104th lighting tonight (3 Dec)", "CEREMONY"),
    ("SENSEX SLIDES — down 852 pts to 83,630, 2nd day (2 Dec)", "MARKETS"),
    ("TATA BACKS AIR INDIA — ₹11,500 cr after big loss (2 Dec)", "BUSINESS"),
    ("TRUMP MEETS ALIYEV — Azerbaijan president in DC (1 Dec)", "DIPLOMACY"),
    ("MOSCOW WARNS DIPLOMATS — 'Leave Kyiv now' (1 Dec)", "WAR"),
    ("CHERKASY BRIDGE HIT — key Dnipro crossing struck (1 Dec)", "WAR"),
    ("LAKENHEATH — US repels drones over RAF base (28 Nov)", "DEFENCE"),
    ("G20 LOOMS — Xi due to meet Trump a 4th time, Miami (Dec)", "DIPLOMACY"),
    ("PERU SEIZES 677 WILDLIFE SPECIMENS in luggage (1 Dec)", "WILDLIFE"),
    ("CHESS: GUKESH HELD — 3rd straight draw vs Sindarov (1 Dec)", "SPORT"),
    ("MERGER VOTE OFF — Air Industries postpones vote (2 Dec)", "BUSINESS"),
    ("RUSSIA'S COSTLIEST MONTH — Nov losses highest (1 Dec)", "WAR"),
    ("DNIPRO BRIDGES SHUT — all Kyiv crossings closed (1 Dec)", "WAR"),
    ("NETANYAHU FIGHTS BACK — calls mass protest (1 Dec)", "POLITICS"),
    ("NO IRAN DEAL NEEDED — Trump: 'We don't need one' (1 Dec)", "POLITICS"),
    ("UNESCO MEETS ON — Xiamen weighs nominations (1-2 Dec)", "HERITAGE"),
    ("SOUTH AFRICA DEMANDS ANSWERS — full probe urged (2 Dec)", "JUSTICE"),
    ("MAURITANIA TOLL DISPUTED — officials say up to 224 (2 Dec)", "MIGRATION"),
    ("KIM'S MESSAGE — visit shows China's stature (2 Dec)", "DIPLOMACY"),
    ("SPACE WEAPON 'NO DEBRIS' — test left no hazard (1 Dec)", "DEFENCE"),
    ("SOUFIA 1'S PAST — 3m bbl Iranian crude since 2021 (2 Dec)", "SANCTIONS"),
    ("CAINE'S FAREWELL — retired in 2023, 'The Great Escaper'", "FILM"),
]

# Numbers bar: (big figure, label <= 20 chars). All figures from the ledger.
NUMBERS = [
    ("21", "gun salute for Kim"),
    ("100+", "dead off Mauritania"),
    ("122", "bodies in Cape Town"),
    ("363-166", "Lok Sabha vote"),
    ("3,200 km", "Clipper Earth pass"),
    ("46", "UNESCO items: China"),
    ("93", "Michael Caine's age"),
]

# UTC timeline strip: (UTC time/date, label) — labels are one-liners,
# truncated by the renderer to fit their segment.
TIMELINE = [
    ("29 NOV", "California M5.0"),
    ("30 NOV 03:07", "Alaska M7.5"),
    ("30 NOV 13:36", "Mexico M6.8"),
    ("1 DEC", "Kyiv · Caine · UNESCO"),
    ("2 DEC", "Space weapon · 122 bodies"),
    ("3 DEC", "Kim home · SUPA lists"),
    ("3 DEC 20:14", "Clipper closest approach"),
]

# Numbered map points: (number, name, x fraction, y fraction) on the map panel.
MAP_POINTS = [
    (1, "BEIJING", 0.82, 0.30),
    (2, "KYIV", 0.52, 0.22),
    (3, "NOUADHIBOU", 0.44, 0.52),
    (4, "CAPE TOWN", 0.55, 0.80),
    (5, "MEXICO CITY", 0.14, 0.48),
    (6, "ALEUTIANS", 0.07, 0.18),
    (7, "NEW DELHI", 0.70, 0.42),
    (8, "JERUSALEM", 0.57, 0.38),
    (9, "ARABIAN SEA", 0.66, 0.58),
    (10, "WASHINGTON", 0.22, 0.32),
]

# Older stories deliberately EXCLUDED from the day's news (with reasons).
EXCLUDED = [
    ("Shenzhou-24 crewed launch — 25 Nov", "too old; background only"),
    ("Xi–Trump–Putin meeting in Shenzhen — ~19 Nov", "last month's summit, not today's"),
    ("US–Israel strikes on Iran began — 28 Feb", "the war's start; context, not 3 Dec news"),
    ("Kim's Beijing parade with Putin — Sep 2025", "last year, not this visit"),
]

COUNTS = {
    "stories": 1 + len(CARDS) + len(ONELINERS),
    "regions": 10,
    "fields": 19,
}
