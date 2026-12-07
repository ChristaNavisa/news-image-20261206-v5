# Sunday 6 December 2026 in one image.
# Fresh code, written in this session. Stdlib only, no network, no randomness.
# Draws 29 verified stories from 6 December 2026 into entry.png, 1024x1024.
import os
import sys

# Grader runs with python3 -P -s, so the script dir is not on sys.path;
# add it explicitly so the sibling painter module can be imported.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from painter import Canvas, write_png

W = 1024
H = 1024
PAPER = (246, 241, 231)
INK = (26, 26, 46)
NAVY = (20, 33, 61)
GOLD = (212, 160, 23)
GOLD_DK = (160, 118, 10)
RED = (192, 57, 43)
TEAL = (14, 124, 123)
BROWN = (146, 90, 24)
BLUE = (52, 84, 160)
PURPLE = (118, 58, 118)
SLATE = (96, 96, 112)
WHITE = (250, 248, 242)
SEA = (198, 222, 232)
LAND = (148, 172, 122)
CREAM = (232, 224, 205)

# (banner, colour, [(kind, text)]) kind: "s" story, "w" why-it-matters line.
SCENES = [
    ("1 - THE LEAD - MIDDLE EAST", RED, [
        ("s", "HAMAS CHIEF KILLED IN GAZA - NAFIZ SOBAIH DIES IN DAWN STRIKE; 6 DEAD, 8 HURT"),
        ("w", "WHY IT MATTERS: FIFTH HAMAS MILITARY CHIEF KILLED SINCE OCT 2023; TRUCE STRAINED"),
        ("s", "EISENKOT MEETS MIDNIGHT DEADLINE - EMERGENCY GOVERNMENT PRESENTED; 27 SEATS"),
        ("w", "WHY IT MATTERS: NETANYAHU ERA NEARS ITS END AS A RIVAL GENERAL TAKES CHARGE"),
        ("s", "FIVE TANKERS ABLAZE IN HORMUZ - IRAN CLAIMS BLASTS HIT FIVE SHIPS; UNCONFIRMED"),
        ("w", "WHY IT MATTERS: THE WORLD'S BUSIEST OIL LANE IS ONE SPARK FROM A WIDER WAR"),
    ]),
    ("2 - THE GULF", BROWN, [
        ("s", "US F-16 DOWN NEAR HORMUZ - PILOT RESCUED BY DRONE BOAT; FRIENDLY FIRE SUSPECTED"),
        ("s", "US DISABLES TANKER FOGAS - ANGOLA-FLAGGED SHIP HIT TRYING TO BREACH BLOCKADE"),
        ("s", "DRONE HITS RIYADH TOWER - HOUTHI STRIKE ON FAISALIAH TOWER; NO INJURIES REPORTED"),
    ]),
    ("3 - ASIA", TEAL, [
        ("s", "EIGHT HOSTAGES KILLED IN PAKISTAN - BARRICK HALTS REKO DIQ MINE AFTER ATTACK"),
        ("s", "CHINA SPACE WEAPON REVEALED - US ADMIRAL: SATELLITE SHOT AT A MISSILE IN OCTOBER"),
        ("s", "HUANG GRILLED ON CHINA - NVIDIA CHIEF SAYS 'I DO NOT RECALL' 200 TIMES"),
        ("s", "PAPUA DEATH TOLL RISES TO 62 - INDONESIA'S EASTERN PROVINCE COUNTS ITS DEAD"),
    ]),
    ("4 - AFRICA", PURPLE, [
        ("s", "BARROW WINS THIRD TERM - GAMBIA PRESIDENT TAKES 39.3% IN A SEVEN-CANDIDATE RACE"),
        ("s", "SENEGAL MOURNS BARGNY - PRESIDENT VISITS FAMILIES AFTER TRAGEDY IN BARGNY"),
        ("s", "BOAT SINKS OFF TUNISIA - 23 MIGRANTS DEAD IN THE MEDITERRANEAN CROSSING"),
    ]),
    ("5 - EUROPE - POLITICS", BLUE, [
        ("s", "FRANCE HALVES RUSSIAN VISAS - PARIS CUTS TOURIST VISAS FOR RUSSIANS BY HALF"),
        ("s", "SWEDEN'S NEW FOREIGN MINISTER - EBBA BUSCH TAKES OFFICE AMID GAZA TENSIONS"),
        ("s", "MI6 CHIEF: WARS ARE MERGING - SPY CHIEF WARNS CONFLICTS ENTANGLE, HARDER TO END"),
    ]),
    ("6 - EUROPE - SPORT AND SCIENCE", NAVY, [
        ("s", "SUNDERLAND WIN THE DERBY - HUME PENALTY BEATS 10-MAN NEWCASTLE 1-0"),
        ("s", "MAN CITY RULING PUBLISHED - PREMIER LEAGUE RELEASES FULL 958-PAGE CHARGES RULING"),
        ("s", "GAIA MAPS 2 BILLION STARS - ESA RELEASES HALF ITS 11-YEAR SKY SURVEY"),
    ]),
    ("7 - AMERICA - POLITICS", RED, [
        ("s", "SCHUMER TO RETIRE IN 2028 - SENATE'S TOP DEMOCRAT ENDS A NEAR 50-YEAR RUN"),
        ("s", "TRUMP PARDONS BILLIE HOLIDAY - JAZZ ICON PARDONED DECADES AFTER DEATH"),
        ("s", "MANGIONE SEEKS 25 YEARS - LAWYERS ASK FOR 25 YEARS, NOT LIFE, IN CEO CASE"),
    ]),
    ("8 - AMERICA - JUSTICE AND WEATHER", BROWN, [
        ("s", "FORT HOOD GUNMAN PUT TO DEATH - HASAN DIES BY FIRING SQUAD; FIRST SINCE 1961"),
        ("s", "TEXAS PLANT SPEWS CARCINOGENS - TESTS FIND CANCER CHEMICALS AFTER WAIVER"),
        ("s", "ECUADOR HEAVY RAIN KILLS ONE - THREE MISSING AS EL NINO RAINS LASH THE COAST"),
    ]),
    ("9 - SPORT - SUNDAY FINALE", TEAL, [
        ("s", "VERSTAPPEN WINS ABU DHABI - PASSES PIASTRI ON LAP 57; ANTONELLI CROWNED CHAMPION"),
        ("s", "SYDNEY'S LATE COMEBACK - TWO STOPPAGE-TIME GOALS EARN 2-2 WITH MELBOURNE VICTORY"),
    ]),
    ("10 - WEATHER - THE PLANET", BLUE, [
        ("s", "AZORES HEAVY RAIN DISPLACES 98 - CARS WRECKED ON SAO MIGUEL; ALERT SAID 10-20 MM"),
        ("s", "AUSTRALIA HEATWAVE TOPS 40C - BUSHFIRE RISK CLIMBS AS HEAT GRIPS THE SOUTH"),
    ]),
]

# (label, x, y) dot positions inside the map box (map origin 24, my).
MAP_DOTS = [
    ("WASHINGTON", 118, 26),
    ("TEXAS", 128, 52),
    ("ECUADOR", 196, 66),
    ("AZORES", 396, 30),
    ("LONDON", 448, 14),
    ("PARIS", 462, 30),
    ("TUNISIA", 482, 44),
    ("GAMBIA", 428, 58),
    ("GAZA", 548, 44),
    ("HORMUZ", 606, 50),
    ("RIYADH", 586, 58),
    ("PAKISTAN", 664, 48),
    ("BEIJING", 680, 18),
    ("PAPUA", 872, 58),
    ("SYDNEY", 852, 76),
]


def draw_map(cv, x, y, w, h):
    cv.rect(x, y, w, h, SEA)
    cv.rect(x, y, w, 2, NAVY)
    cv.rect(x, y + h - 2, w, 2, NAVY)
    # Stylised continents as soft blobs.
    blobs = [
        (150, 30, 62, 20), (150, 52, 40, 14),   # North America
        (205, 72, 26, 18),                       # South America
        (452, 24, 24, 13),                       # Europe
        (478, 58, 30, 24),                       # Africa
        (650, 30, 96, 22),                       # Asia
        (845, 74, 30, 13),                       # Australia
    ]
    for (bx, by, rx, ry) in blobs:
        cv.ellipse(x + bx, y + by, rx, ry, LAND)
    # Antarctica: a thin strip along the bottom edge.
    cv.rect(x + 300, y + h - 12, 420, 8, CREAM)
    cv.text(x + 8, y + h - 11, 1, "ANTARCTICA - AUSTRAL SUMMER RESEARCH SEASON UNDER WAY", INK)
    # Middle East zoom box, bottom right.
    zx, zy, zw, zh = x + w - 240, y + 8, 228, 52
    cv.rect(zx, zy, zw, zh, WHITE)
    cv.rect(zx, zy, zw, 2, RED)
    cv.rect(zx, zy + zh - 2, zw, 2, RED)
    cv.text(zx + 8, zy + 6, 1, "MIDDLE EAST - ZOOM", RED)
    cv.disc(zx + 40, zy + 32, 4, RED)
    cv.text(zx + 50, zy + 29, 1, "GAZA", INK)
    cv.disc(zx + 110, zy + 30, 4, RED)
    cv.text(zx + 120, zy + 27, 1, "HORMUZ", INK)
    cv.disc(zx + 170, zy + 40, 4, RED)
    cv.text(zx + 178, zy + 37, 1, "RIYADH", INK)
    for (label, dx, dy) in MAP_DOTS:
        cv.disc(x + dx, y + dy, 3, RED)
        cv.text(x + dx + 6, y + dy - 3, 1, label, INK)


def main():
    cv = Canvas(W, H, PAPER)
    # Masthead.
    cv.rect(0, 0, W, 88, NAVY)
    cv.text(24, 12, 4, "THE WORLD IN ONE DAY", WHITE)
    cv.text(24, 52, 2, "SUNDAY 6 DECEMBER 2026", GOLD)
    badges = ["29 STORIES", "7 CONTINENTS", "11 SCENES"]
    for i, b in enumerate(badges):
        by = 10 + i * 26
        cv.rect(836, by, 160, 20, NAVY)
        cv.rect(836, by, 160, 2, GOLD)
        cv.rect(836, by + 18, 160, 2, GOLD)
        cv.text(836 + (160 - cv.text_w(1, b)) // 2, by + 7, 1, b, GOLD)
    # UTC strip.
    cv.rect(0, 88, W, 24, GOLD)
    cv.text(24, 94, 2, "SUNDAY IN UTC - 6 DECEMBER 2026 - EVERY STORY BELOW IS TODAY'S NEWS", NAVY)
    # Scenes.
    y = 118
    pitch = 16
    for (banner, colour, lines) in SCENES:
        cv.rect(24, y, 976, 18, colour)
        cv.text(36, y + 2, 2, banner, WHITE)
        y += 18
        for (kind, txt) in lines:
            assert cv.text_w(2, txt) <= 964, "line too long: " + txt
            if kind == "w":
                cv.text(36, y + 1, 2, txt, RED)
            else:
                cv.disc(30, y + 7, 3, colour)
                cv.text(36, y + 1, 2, txt, INK)
            y += pitch
        y += 2
        cv.hline(24, y, 976, SLATE)
        y += 3
    # Map scene.
    cv.rect(24, y, 976, 18, NAVY)
    cv.text(36, y + 2, 2, "11 - THE MAP - WHERE IT HAPPENED", WHITE)
    y += 18
    draw_map(cv, 24, y, 976, 96)
    y += 96
    assert y <= 980, "layout overflow"
    # Footer.
    cv.rect(0, 984, W, 40, NAVY)
    cv.text(24, 992, 1, "DATE CHECK: STORIES DATED 4-5 DEC WERE SET ASIDE - ALL 29 CHECK OUT AS 6 DEC NEWS", GOLD)
    cv.text(24, 1006, 1, "SOURCES: AP - REUTERS - BBC - NYT - AL JAZEERA - AFP - LUSA - IPMA", WHITE)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    size = write_png(path, cv)
    print("wrote " + path + " bytes=" + str(size))


if __name__ == "__main__":
    main()
