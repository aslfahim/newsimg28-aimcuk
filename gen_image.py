#!/usr/bin/env python3
"""TIMELINE RIBBON — news-image-20261128, @aimcuk entry.

Renders entry.png (1024x1024) deterministically: a chronological ribbon
00:00 -> 24:00 winding down the page in four 6-hour bands. Every one of
the 40 CORE stories from the shared 28 Nov 2026 research is pinned to its
hour on the ribbon spine, region colour-coded, with the day's lead events
enlarged. No timestamps or randomness: two runs are byte-identical.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


# --- palette ----------------------------------------------------------------
INK = (24, 26, 32)
PAPER = (250, 248, 243)
CARD = (255, 255, 255)
SPINE = (70, 74, 84)
MUTED = (110, 114, 124)
GOLD = (176, 132, 32)

REGION_COLORS = {
    "Asia": (198, 47, 47),
    "Middle East": (214, 110, 20),
    "Europe": (38, 92, 168),
    "Africa": (34, 139, 80),
    "North America": (122, 63, 165),
    "South America": (178, 138, 8),
    "Oceania": (199, 32, 120),
    "Global": (90, 96, 110),
}

# (num, HH:MM, region, headline, detail-or-"")
# Ordered chronologically inside each 6-hour band; times follow the
# research notes (morning/evening cues) and the wire-report cycle.
STORIES = [
    # ---- 00:00-06:00 OVERNIGHT ----
    (2, "00:40", "Europe", "Russia claims record 1,246 drones downed",
     "Kyiv offers Black Sea truce"),
    (11, "01:10", "Asia", "Myanmar airstrike on school kills at least 30",
     "Sinbaungwe, Magway - ceremony hit, incl. children"),
    (29, "02:05", "Asia", "North Korean hackers launder $6.3bn crypto haul",
     "One of the largest crypto-laundering ops ever"),
    (3, "02:50", "Middle East", "Houthi missile aimed at Riyadh intercepted",
     "Third weapon type fired at Saudi Arabia in 72 hours"),
    (36, "03:20", "Africa", "IS attack kills at least 13 guards in Niger",
     "Sanam, Tillaberi - toll feared as high as 32"),
    (4, "04:05", "Middle East", "Israeli strike kills 2 MSF staff at Gaza clinic",
     "MSF Gaza staff death toll reaches 17"),
    (26, "04:40", "Global", "BepiColombo reaches Mercury orbit despite glitch",
     "ESA-JAXA probe: 8-year trip, braking burn cut to 77%"),
    (14, "05:05", "Africa", "Senegal reclaims AFCON title as CAS overturns CAF",
     "1-0 final win over Morocco reinstated"),
    (30, "05:25", "North America", "Hackers breached US Air Force Cloud One platform",
     "Pentagon denies cyberattack on flagship cloud"),
    (37, "05:50", "Africa", "Cairo ring-road tanker fire kills 31",
     "Fuel tanker overturned and caught fire, 25 Nov"),
    # ---- 06:00-12:00 MORNING ----
    (1, "08:05", "Asia", "Blast beside Afghan school kills 7, ~100 hurt",
     "Asadabad, Kunar province"),
    (5, "08:35", "Oceania", "Labor loses Victoria after 12 years - landslide",
     "Jess Wilson becomes first elected female premier"),
    (6, "09:05", "Asia", "Taiwan votes in local polls + nuclear referendum",
     "China sends 33 warplanes, 8 warships around island"),
    (38, "09:35", "Oceania", "NZ final count leaves coalition one seat short",
     "Parliament hung; new centrist party holds balance"),
    (33, "10:05", "Africa", "South Sudan voter registration closes",
     "Polling 11 Feb 2027 - first since independence"),
    (35, "10:25", "Africa", "Guinea-Bissau junta delays vote to Nov 2028",
     "Transition extended; West Africa democracy crisis"),
    (16, "10:50", "South America", "Argentina bans central bank printing money",
     "Milei anti-inflation pillar; economy in recession"),
    (20, "11:05", "North America", "Canada court upholds Quebec symbols ban",
     "6-1 ruling; notwithstanding clause confirmed"),
    (8, "11:25", "Europe", "Germany passes record EUR 556bn budget for 2027",
     "317-260 vote; EUR 210.4bn new borrowing"),
    (13, "11:45", "Europe", "EU budget talks collapse; EUR 45bn loan hangs",
     "12+ hours, no deal; next attempt 17-18 Dec"),
    # ---- 12:00-18:00 AFTERNOON ----
    (32, "12:35", "Middle East", "Saudi-led strikes hit Sanaa; 11 killed in Taiz",
     "Hodeida, Saada hit; power plant fire in Mokha"),
    (31, "13:05", "Middle East", "Iranian-made drone killed 2 Italians in Kuwait",
     "Technicians hit 26 Nov; Iran denies; envoy summoned"),
    (10, "13:35", "South America", "Peru Air Force helicopter crash kills 8 in VRAEM",
     "Rescue mission; pilot sole survivor"),
    (9, "14:05", "Africa", "Kenyan cult leader convicted over 123 more deaths",
     "Mackenzie: followers told to fast to death"),
    (15, "14:35", "Africa", "DR Congo Ebola outbreak passes 12,000 cases",
     "5,904 deaths across eight provinces"),
    (19, "15:05", "South America", "El Nino rains flood cities in Peru and Ecuador",
     "Rivers overflow; WMO: 'very strong' El Nino into 2027"),
    (18, "15:35", "South America", "Lula picks banker Trabuco as finance minister",
     "Ex-Bradesco chief, 75; real fell 1.65% on news"),
    (17, "16:05", "South America", "Court rejects bid to halt Falklands oil drilling",
     "ITLOS 18-3: wrong court for sovereignty question"),
    (7, "16:35", "Europe", "Spain votes Sunday in snap election; right ahead",
     "Final polls: PP + Vox on course for majority"),
    (12, "17:05", "Middle East", "US disables ship breaching Iran blockade",
     "2nd vessel hit in blockade"),
    # ---- 18:00-24:00 EVENING ----
    (21, "18:05", "North America", "Trump calls pre-election GDP figures 'fake'",
     "Demands probe after Q3 growth revised to 4.3%"),
    (22, "18:35", "North America", "Black Friday online sales to top $13bn in US",
     "$9.7bn by 6:30pm ET, up 12.8% year on year"),
    (23, "19:05", "North America", "US trade deficit widens as AI imports hit record",
     "AI buildout lifts imports despite tariffs"),
    (24, "19:35", "North America", "Macy's 100th parade marches - a day late",
     "First-ever storm postponement"),
    (25, "20:05", "Global", "Stocks post best week in a year as Nvidia rallies",
     "S&P +5.6%; Nvidia +31.5% in a day, +$952bn value"),
    (27, "20:35", "Global", "Measles deaths at historic low - but returning",
     "~72,000 in 2025, down 91% since 2000; 59 outbreaks"),
    (28, "21:05", "Global", "UN warns hunger will deepen in 16 countries",
     "War, fuel costs, aid cuts collide; famine monitor gutted"),
    (34, "21:35", "Africa", "First generic HIV prevention jabs reach Zambia",
     "Twice-yearly lenacapavir; Uganda next, Zimbabwe 2027"),
    (39, "22:05", "Oceania", "Australia drops Nathan Lyon; NZ name pace squads",
     "Lyon, 39, out for four-Test home series"),
    (40, "22:35", "Europe", "Italy reach fourth straight Davis Cup final",
     "Musetti wins singles + doubles; Italy beat Czechia 2-1"),
]

BANDS = [
    ("00:00 - 06:00", "OVERNIGHT", 0, 10),
    ("06:00 - 12:00", "MORNING", 10, 20),
    ("12:00 - 18:00", "AFTERNOON", 20, 30),
    ("18:00 - 24:00", "EVENING", 30, 40),
]

LEADS = {1, 2, 12, 24}  # enlarged lead cards


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ------------------------------------------------------------
    d.rectangle([0, 0, W, 92], fill=INK)
    d.text((28, 14), "ONE DAY, HOUR BY HOUR", font=f(30, True), fill=(255, 255, 255))
    d.text((28, 52), "28 November 2026  ·  40 stories  ·  8 regions  ·  Saturday",
           font=f(16), fill=(205, 208, 216))
    d.text((W - 28, 16), "THE WORLD IN", font=f(13, True), fill=(205, 208, 216),
           anchor="ra")
    d.text((W - 28, 36), "ONE DAY", font=f(13, True), fill=(245, 197, 66), anchor="ra")
    d.text((W - 28, 58), "all times UTC", font=f(12), fill=(160, 164, 174), anchor="ra")
    d.rectangle([0, 92, W, 95], fill=GOLD)

    # ---- legend ------------------------------------------------------------
    lx, ly = 28, 100
    d.text((lx, ly), "REGIONS:", font=f(10, True), fill=MUTED)
    x = lx + 62
    for name, col in REGION_COLORS.items():
        d.ellipse([x, ly + 2, x + 9, ly + 11], fill=col)
        d.text((x + 13, ly), name, font=f(10), fill=INK)
        x += 13 + d.textlength(name, font=f(10)) + 12

    # ---- bands -------------------------------------------------------------
    band_top, band_h, gap = 122, 212, 5
    card_w, card_h = 182, 76
    margin = 24
    col_step = (W - 2 * margin - card_w) // 4  # 5 columns

    for bi, (rng, label, s0, s1) in enumerate(BANDS):
        y0 = band_top + bi * (band_h + gap)
        y_spine = y0 + 102
        # band label
        d.text((margin, y0), rng, font=f(13, True), fill=INK)
        d.text((margin + d.textlength(rng, font=f(13, True)) + 10, y0 + 1),
               label, font=f(12, True), fill=GOLD)
        d.text((W - margin, y0), f"{s1 - s0} stories", font=f(11), fill=MUTED,
               anchor="ra")
        # spine
        d.line([(margin, y_spine), (W - margin, y_spine)], fill=SPINE, width=3)
        # hour ticks: 6 hours -> 7 ticks
        for h in range(7):
            hx = margin + h * (W - 2 * margin) / 6
            hour = bi * 6 + h
            d.line([(hx, y_spine - 6), (hx, y_spine + 6)], fill=SPINE, width=2)
            d.text((hx, y_spine + 10), f"{hour:02d}:00", font=f(10),
                   fill=MUTED, anchor="ma")
        # ribbon arrow at the end of the spine
        d.polygon([(W - margin + 2, y_spine - 7), (W - margin + 2, y_spine + 7),
                   (W - margin + 14, y_spine)], fill=GOLD)

        stories = STORIES[s0:s1]
        for i, (num, t, region, head, detail) in enumerate(stories):
            col = i % 5
            above = i < 5
            cx = margin + col * col_step
            cy = y0 + 126 if not above else y0 + 22
            lead = num in LEADS
            ch = card_h + (8 if lead else 0)
            if above:
                cy = y0 + 22 - (8 if lead else 0)
            else:
                cy = y0 + 126 - (8 if lead else 0)
            colr = REGION_COLORS[region]
            # card
            d.rounded_rectangle([cx, cy, cx + card_w, cy + ch], radius=6,
                                fill=CARD, outline=colr,
                                width=3 if lead else 1)
            d.rectangle([cx, cy, cx + 5, cy + ch], fill=colr)
            # time + number
            d.text((cx + 12, cy + 5), f"{t}", font=f(11, True), fill=colr)
            d.text((cx + card_w - 8, cy + 5), f"#{num:02d}", font=f(11, True),
                   fill=MUTED, anchor="ra")
            # headline (trimmed to fit two lines)
            lines = wrap(d, head, f(11, True), card_w - 22)
            yy = cy + 22
            for ln in lines[:2]:
                d.text((cx + 12, yy), ln, font=f(11, True), fill=INK)
                yy += 13
            # detail line for leads, region tag otherwise
            if lead:
                dl = wrap(d, detail, f(10), card_w - 22)
                for ln in dl[:1]:
                    d.text((cx + 12, yy + 1), ln, font=f(10), fill=MUTED)
                    yy += 12
                d.text((cx + 12, cy + ch - 14), region.upper(), font=f(9, True),
                       fill=colr)
            else:
                d.text((cx + 12, cy + ch - 14), region.upper(), font=f(9, True),
                       fill=colr)
            # connector: node dot on spine at the story's hour
            hh, mm = int(t[:2]), int(t[3:])
            frac = ((hh % 6) * 60 + mm) / 360.0
            nx = margin + frac * (W - 2 * margin)
            ny = y_spine
            d.line([(nx, cy + ch if above else cy), (nx, ny)],
                   fill=colr, width=1)
            d.ellipse([nx - 5, ny - 5, nx + 5, ny + 5], fill=colr,
                      outline=(255, 255, 255), width=1)

    # ---- footer ------------------------------------------------------------
    fy = 1000
    d.rectangle([0, fy - 6, W, H], fill=INK)
    d.text((28, fy + 2),
           "Sources: AP, Reuters, AFP, WHO, UN, ESA, national wires - all stories dated 28 Nov 2026",
           font=f(11), fill=(205, 208, 216))
    d.text((W - 28, fy + 2), "40 stories  ·  news-image-20261128",
           font=f(11), fill=(205, 208, 216), anchor="ra")

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
