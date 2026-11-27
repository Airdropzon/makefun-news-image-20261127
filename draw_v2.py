# draw_v2.py — news-image-20261127 V2.1: Friday 27 November 2026 in one image.
# 1024x1024, 46 stories drawn (35 in main list + 11 from earlier in the week).
# V2.1 audit: Nvidia moved to Earlier Week (announced 23 Nov, SEC 8-K);
# aggregator-sourced rows re-confirmed vs Reuters/AP/BBC/CNN/Guardian;
# 5 rows moved to Earlier Week; header claim softened to a defensible one.
# Every story verified against >=2 sources (see SOURCES_V2.md).
# Layout: header / 3 leads / world map (continent silhouettes + leader-line
# labels) / 20-story grid / UTC timeline / 16 more stories / earlier-week strip.
# Deterministic: PIL fonts only, no network, no random, no timestamps.
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (15, 42, 68); RED = (192, 57, 43); INK = (31, 41, 55)
MUT = (91, 107, 123); LINE = (215, 222, 230); CARD = (242, 246, 250)
LAND = (46, 90, 136); SEA = (234, 241, 247); GOLD = (176, 141, 87)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def font(p, s): return ImageFont.truetype(p, s)

F_TITLE = font(SERIF, 34); F_KICK = font(BOLD, 15); F_SUB = font(BOLD, 12)
F_LEAD_H = font(BOLD, 15); F_LEAD_T = font(REG, 11)
F_GRID_H = font(BOLD, 11); F_GRID_T = font(REG, 10)
F_MORE = font(REG, 10); F_MORE_B = font(BOLD, 10)
F_MAP_LBL = font(BOLD, 9); F_MAP_SUB = font(REG, 8)
F_TL = font(BOLD, 9); F_TL_S = font(REG, 8); F_FOOT = font(REG, 9)
F_SEC = font(BOLD, 12)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(d, xy, s, f, fill=INK):
    d.text(xy, s, font=f, fill=fill)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

# ---------- header ----------
d.rectangle([0, 0, W, 72], fill=NAVY)
d.text((16, 10), "T H E   W O R L D   I N   O N E   D A Y", font=F_KICK, fill=(255, 255, 255))
d.text((16, 30), "FRIDAY 27 NOVEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
d.text((748, 14), "46 STORIES  ·  6 REGIONS", font=F_SUB, fill=(255, 255, 255))
d.text((748, 34), "CROSS-CHECKED ACROSS MAJOR OUTLETS", font=F_SUB, fill=(255, 255, 255))

# ---------- leads ----------
leads = [
    ("KUWAIT  ·  DRONE ATTACK", "Drone kills 2 Italian technicians",
     "Two Rheinmetall technicians killed, 2 hurt. Kuwait and Italy blame Iran; Tehran calls it a false flag."),
    ("UNITED STATES  ·  TARIFFS", "Trump tariffs hit 14 economies",
     "China faces 20%, possibly 40%. Partners reject the justification; US–China truce runs to 10 Jan 2027."),
    ("CONGO  ·  EBOLA", "Ebola passes 12,000 cases",
     "12,021 cases, 5,904 deaths — the fastest-growing Ebola outbreak on record. No approved vaccine."),
]
y0 = 80
for i, (kick, head, tail) in enumerate(leads):
    x = 16 + i * 330
    d.rounded_rectangle([x, y0, x + 322, y0 + 108], radius=8, fill=CARD, outline=LINE)
    d.text((x + 12, y0 + 8), kick, font=F_SUB, fill=RED)
    for j, ln in enumerate(wrap(d, head, F_LEAD_H, 298)):
        d.text((x + 12, y0 + 28 + j * 18), ln, font=F_LEAD_H, fill=INK)
    for j, ln in enumerate(wrap(d, tail, F_LEAD_T, 298)[:2]):
        d.text((x + 12, y0 + 66 + j * 14), ln, font=F_LEAD_T, fill=MUT)

# ---------- map: continent silhouettes ----------
MAP_T = 196
d.text((16, MAP_T), "WHERE IT HAPPENED", font=F_SEC, fill=NAVY)
d.text((700, MAP_T), "DOTS MARK THE STORY", font=F_SUB, fill=MUT)
MAP_X0, MAP_Y0 = 152, 218   # equirectangular: 2.0 px/deg lon, 1.5 px/deg lat
MAP_W, MAP_H = 720, 196
d.rounded_rectangle([16, 214, 1008, 414], radius=8, fill=SEA, outline=LINE)

def P(lon, lat):
    return (MAP_X0 + (lon + 180) * 2.0, MAP_Y0 + (75 - lat) * 1.5)

NA = [(-168,66),(-158,58),(-152,60),(-140,60),(-135,57),(-130,54),(-125,49),(-124,42),
      (-120,34),(-114,29),(-110,24),(-105,20),(-97,16),(-94,17),(-90,14),(-86,12),
      (-83,9),(-79,9),(-81,13),(-84,16),(-87,21),(-90,21),(-91,19),(-97,26),(-93,30),
      (-89,30),(-84,30),(-81,25),(-80,32),(-76,35),(-74,40),(-70,42),(-68,45),
      (-65,44),(-60,47),(-55,47),(-60,52),(-65,58),(-68,58),(-72,62),(-78,62),
      (-85,66),(-92,66),(-95,69),(-110,68),(-125,70),(-140,70),(-155,71),(-165,68)]
GL = [(-58,64),(-52,60),(-43,60),(-40,65),(-32,68),(-22,70),(-20,74),(-25,78),
      (-35,80),(-50,80),(-58,76),(-60,70)]
SA = [(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),
      (-72,-37),(-73,-44),(-74,-50),(-70,-54),(-66,-55),(-65,-45),(-62,-41),
      (-58,-35),(-52,-32),(-48,-28),(-41,-23),(-39,-17),(-35,-9),(-35,-6),
      (-40,-3),(-44,-2),(-50,0),(-53,4),(-58,6),(-62,9),(-68,11),(-72,12),(-77,8)]
AF = [(-17,15),(-17,21),(-15,27),(-10,31),(-5,35),(0,36),(10,37),(11,34),(20,32),
      (30,31),(32,31),(34,28),(37,22),(39,18),(43,12),(48,11),(51,10),(46,5),
      (42,0),(40,-5),(40,-10),(36,-18),(33,-26),(28,-33),(20,-35),(17,-32),
      (15,-27),(13,-18),(12,-10),(9,-1),(9,4),(-8,5),(-13,8),(-17,12)]
EU = [(-10,36),(-9,43),(-2,44),(-1,46),(-4,48),(-1,49),(2,51),(5,53),(8,57),
      (10,59),(5,60),(5,62),(10,64),(12,66),(18,69),(25,71),(32,70),(40,68),
      (50,69),(60,69),(70,72),(80,73),(90,75),(100,77),(110,74),(120,73),(130,72),
      (140,72),(150,70),(160,70),(170,67),(178,65),(170,60),(162,56),(158,52),
      (150,59),(142,55),(140,50),(135,43),(130,42),(127,40),(122,38),(120,32),
      (122,28),(118,25),(110,20),(108,18),(105,10),(103,8),(100,7),(98,10),
      (94,16),(92,21),(88,22),(80,15),(77,8),(75,12),(72,20),(66,25),(61,25),
      (57,26),(52,26),(50,29),(48,30),(44,29),(40,31),(36,36),(33,36),(30,36),
      (27,37),(23,36),(22,37),(19,40),(16,38),(12,44),(8,44),(3,43),(0,40),
      (-2,37),(-6,36),(-9,37)]
AU = [(114,-22),(113,-26),(115,-32),(118,-35),(124,-33),(129,-32),(132,-32),(136,-35),
      (140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),(146,-19),
      (142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),
      (122,-17),(118,-20)]
UK = [(-5,50),(-3,53),(-5,56),(-2,58),(0,53),(1,51)]
JP = [(130,31),(133,34),(137,35),(140,36),(141,39),(141,42),(143,44),(145,44)]
# Arabian peninsula + Levant (fills the gap between the Africa and Eurasia
# polygons so Kuwait, Gaza and Jazan sit on land, not in the sea).
AR = [(32,31),(34,32),(36,33),(39,32),(42,30),(45,29),(48,30),(51,29),(54,26),
      (57,25),(59,22),(57,18),(54,15),(50,14),(45,12.5),(42,15),(40,19),(38,23),
      (36,27),(34,29),(32,31)]
# Indonesia: Sumatra, Java, Borneo, New Guinea (Jakarta/Bogor sits on Java).
SU = [(95,5.5),(97,4),(99,1),(101,-1),(103,-3),(105,-5),(106,-5.5),(104,-3),
      (102,-1),(100,2),(97,5),(95,5.5)]
JV = [(105,-6),(108,-6.5),(111,-7),(114,-7.5),(114,-8.5),(110,-8),(107,-7.5),(105,-7)]
BO = [(109,1),(111,2.5),(114,4),(117,6),(118,3),(117,0),(116,-3),(113,-4),
      (110,-2.5),(109,0)]
NG = [(131,-1),(134,-2),(137,-3),(140,-4),(141,-6),(140,-8),(136,-8),(133,-5),(131,-2)]
for poly in (NA, GL, SA, AF, EU, AU, UK, JP, AR, SU, JV, BO, NG):
    d.polygon([P(lo, la) for lo, la in poly], fill=LAND, outline=(255, 255, 255))

def dot(lon, lat, r=4):
    x, y = P(lon, lat)
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline="white", width=1)

def leader(lbl_xy, dot_xy, label, sub):
    d.line([lbl_xy, dot_xy], fill=MUT, width=1)
    d.ellipse([dot_xy[0]-2, dot_xy[1]-2, dot_xy[0]+2, dot_xy[1]+2], fill=RED)
    lw = max(d.textlength(label, font=F_MAP_LBL), d.textlength(sub, font=F_MAP_SUB))
    d.rounded_rectangle([lbl_xy[0]-3, lbl_xy[1]-20, lbl_xy[0]+lw+3, lbl_xy[1]+4],
                        radius=3, fill="white")
    d.text((lbl_xy[0], lbl_xy[1] - 18), label, font=F_MAP_LBL, fill=INK)
    d.text((lbl_xy[0], lbl_xy[1] - 7), sub, font=F_MAP_SUB, fill=MUT)

# dots
for lo, la in [(-77,39),(-74,40),(-0.1,51.5),(4.4,50.8),(30.5,50.4),(47.5,29.4),
               (34.5,31.5),(42.5,16.9),(29.5,1.5),(100.5,13.7),(106.8,-6.6),(116.4,39.9)]:
    dot(lo, la)
# labels with leader lines (staggered, no overlaps)
leader((24, 252), P(-77, 39), "WASHINGTON", "US tariffs")
leader((24, 300), P(-0.1, 51.5), "LONDON", "migration 77,000")
leader((24, 348), P(30.5, 50.4), "KYIV", "mass strike feared")
leader((880, 252), P(116.4, 39.9), "BEIJING", "China 20% tariff")
leader((470, 232), P(34.5, 31.5), "GAZA", "Hamas weighs reply")
leader((648, 262), P(47.5, 29.4), "KUWAIT", "2 Italians killed")
leader((560, 348), P(42.5, 16.9), "JAZAN", "refinery hit")
leader((452, 372), P(29.5, 1.5), "CONGO", "Ebola 12,021 cases")
d.text((880, 300), "BANGKOK · refinery blast", font=F_MAP_SUB, fill=MUT)
d.text((880, 312), "JAKARTA · mine flood", font=F_MAP_SUB, fill=MUT)
d.text((880, 324), "NEW YORK · storm blackout", font=F_MAP_SUB, fill=MUT)

# ---------- 20-story grid ----------
d.text((16, 422), "THE DAY'S NEWS", font=F_SEC, fill=NAVY)
grid = [
    ("Gaza — Hamas weighs its reply", "10 killed in strikes; Israel says ~80 militants killed in a month."),
    ("Jazan refinery hit", "1 Nepali worker killed; Saudi coalition blames the Houthis."),
    ("Kyiv — mass strike feared", "Zelensky warns of a new Russian strike on the power grid."),
    ("Trump urges Putin: end it", "Joint call with NATO's Rutte after Russian airspace incursions."),
    ("EU — €45bn loan delayed", "Ukraine loan pushed to December; de Cos picked as next ECB chief."),
    ("UK calls up ~100,000 reservists", "First readiness check since the Cold War; voluntary, no mobilisation."),
    ("Black Friday — $12.9bn online", "Adobe forecast for US online sales today, up 9.2% on 2025."),
    ("Sea trade stalls", "UNCTAD: world maritime trade grows 0% in 2026; recovery in 2027."),
    ("Thanksgiving storm", "~900,000 without power; Macy's parade postponed — a first ever."),
    ("FCC clears 1m SpaceX satellites", "Orbital AI data centres approved; Amazon and astronomers object."),
    ("Depardieu to stand trial", "Paris court orders trial over alleged rape in 2018; he denies it."),
    ("UK migration: 77,000", "Lowest since 1997; down from ~1m peak in 2023."),
    ("FIFA cyberattack", "Personal and business data stolen; hackers claim more than 12 GB."),
    ("Bangladesh — wage revolt", "Workers reject a 36% rise; 100+ garment factories shut."),
    ("Egypt tanker fire", "31 killed, 21 hurt on Cairo's Ring Road; driver held."),
    ("Indonesia mine flood", "13 dead, 13 missing in an illegal gold mine in Bogor."),
    ("Bangkok refinery blast", "9 hurt, 3 critically, at a Bangchak oil facility."),
    ("Trump: GDP figures 'fake'", "Demands a Commerce Dept probe; no evidence offered."),
    ("Steelers cut Rodgers", "Released after an on-air attack on coach McCarthy."),
    ("Saudi coalition hits Yemen", "50 Houthi military targets destroyed, coalition says."),
]
for i, (h, t) in enumerate(grid):
    col, row = i % 2, i // 2
    x = 16 + col * 504
    y = 442 + row * 29
    d.ellipse([x, y + 5, x + 5, y + 10], fill=RED)
    d.text((x + 10, y), h, font=F_GRID_H, fill=INK)
    for j, ln in enumerate(wrap(d, t, F_GRID_T, 478)[:1]):
        d.text((x + 10, y + 14), ln, font=F_GRID_T, fill=MUT)

# ---------- UTC timeline ----------
d.text((16, 738), "WHEN IT HAPPENED — UTC, 24–27 NOVEMBER", font=F_SEC, fill=NAVY)
AX0, AX1, AXY = 60, 964, 776
d.line([AX0, AXY, AX1, AXY], fill=INK, width=2)
for day, h in [("24 NOV", 0), ("25 NOV", 24), ("26 NOV", 48), ("27 NOV", 72), ("28 NOV", 96)]:
    x = AX0 + h / 96 * (AX1 - AX0)
    d.line([x, AXY - 4, x, AXY + 4], fill=INK, width=2)
    d.text((x - 18, AXY + 8), day, font=F_TL_S, fill=MUT)
marks = [
    (40.0, "EGYPT CRASH: 31 KILLED", "25 Nov ~16:00", False),
    (57.6, "UK MIGRATION 77,000", "26 Nov 09:35", True),
    (60.0, "LONDON TUBE STRIKE", "26 Nov 12:00", False),
    (72.0, "BLACK FRIDAY $12.9BN", "27 Nov forecast", True),
]
for h, lbl, sub, above in marks:
    x = AX0 + h / 96 * (AX1 - AX0)
    d.ellipse([x - 3, AXY - 3, x + 3, AXY + 3], fill=RED)
    if above:
        d.text((x - 52, AXY - 26), lbl, font=F_TL, fill=INK)
        d.text((x - 52, AXY - 15), sub, font=F_TL_S, fill=MUT)
    else:
        d.text((x - 52, AXY + 22), lbl, font=F_TL, fill=INK)
        d.text((x - 52, AXY + 33), sub, font=F_TL_S, fill=MUT)

# ---------- more stories ----------
d.text((16, 816), "MORE STORIES", font=F_SEC, fill=NAVY)
more = [
    "Greece: 24-hour general strike over living costs",
    "London Tube: first of 8 days of 24-hour strikes",
    "Serbia sets a snap presidential vote for 27 Dec",
    "China launches Shenzhou 24 — incl. Pakistan's first astronaut",
    "Kim Jong Un vows to build more nuclear weapons",
    "Eldridge-led group signs Lukoil deal, pending OFAC",
    "Myanmar rejects parts of the ICJ Rohingya ruling",
    "Iraq closes 2 Kurdistan crossings with Syria + Iran",
    "India pitches Ahmedabad for the 2036 Olympics",
    "Poland takes 2 more F-35s; fleet now 12",
    "Malta tanker capsizes off Ibiza; 1 crew dead",
    "Iowa: Army blew up ~5 tonnes of lead azide; EPA: zero airborne lead",
]
for i, s in enumerate(more):
    col, row = i % 2, i // 2
    x = 16 + col * 504
    y = 836 + row * 20
    d.text((x, y), "·  " + s, font=F_MORE, fill=INK)

# ---------- earlier this week ----------
d.text((16, 974), "EARLIER THIS WEEK — 22–25 NOV  ·  FULL SOURCES IN SOURCES_V2.MD", font=F_SEC, fill=NAVY)
F_WEEK = font(REG, 9)
week = [
    "Márquez: 8th MotoGP title",
    "Alcaraz: first ATP Finals title",
    "CAS: Senegal AFCON champs",
    "FIFA: 2031 + 2035 Women's WC",
    "Nvidia: Huang back (23 Nov)",
    "Andy Taylor dies at 65 (23 Nov)",
    "Niger: 30+ killed (24 Nov)",
    "Hera: Dimorphos crater (25 Nov)",
    "Colombia drops BRICS bid (25 Nov)",
    "N. Korea 'reportedly' halts aid",
    "Bangladesh factory count: 100+",
]
for i, s in enumerate(week):
    col, row = i % 6, i // 6
    x = 16 + col * 168
    y = 992 + row * 13
    d.text((x, y), "·  " + s, font=F_WEEK, fill=MUT)

img.save("/home/hatch/workspace/airdrop-agent/makefun/entries/news-image-20261127/entry_v2.png")
print("saved entry_v2.png")
