#!/usr/bin/env python3
"""HARBOR edition front page, Thursday 3 December 2026, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (10, 32, 54); TEAL = (14, 116, 128); SAND = (244, 236, 216)
PAPER = (228, 236, 240); INK = (24, 28, 34); MUT = (82, 92, 102)
RED = (190, 44, 38); AMBER = (232, 150, 32); SKY = (126, 190, 214)
WHITE = (255, 255, 255); LINE = (214, 208, 192)

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)
    except OSError:
        return ImageFont.load_default()

def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def block(d, x, y, text, f, fill, width, leading, max_lines=9):
    for line in wrap(d, text, f, width)[:max_lines]:
        d.text((x, y), line, font=f, fill=fill); y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead: dark harbor band, cranes, container ship, lighthouse
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 154], fill=AMBER)
d.text((22, 14), "THE HARBOR WIRE", font=font(15, True), fill=AMBER)
d.text((20, 34), "Thursday 3 December 2026", font=font(39, True), fill=WHITE)
d.text((22, 88), "44 STORIES - 6 CONTINENTS - ONE HARBOR, EVERY SHORE", font=font(15, True), fill=SKY)
d.text((22, 114), "Kyiv struck again / a mined tanker in Hormuz / Nepal names its dead: 5,366", font=font(14), fill=SAND)
d.rectangle([648, 104, W, 148], fill=(12, 70, 104))
for i in range(9):
    x = 656 + i * 42
    d.arc([x, 122, x + 34, 140], 180, 360, fill=SKY, width=2)
d.polygon([(700, 104), (958, 104), (930, 126), (724, 126)], fill=(28, 28, 34))
for i, c in enumerate([RED, TEAL, AMBER, (70, 110, 180), RED, TEAL]):
    d.rectangle([716 + i * 40, 82, 750 + i * 40, 104], fill=c)
    d.rectangle([716 + i * 40, 62, 750 + i * 40, 82], fill=(c[0] // 2 + 70, c[1] // 2 + 70, c[2] // 2 + 70))
for cx in (672, 982):
    s = 74 if cx < 800 else -74
    d.line([cx, 108, cx, 18], fill=AMBER, width=5)
    d.line([cx, 18, cx + s, 18], fill=AMBER, width=5)
    d.line([cx, 46, cx + s, 18], fill=AMBER, width=3)
    hx = cx + int(s * 0.78)
    d.line([hx, 18, hx, 48], fill=SAND, width=2)
    d.rectangle([hx - 13, 48, hx + 13, 62], fill=RED)
d.polygon([(990, 148), (1002, 84), (1014, 148)], fill=WHITE)
d.rectangle([996, 108, 1009, 122], fill=RED)
d.ellipse([996, 72, 1010, 86], fill=AMBER)
d.polygon([(996, 79), (944, 64), (944, 94)], fill=(255, 226, 140))

leads = [
    ("1 - EUROPE / KYIV", "Missile hits Kyiv mall; 4 dead",
     "Third straight day of daytime strikes; 12 wounded in Obolon, at least 33 civilians killed in three days. AP / BBC", RED),
    ("2 - GULF / HORMUZ", "Tanker mined and burning",
     "Iran's IRGC says a tanker leaving by the southern route hit a sea mine and caught fire under US air cover. CBS / CNBC", TEAL),
    ("3 - ASIA / NEPAL", "3,915 missing declared dead",
     "August glacial-flood toll rises to 5,366 - 3,292 Nepali, 623 foreign nationals - clearing death certificates. AP", (196, 116, 16)),
]
for i, (tag, head, deck, accent) in enumerate(leads):
    x = 16 + i * 336
    d.rectangle([x, 166, x + 320, 294], fill=WHITE, outline=LINE, width=2)
    d.rectangle([x, 166, x + 320, 176], fill=accent)
    d.rectangle([x + 10, 184, x + 310, 216], fill=(224, 236, 242))
    if i == 0:
        for bx, bh in [(30, 22), (70, 30), (115, 18), (160, 28), (210, 20), (255, 26)]:
            d.rectangle([x + bx, 216 - bh, x + bx + 34, 216], fill=(90, 104, 122))
        d.polygon([(x + 150, 184), (x + 196, 216), (x + 128, 216)], fill=(240, 160, 60))
        d.ellipse([x + 138, 188, x + 172, 214], fill=RED)
    elif i == 1:
        d.rectangle([x + 10, 206, x + 310, 216], fill=(12, 70, 104))
        d.polygon([(x + 60, 206), (x + 260, 206), (x + 238, 216), (x + 82, 216)], fill=(28, 28, 34))
        for j, c in enumerate([RED, AMBER, TEAL, RED]):
            d.rectangle([x + 86 + j * 42, 188, x + 122 + j * 42, 206], fill=c)
        d.ellipse([x + 196, 182, x + 226, 208], fill=(240, 120, 40))
    else:
        for mx, mh in [(20, 30), (90, 38), (170, 28), (240, 34)]:
            d.polygon([(x + mx, 216), (x + mx + 36, 216 - mh), (x + mx + 72, 216)], fill=(110, 140, 160))
            d.polygon([(x + mx + 26, 216 - mh + 9), (x + mx + 36, 216 - mh), (x + mx + 46, 216 - mh + 9)], fill=WHITE)
        d.rectangle([x + 10, 210, x + 310, 216], fill=(90, 150, 190))
    d.text((x + 12, 222), tag, font=font(11, True), fill=accent)
    y = block(d, x + 12, 237, head, font(18, True), INK, 296, 20, 2)
    block(d, x + 12, y + 1, deck, font(11), MUT, 296, 13, 3)

# Harbor chart strip: stylised world map with numbered pins + date check
d.rectangle([16, 306, 700, 386], fill=(196, 222, 234))
d.text((28, 312), "HARBOR CHART - WHERE TODAY HAPPENED", font=font(11, True), fill=NAVY)
blobs = [(44, 340, 170, 366), (140, 362, 200, 384), (286, 330, 430, 352),
         (316, 354, 396, 384), (430, 328, 580, 350), (548, 358, 640, 382)]
for b in blobs:
    d.rounded_rectangle(b, radius=12, fill=(30, 92, 80))
pins = [(96, 348, "30"), (366, 338, "1"), (330, 366, "13"), (462, 340, "2"),
        (438, 362, "14"), (486, 358, "17"), (528, 338, "3"), (600, 368, "24")]
for px, py, n in pins:
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=AMBER, outline=WHITE, width=2)
    tw = d.textlength(n, font=font(9, True))
    d.text((px - tw / 2, py - 6), n, font=font(9, True), fill=INK)
d.text((330, 312), "Kyiv 1 - Hormuz 2 - Nepal 3 - Mauritania 13 - Gaza 14 - Riyadh 17 - Papua 24 - Bad Bunny 30",
       font=font(9), fill=NAVY)
d.rectangle([712, 306, 1008, 386], fill=NAVY, outline=AMBER, width=2)
d.text((724, 312), "DATE CHECK - THU 3 DEC 2026", font=font(12, True), fill=AMBER)
block(d, 724, 330, "All 44 stories happened or were first reported today, 3 Dec. Wednesday's Kyiv toll (24 dead) is context only, not counted as today's news.",
      font(11), SAND, 272, 14, 4)

stories = [
    ("4 BLACK SEA", "Russia: 2 cargo ships hit", "Moscow says it struck two vessels carrying weapons for Ukraine southwest of Odesa overnight."),
    ("5 GERMANY", "Berlin summons Russian envoy", "German embassy front damaged in Kyiv strikes; Pistorius warns of escalation potential."),
    ("6 KHARKIV", "Strike injures nine", "Mayor Terehov confirms nine wounded as attacks spread beyond the capital."),
    ("7 NATO / BRUSSELS", "Rubio: war could spread", "Poland urges missile shootdowns over Ukraine; Kremlin threatens retaliation."),
    ("8 DENMARK-FRANCE", "Nuclear deterrence pact", "Frederiksen and Macron sign declaration; no nuclear weapons to be stationed in Denmark."),
    ("9 NORWAY / NOBEL", "Peace Prize chair ousted", "Labour drops Jorgen Watne Frydnes a week before the ceremony, no explanation given."),
    ("10 EU / VISAS", "Tougher checks on Russians", "EU ministers agree stronger restrictions and security screening for Schengen entry."),
    ("11 EU / CARS", "EVs pass petrol cars", "Electric cars outsell combustion models in the EU over a full year for the first time."),
    ("12 SPAIN / CANARY IS.", "15,754 arrivals in November", "Record migrant boat arrivals from West Africa, Interior Ministry figures show."),
    ("13 MAURITANIA", "Boat aground; 100+ feared dead", "Senegal boat: about 395 left, 171 survived off Mauritania on the Canary route."),
    ("14 GAZA", "Floods swamp 20,000 tents", "Heavy rain floods shelters; a five- and a six-year-old reportedly drowned."),
    ("15 GAZA FORCE", "500 troops within 60 days", "US general gives first timeline for the international stabilisation force."),
    ("16 ISRAEL", "Eisenkot back on track", "Bennett's six faction partners break with him to negotiate; 6 Dec deadline looms."),
    ("17 RIYADH", "Houthi debris injures four", "Intercepted missile debris hits an office tower; embassies urge vigilance."),
    ("18 YEMEN / SANAA", "Airstrikes kill two", "Strikes on the capital reported as the regional war widens. AP"),
    ("19 NVIDIA / HUANG", "Huang: chips smuggled to China", "CEO tells Senate Banking panel some Nvidia chips reached China unlawfully."),
    ("20 MARKETS", "Bitcoin falls 10% to $52,918", "Encryption warnings hit crypto; gold rises 2.1% as investors seek safety."),
    ("21 CYBERSECURITY", "NSA: go post-quantum now", "Eight tech giants back urgent migration after AI cryptography advances."),
    ("22 INDIA", "Parliament to grow 550 to 850", "Upper house passes expansion and redistricting bills; states decide next."),
    ("23 CHINA-N. KOREA", "Kim ends state visit", "Tianjin port tour caps trip; Xi and Kim pledge deeper cooperation."),
    ("24 PAPUA", "At least 17 killed in unrest", "Arson and clashes after independence protests; six children among the dead."),
    ("25 CLIMATE", "Strongest El Nino since 1950", "WMO: peak Dec-Jan; November first month 2.05C above pre-industrial."),
    ("26 DR CONGO", "Ebola vaccine trial begins", "First Bundibugyo-strain vaccine tested as outbreak deaths pass 6,000."),
    ("27 SUDAN / HORN", "UAE quits Sudan Quad", "Exit clouds peace talks; UN warns famine risk, $2.8bn funding gap."),
    ("28 KENYA", "Commercial oil production starts", "Turkana project launched, targeting 20,000 barrels a day initially."),
    ("29 GAMBIA", "Marble vote on Saturday", "Barrow seeks third term; six challengers, 1,773 polling stations."),
    ("30 MUSIC", "Bad Bunny tops Wrapped again", "Spotify's most-streamed artist for a record fifth time."),
    ("31 US CONGRESS", "Epstein Files Act II passes", "Senate unanimous after House 419-4; victims may sue for release."),
    ("32 US SUPREME COURT", "AR-15 bans argued", "Conservative majority appears inclined to strike state rifle bans."),
    ("33 SPACE / GAIA", "Billions of stars mapped", "New Gaia data reveal nearest dormant black hole, candidate planets."),
    ("34 FRANCE / ENERGY", "Eight new EPR reactors", "Macron to announce reactors, tying nuclear power to the AI race."),
    ("35 TESLA-SPACEX", "Merger talks reported", "CNBC: heated negotiations aim for agreement by Christmas."),
    ("36 SYRIA", "Trump clears US military aid", "Syria declared eligible for defence equipment and assistance."),
    ("37 LEBANON / UN", "Likely war crimes found", "UN report faults Israel and Hezbollah; Washington calls it biased."),
    ("38 WEST BANK", "Pope condemns church attacks", "Leo denounces racist settler attacks on Christian churches."),
    ("39 SPAIN", "PP and Vox open talks", "Feijoo and Abascal negotiate a right-wing government."),
    ("40 EL SALVADOR", "Mass trial of 500 suspects", "Barrio 18 defendants face nearly 15,000 alleged crimes."),
    ("41 HAITI", "Troops retake key facilities", "Haitian forces plus 2,500 Salvadorans regain power plant, Coast Guard HQ."),
    ("42 ARGENTINA", "Poverty rises to 43.4%", "Third-quarter rate climbs as peso slides for a month."),
    ("43 JAPAN / MARKETS", "Yen weak near 160.87", "US 10-year yield at 5.097%; Tokyo and Washington coordinate."),
    ("44 OIL / GAS", "Brent $91 despite Hormuz", "Crude eases 1.5%; European gas falls 4.5% as LNG flows rise."),
]
assert len(stories) == 41, len(stories)

cols = [stories[0:11], stories[11:22], stories[22:33], stories[33:41]]
accents = [RED, TEAL, (196, 116, 16), (70, 110, 180)]
for ci, col in enumerate(cols):
    x = 16 + ci * 252
    if ci % 2 == 1:
        d.rectangle([x - 8, 392, x + 244, 984], fill=(248, 244, 230))
    d.line([x - 6, 398, x - 6, 982], fill=LINE, width=1) if ci else None
    y = 396
    for tag, head, deck in col:
        d.text((x, y), tag, font=font(9, True), fill=accents[ci]); y += 11
        y = block(d, x, y, head, font(12, True), INK, 238, 13, 2)
        y = block(d, x, y, deck, font(10), MUT, 238, 12, 2)
        y += 5
        d.line([x, y - 3, x + 238, y - 3], fill=(232, 226, 210), width=1)
    print("col", ci + 1, "ends", y)
    if ci == 3:
        d.rectangle([x, y + 4, x + 238, 982], fill=NAVY)
        d.text((x + 10, y + 12), "HARBOR LOG", font=font(11, True), fill=AMBER)
        block(d, x + 10, y + 30, "Ships mined, boats lost, ports watched: 3 Dec was a day the sea routes carried the news - Hormuz, the Black Sea, Mauritania and the Canaries.",
              font(10), SAND, 218, 13, 6)

d.rectangle([0, 988, W, H], fill=NAVY)
d.text((16, 996), "Sources: AP - BBC - Reuters - Guardian - Al Jazeera - CNBC - CBS - WMO - Copernicus - UN - Daily Brief - One Turn",
       font=font(11), fill=SAND)
d.text((16, 1010), "Every story dated Thursday 3 December 2026. Claims attributed where unconfirmed (IRGC, Moscow).",
       font=font(10), fill=SKY)
img.save("entry.png", optimize=True)
print("saved entry.png")
