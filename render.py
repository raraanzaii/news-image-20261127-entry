#!/usr/bin/env python3
"""Render entry.png for news-image-20261127.

Build-time only: draws a one-page newspaper front page summarising the
world news of Friday 27 November 2026, from the researched stories below.
Every story was first reported on 27 November 2026 (any time zone);
stories first reported earlier are listed in the DATE CHECK box instead.
Run: python3 render.py  ->  writes entry.png (1024x1024, <= 1 MiB).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (20, 60, 110)
GREY = (90, 90, 90)
RULE = (180, 180, 170)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LEAD = [
    ("NEW ZEALAND HUNG PARLIAMENT",
     "Final count: Luxon's coalition wins 65 of 130 seats, one short of a "
     "majority. Centrist Opportunity Party, with 7 seats, becomes kingmaker.",
     "Guardian / RNZ"),
    ("EU BUDGET TALKS STALL",
     "Leaders fail to agree the 2028-34 budget; 24 states back a new "
     "EUR 45bn loan for Ukraine. Talks resume in December.",
     "European Council"),
]

# (section, headline, source) -- every story first reported 27 Nov 2026.
ITEMS = [
    ("WORLD", "Russian drones kill 3, wound 10+ in Ukraine", "wires"),
    ("WORLD", "Zelensky: Russia readying mass attack on energy grid", "Kyiv"),
    ("WORLD", "Ukraine Neptune missiles hit Su-34 base in Russia", "Kyiv"),
    ("WORLD", "Ukrainian drones hit Nevinnomyssk power plant", "wires"),
    ("WORLD", "Russian strike on Kharkiv university kills a woman", "wires"),
    ("WORLD", "Russian drones hit a mall in Kryvyi Rih", "wires"),
    ("WORLD", "Israeli strikes kill 10 in Gaza; Hamas official dead", "wires"),
    ("WORLD", "Israel strikes south Lebanon; drones over Beirut", "wires"),
    ("WORLD", "Israel starts settlement road south-east of Bethlehem", "rights group"),
    ("WORLD", "Iran denies role in Kuwait drone attack on Italians", "Tehran"),
    ("WORLD", "Kim Jong Un inspects nuclear sites, orders more nukes", "KCNA"),
    ("WORLD", "Sweden summons Russian envoy over airspace violation", "Stockholm"),
    ("WORLD", "Iraq seals Pashta crossing with Iran", "Baghdad"),
    ("WORLD", "Trump: Putin can come to G20 in Florida if he wants", "Reuters"),
    ("WORLD", "Trump weighs nuclear arms talks with Putin and Xi", "Munich Eye"),
    ("WORLD", "Kushner calls Ukraine war a proxy war, warns of escalation", "wires"),
    ("WORLD", "Italy summons Ukraine envoy over Libya strikes", "Rome"),
    ("WORLD", "Turkey: Israel worsening Gaza crisis, breaking law", "Ankara"),
    ("WORLD", "Iraq, Turkey target 2027 start for Development Road", "Baghdad"),
    ("WORLD", "UN trade agency backs Palestinian economic recovery", "UNCTAD"),
    ("POLITICS", "RNC members urge delay in GOP leadership votes", "Fox News"),
    ("POLITICS", "Judges refuse long-term bans on Trump-funded ads", "NBC / Independent"),
    ("POLITICS", "Depardieu to face trial on sexual assault charge", "lawyer"),
    ("POLITICS", "UK train blade-attacker sentenced; man guilty of trying to murder 14", "courts"),
    ("POLITICS", "UK police answer bomb threat at Portsmouth naval base", "police"),
    ("POLITICS", "FAA halts Miami flights after FedEx jet leaves runway", "FAA"),
    ("POLITICS", "Mexico protests as US refuses extradition of ex-TV host", "Mexico City"),
    ("POLITICS", "El Salvador mega-prison nets Latin American gang leaders", "San Salvador"),
    ("POLITICS", "Kenya court halts US-funded Ebola quarantine centre", "Nairobi"),
    ("POLITICS", "Guinea orders Conakry clean-up after dump collapse", "Conakry"),
    ("POLITICS", "DR Congo seeks clarification on Ugandan general", "Kinshasa"),
    ("POLITICS", "Nigeria opposition sets Monday summit in Abuja", "Vanguard"),
    ("MARKETS", "Asian shares steady after bruising month; dollar up", "Reuters"),
    ("MARKETS", "Tokyo core inflation hits 16-month high; BOJ hike eyed", "Reuters"),
    ("MARKETS", "Brent $96.14, up 3.9% for the week", "Reuters"),
    ("MARKETS", "Wall St futures rise as trading reopens after Thanksgiving", "Reuters"),
    ("MARKETS", "Seoul weighs expanding 10.76tn-won stabilisation fund", "Bloomberg"),
    ("MARKETS", "IMF: Australia's RBA must be ready to tighten further", "IMF"),
    ("MARKETS", "Brazil assets rally as Lula names Trabuco finance chief", "Bloomberg"),
    ("MARKETS", "French producer prices up 9.6% in October", "INSEE"),
    ("MARKETS", "ECB holds rates; euro-area inflation 3.8% in Sept", "EventGraph"),
    ("MARKETS", "South Korea central bank raises rates to 3.25%", "BOK"),
    ("MARKETS", "US proposes new tariffs on Brazil imports, 10% on aircraft", "wires"),
    ("MARKETS", "Dell reports record $132bn AI server backlog", "Dell"),
    ("TECH", "Nvidia halts AI server shipments to South-East Asia", "TechCrunch"),
    ("TECH", "OpenAI claims matrix-multiplication exponent is 9/4", "MantaWork"),
    ("TECH", "FCC approves SpaceX plan for up to 1m satellites", "FCC"),
    ("TECH", "Perplexity adopts Nvidia's new Vera CPU", "TechShots"),
    ("TECH", "Nvidia advances Nemotron 3.5 Parse, new datasets", "Hugging Face"),
    ("TECH", "Apple removes MiniMax Talkie chatbot worldwide", "MantaWork"),
    ("TECH", "ChatGPT ads reach 100,000 advertisers", "Answer Engine"),
    ("TECH", "FDA approves Neuralink's first pivotal brain trial", "Singularity Daily"),
    ("TECH", "Mars moon mission begins as Rover Idefix launches", "Munich Eye"),
    ("TECH", "Bosch partners with Microsoft on AI integration", "Munich Eye"),
    ("SPORT", "NZ 131-4 at tea, day 1 of 2nd Test v India", "Reuters"),
    ("SPORT", "Rising Stars semi-final 2 today: Pakistan v Bangladesh A", "ACC"),
    ("SPORT", "Penang FC edge KL City 1-0 in Malaysia Super League", "Bernama"),
    ("SPORT", "Thanksgiving storm leaves ~1m without power", "Fox Weather"),
    ("SPORT", "Indonesia resumes search at deadly illegal gold mine", "Jakarta"),
    ("SPORT", "Houthis claim attacks on Saudi oil facilities", "wires"),
]

# Big stories deliberately NOT counted as 27 Nov news (first reported earlier).
DATE_CHECK = [
    ("Pakistan's first astronaut reaches Tiangong", "launched 25 Nov"),
    ("Macy's Thanksgiving Day Parade postponed", "announced 25 Nov"),
    ("Trump demands probe into GDP revision", "posted 26 Nov"),
    ("Kuwait drone attack kills 2 Italians", "first reported 26 Nov"),
    ("Attack on Saudi Jazan refinery kills 1", "reported 26 Nov"),
    ("Cairo fuel-tanker crash kills 31", "reported 26 Nov"),
    ("Hong Kong Tai Po tower fire", "one year ago, 26 Nov 2025"),
    ("Serbia calls presidential election for 27 Dec", "announced 26 Nov"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting width."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def render(item_size):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # margin
    cw = W - 2 * mx  # content width
    y = 22

    # Kicker
    fk = font(SANS_B, 13)
    draw_center(d, y, "THE WORLD IN ONE PAGE  |  ALL STORIES FIRST REPORTED TODAY", fk, RED)
    y += 22
    d.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    y += 8

    # Masthead
    fm = font(SERIF, 46)
    draw_center(d, y, "FRIDAY 27 NOVEMBER 2026", fm)
    y += 58
    fs = font(SERIF_R, 15)
    draw_center(d, y, "Sixty-two stories from one day: war, politics, markets, tech and sport.",
                fs, GREY)
    y += 24
    d.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    d.line([(mx, y + 4), (W - mx, y + 4)], fill=INK, width=1)
    y += 12

    # Lead stories
    fh = font(SERIF, 19)
    fb = font(SANS, 13)
    fsrc = font(SANS_B, 10)
    lead_h = 0
    for head, body, src in LEAD:
        lines = wrap(d, body, fb, cw)
        lead_h += 26 + len(lines) * 17 + 6
    lead_top = y
    for head, body, src in LEAD:
        d.text((mx, y), head, font=fh, fill=INK)
        sw = d.textlength("  (" + src + ")", font=fsrc)
        d.text((W - mx - sw, y + 7), "(" + src + ")", font=fsrc, fill=GREY)
        y += 26
        for ln in wrap(d, body, fb, cw):
            d.text((mx, y), ln, font=fb, fill=INK)
            y += 17
        y += 6
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 10

    # Two columns of items
    col_w = (cw - 24) // 2
    fitem = font(SANS, item_size)
    fsec = font(SANS_B, 12)
    line_h = item_size + 4
    half = (len(ITEMS) + 1) // 2
    cols = [ITEMS[:half], ITEMS[half:]]
    col_bottom = y
    for ci, col in enumerate(cols):
        x = mx + ci * (col_w + 24)
        cy = y
        cur_sec = None
        for sec, head, src in col:
            if sec != cur_sec:
                if cur_sec is not None:
                    cy += 4
                d.text((x, cy), sec, font=fsec, fill=BLUE)
                cy += 16
                d.line([(x, cy), (x + col_w, cy)], fill=BLUE, width=1)
                cy += 6
                cur_sec = sec
            text = head + "  (" + src + ")"
            lines = wrap(d, text, fitem, col_w)
            for ln in lines:
                d.text((x, cy), ln, font=fitem, fill=INK)
                cy += line_h
            cy += 2
        col_bottom = max(col_bottom, cy)
    y = col_bottom + 6
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # DATE CHECK box
    fdc = font(SANS_B, 13)
    fdi = font(SANS, 11)
    box_top = y
    d.rectangle([(mx, y), (W - mx, y + 22)], fill=RED)
    d.text((mx + 8, y + 4), "DATE CHECK — big stories NOT from today (first reported earlier)",
           font=fdc, fill=(255, 255, 255))
    y += 30
    dc_half = (len(DATE_CHECK) + 1) // 2
    dc_cols = [DATE_CHECK[:dc_half], DATE_CHECK[dc_half:]]
    dc_bottom = y
    for ci, col in enumerate(dc_cols):
        x = mx + 8 + ci * (col_w + 8)
        cy = y
        for head, when in col:
            lines = wrap(d, head + " — " + when, fdi, col_w - 8)
            for ln in lines:
                d.text((x, cy), ln, font=fdi, fill=(60, 60, 60))
                cy += 14
            cy += 1
        dc_bottom = max(dc_bottom, cy)
    y = dc_bottom + 4
    d.rectangle([(mx, box_top), (W - mx, y)], outline=RED, width=2)
    y += 10

    # Footer
    ff = font(SANS, 10)
    draw_center(d, y, "Sources: Reuters, Guardian, RNZ, European Council, KCNA, TechCrunch, "
                       "Bloomberg, UNCTAD, courts & wires. Compiled 27 Nov 2026.",
                ff, GREY)
    y += 14
    draw_center(d, y, "Every story above was first reported on Friday 27 November 2026, "
                       "in some time zone.", ff, GREY)
    return img, y


def main():
    for size in (13, 12, 11):
        img, used = render(size)
        if used <= H - 8:
            print(f"rendered with item font {size}, used height {used}/{H}")
            break
    else:
        print(f"WARNING: overflow, used height {used}/{H}")
    img.save("entry.png", optimize=True)
    import os
    print("entry.png bytes:", os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
