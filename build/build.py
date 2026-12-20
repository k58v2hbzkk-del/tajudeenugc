"""Builds index.html and the PDF playbook from kit.py.  Run: python3 build/build.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kit import CHAPTERS, RULES, CHECKLIST, TITLE, TAGLINE, WORKED_EXAMPLE, HOOKS, NICHES, NICHE_NOTE, TOOLS, SHOWCASE, counts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
os.makedirs(A, exist_ok=True)
e = html.escape
NC, NS, NP, NH = counts()
WORDS = {8:'Eight',9:'Nine',10:'Ten',11:'Eleven',12:'Twelve'}

LOCK = '<svg class="lock" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/></svg>'

cards = "".join(
    f'<article class="ch reveal">{LOCK}<div class="num">{c["n"]}</div><h3>{e(c["title"])}</h3><p>{e(c["sum"])}</p>'
    f'<div class="meta"><span class="pill">{len(c["steps"])} steps</span><span class="pill">{len(c["prompts"])} prompt{"s" if len(c["prompts"])>1 else ""}</span></div></article>'
    for c in CHAPTERS)

guide = ""
for c in CHAPTERS:
    steps = "".join(f'<div class="gstep"><div class="i">{i+1:02d}</div><div><b>{e(t)}</b><span>{e(d)}</span></div></div>' for i, (t, d) in enumerate(c["steps"]))
    prompts = "".join(f'<div class="prompt"><div class="ph"><span>Prompt · {e(t)}</span><button class="copy" type="button">Copy</button></div><pre>{e(p)}</pre></div>' for t, p in c["prompts"])
    guide += (f'<details class="gch"{" open" if c["n"]=="01" else ""}><summary><span class="num">{c["n"]}</span><div><h3>{e(c["title"])}</h3><p>{e(c["sum"])}</p></div><span class="plus">+</span></summary>'
              f'<div class="gbody">{steps}{prompts}</div></details>')

checklist = "".join(f'<label><input type="checkbox"><span>{e(x)}</span></label>' for x in CHECKLIST)
rules = "".join(f"<li>{e(x)}</li>" for x in RULES["items"])
marquee = "".join(f"<span><em>{w}</em></span>" for w in ["Script", "Face", "Scenes", "Voice", "Clips", "Edit", "Post"])
wave = "".join(f'<i style="height:{h}px;animation-delay:{i*0.09:.2f}s"></i>' for i, h in enumerate([8, 16, 22, 12, 18, 9, 20, 14, 7]))

bonus = "".join(f'<div class="bcard reveal"><div class="big">{b}</div><h3>{e(h)}</h3><p>{e(d)}</p></div>' for b, h, d in [
    (str(NH), "Hook bank", "Opening lines sorted by video type. Tap one to copy it."),
    ("1", "Full worked example", "One real video taken from idea to export, every prompt shown."),
    (str(len(NICHES)), "Niche prompt packs", "Ready-made frames, clips and B-roll for " + ", ".join(n.split(" ")[0].lower() for n, _ in NICHES[:4]) + " and more."),
    ("$", "Tools & costs", "What's free, what's worth paying for, and roughly how much."),
])

if SHOWCASE:
    figs = "".join(f'<figure class="reveal"><video src="{e(v["video"])}" poster="{e(v.get("poster",""))}" muted loop playsinline preload="metadata" controls></video><figcaption>{e(v.get("title",""))}</figcaption></figure>' for v in SHOWCASE)
    showcase = f'<section id="examples"><div class="wrap"><div class="sec-k reveal">Showcase</div><h2 class="reveal">Made with <span class="serif" style="color:var(--gold2)">this kit.</span></h2><p class="sec-sub reveal">Every one of these came from the prompts inside. No cameras, no actors.</p><div class="show">{figs}</div></div></section>'
else:
    showcase = ""

we = "".join(f'<div class="wrow"><b>{e(k)}</b><div>{e(v)}</div></div>' for k, v in WORKED_EXAMPLE["parts"])
hooks = "".join(f'<div class="hgrp"><h4>{e(k)}</h4>' + "".join(f'<button class="hook" type="button">{e(h)}</button>' for h in v) + '</div>' for k, v in HOOKS.items())
niche = "".join(f'<details class="gch"><summary><span class="num">{i+1:02d}</span><div><h3>{e(n)}</h3><p>{len(ps)} prompts · swap in your product</p></div><span class="plus">+</span></summary><div class="gbody">'
                + "".join(f'<div class="prompt"><div class="ph"><span>Prompt · {e(t2)}</span><button class="copy" type="button">Copy</button></div><pre>{e(p2)}</pre></div>' for t2, p2 in ps) + '</div></details>' for i, (n, ps) in enumerate(NICHES))
tools = ('<div class="trow h"><span>Step</span><span>Free</span><span>Paid</span><span>Cost</span></div>' +
         "".join(f'<div class="trow"><b>{e(a)}</b><span><i>Free</i>{e(b)}</span><span><i>Paid</i>{e(c2)}</span><span class="c"><i>Cost</i>{e(d)}</span></div>' for a, b, c2, d in TOOLS["rows"]))
extras_guide = (f'<div class="xsec"><div class="sec-k">Worked example</div><h3>{e(WORKED_EXAMPLE["title"])}</h3><p>{e(WORKED_EXAMPLE["intro"])}</p><div class="wex">{we}</div></div>'
    f'<div class="xsec"><div class="sec-k">Hook bank</div><h3>{NH} openers that stop the scroll</h3><p>Tap any line to copy it. Swap the [brackets] for your product, then run it through the Hook sharpener prompt in chapter 02.</p><div class="hooks">{hooks}</div></div>'
    f'<div class="xsec"><div class="sec-k">Prompt library</div><h3>Ready-made prompts by niche</h3><p>Pair these with your identity card from chapter 03.</p><div class="acc" style="margin-top:20px">{niche}</div><p class="note">{e(NICHE_NOTE)}</p></div>'
    f'<div class="xsec"><div class="sec-k">Tools &amp; costs</div><h3>What you need, and what it costs</h3><p>{e(TOOLS["asof"])}</p><div class="tools">{tools}</div><p class="note">{e(TOOLS["tip"])}</p></div>')

t = open(os.path.join(ROOT, "build", "template.html"), encoding="utf-8").read()
for k, v in {"CHAPTER_CARDS": cards, "GUIDE": guide, "CHECKLIST": checklist, "RULES_TITLE": e(RULES["title"]), "RULES": rules,
             "MARQUEE": marquee, "WAVE": wave, "N_CHAPTERS": str(NC), "N_STEPS": str(NS), "N_PROMPTS": str(NP),
             "N_HOOKS": str(NH), "N_WORD": WORDS.get(NC, str(NC)), "BONUS_CARDS": bonus, "SHOWCASE": showcase, "EXTRAS_GUIDE": extras_guide}.items():
    t = t.replace("{{" + k + "}}", v)
assert "{{" not in t
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(t)

# ---- profile picture placeholder (golden crescent) ----
open(os.path.join(A, "pfp.svg"), "w").write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><defs><radialGradient id="b" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#1c1810"/><stop offset="1" stop-color="#050505"/></radialGradient>'
    '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbe3a0"/><stop offset=".5" stop-color="#e8b84a"/><stop offset="1" stop-color="#a77a22"/></linearGradient>'
    '<mask id="m"><rect width="200" height="200" fill="#fff"/><circle cx="124" cy="82" r="58" fill="#000"/></mask></defs>'
    '<rect width="200" height="200" fill="url(#b)"/><circle cx="96" cy="104" r="62" fill="url(#g)" mask="url(#m)"/>'
    '<circle cx="150" cy="56" r="3" fill="#f7d987"/><circle cx="160" cy="132" r="2" fill="#f7d987" opacity=".7"/></svg>')

# ---- PDF playbook ----
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("R", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("B", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("I", F + "DejaVuSerif-Italic.ttf") if os.path.exists(F + "DejaVuSerif-Italic.ttf") else TTFont("I", F + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("M", F + "DejaVuSansMono.ttf"))
BG, INK, MUTE, GOLD, CARD, LINE = map(HexColor, ["#0b0a0d", "#f4efe6", "#a59e93", "#e8b84a", "#17151b", "#2a2630"])
W, H = A4
M = 52
pdf = os.path.join(A, "the-ai-ugc-kit-by-tajudeen.pdf")
c = canvas.Canvas(pdf, pagesize=A4)
c.setTitle("The AI UGC Kit — by Tajudeen"); c.setAuthor("Tajudeen (@Tajudeen)")
page = [0]

def bg():
    c.setFillColor(BG); c.rect(0, 0, W, H, fill=1, stroke=0)

def footer():
    page[0] += 1
    c.setFont("R", 8); c.setFillColor(MUTE)
    c.drawString(M, 28, "The AI UGC Kit · by Tajudeen · @Tajudeen on X")
    c.drawRightString(W - M, 28, str(page[0]))

def new_page():
    footer(); c.showPage(); bg()
    return H - M

def para(y, text, font="R", size=10.5, color=INK, lead=1.45, width=W - 2 * M, x=M):
    lines = simpleSplit(text, font, size, width)
    for ln in lines:
        if y < 60:
            y = new_page()
        c.setFont(font, size); c.setFillColor(color); c.drawString(x, y, ln); y -= size * lead
    return y

def crescent(cx, cy, r, cut=None):
    p = c.beginPath(); c.saveState()
    c.setFillColor(GOLD); c.circle(cx, cy, r, fill=1, stroke=0)
    c.setFillColor(cut or BG); c.circle(cx + r * .45, cy + r * .35, r * .92, fill=1, stroke=0)
    c.restoreState()

# cover
bg()
c.setFillColor(HexColor("#16120a")); c.circle(W - 60, H - 120, 260, fill=1, stroke=0)
c.saveState(); pth=c.beginPath(); pth.circle(W - 150, H - 190, 82); c.clipPath(pth, stroke=0, fill=0); c.drawImage(os.path.join(A,"pfp.jpg"), W-232, H-272, 164, 164); c.restoreState(); c.setStrokeColor(GOLD); c.setLineWidth(2); c.circle(W - 150, H - 190, 82, fill=0, stroke=1); c.setLineWidth(1)
c.setFillColor(GOLD); c.setFont("R", 10); c.drawString(M, H - 80, "FREE PLAYBOOK")
c.setFillColor(INK); c.setFont("B", 52); c.drawString(M, H - 330, "The AI"); c.drawString(M, H - 388, "UGC Kit")
c.setFillColor(GOLD); c.setFont("I", 26); c.drawString(M, H - 428, "by Tajudeen")
y = para(H - 480, TAGLINE, size=13, color=MUTE, width=360)
c.setFillColor(INK); c.setFont("B", 22)
for i, (n, l) in enumerate([(NC, "chapters"), (NP, "prompts"), (NH, "hooks")]):
    x = M + i * 120
    c.setFont("B", 26); c.setFillColor(INK); c.drawString(x, 150, str(n))
    c.setFont("R", 10); c.setFillColor(MUTE); c.drawString(x, 134, l)
c.setStrokeColor(LINE); c.line(M, 110, W - M, 110)
c.setFont("R", 9); c.setFillColor(MUTE); c.drawString(M, 92, "x.com/Tajudeen  ·  Anything in [brackets] is yours to fill in.")
c.showPage(); bg()

# contents
y = H - M - 20
c.setFillColor(GOLD); c.setFont("R", 10); c.drawString(M, y, "CONTENTS"); y -= 40
for ch in CHAPTERS:
    c.setFont("I", 26); c.setFillColor(GOLD); c.drawString(M, y, ch["n"])
    c.setFont("B", 14); c.setFillColor(INK); c.drawString(M + 56, y + 6, ch["title"])
    c.setFont("R", 10); c.setFillColor(MUTE); c.drawString(M + 56, y - 9, ch["sum"][:95])
    y -= 52
for lab in ["Worked example", "Hook bank", "Prompt library by niche", "Tools & costs", "Checklist + before you post"]:
    c.setFont("B", 12); c.setFillColor(INK); c.drawString(M + 56, y + 6, lab); y -= 22

# chapters
for ch in CHAPTERS:
    y = new_page() - 10
    c.setFont("I", 64); c.setFillColor(GOLD); c.drawString(M, y - 40, ch["n"]); y -= 76
    y = para(y, ch["title"], font="B", size=22, lead=1.25)
    y = para(y - 2, ch["sum"], color=MUTE, size=11.5) - 12
    for i, (t, d) in enumerate(ch["steps"]):
        if y < 120: y = new_page()
        c.setStrokeColor(LINE); c.setDash(2, 3); c.line(M, y + 12, W - M, y + 12); c.setDash()
        c.setFont("M", 9); c.setFillColor(GOLD); c.drawString(M, y - 2, f"{i+1:02d}")
        y = para(y - 2, t, font="B", size=11.5, x=M + 28, width=W - 2 * M - 28)
        y = para(y, d, color=MUTE, size=10.5, x=M + 28, width=W - 2 * M - 28) - 10
    for t, p in ch["prompts"]:
        lines = simpleSplit(p, "M", 9, W - 2 * M - 28)
        h = 34 + len(lines) * 13.5
        if y - h < 60: y = new_page()
        y -= 6
        c.setFillColor(CARD); c.setStrokeColor(LINE); c.roundRect(M, y - h, W - 2 * M, h, 10, fill=1, stroke=1)
        c.setFont("R", 8.5); c.setFillColor(GOLD); c.drawString(M + 14, y - 18, "PROMPT · " + t.upper())
        yy = y - 36
        c.setFont("M", 9); c.setFillColor(HexColor("#d9d2c6"))
        for ln in lines: c.drawString(M + 14, yy, ln); yy -= 13.5
        y -= h + 12

def prompt_box(y, t, p):
    lines = simpleSplit(p, "M", 9, W - 2 * M - 28)
    h = 34 + len(lines) * 13.5
    if y - h < 60: y = new_page()
    y -= 6
    c.setFillColor(CARD); c.setStrokeColor(LINE); c.roundRect(M, y - h, W - 2 * M, h, 10, fill=1, stroke=1)
    c.setFont("R", 8.5); c.setFillColor(GOLD); c.drawString(M + 14, y - 18, "PROMPT · " + t.upper())
    yy = y - 36; c.setFont("M", 9); c.setFillColor(HexColor("#d9d2c6"))
    for ln in lines: c.drawString(M + 14, yy, ln); yy -= 13.5
    return y - h - 12

def section(title, intro):
    y = new_page() - 10
    c.setFont("R", 9); c.setFillColor(GOLD); c.drawString(M, y, "BONUS"); y -= 30
    y = para(y, title, font="B", size=22, lead=1.25)
    return para(y - 2, intro, color=MUTE, size=11) - 14

y = section(WORKED_EXAMPLE["title"], WORKED_EXAMPLE["intro"])
for k, v in WORKED_EXAMPLE["parts"]:
    if y < 110: y = new_page()
    c.setStrokeColor(LINE); c.setDash(2, 3); c.line(M, y + 12, W - M, y + 12); c.setDash()
    y = para(y - 2, k, font="B", size=11, color=GOLD)
    for ln in v.split("\n"):
        y = para(y, ln, size=10.5, color=INK)
    y -= 10

y = section(f"Hook bank: {NH} openers", "Swap the [brackets] for your product, then sharpen with the chapter 02 prompt.")
for k, v in HOOKS.items():
    if y < 160: y = new_page()
    y = para(y, k.upper(), font="B", size=10, color=GOLD) - 2
    for h in v:
        y = para(y, "—  " + h, size=10.5) - 1
    y -= 12

y = section("Prompt library by niche", "Pair these with your identity card from chapter 03. " + NICHE_NOTE)
for n, ps in NICHES:
    if y < 200: y = new_page()
    y = para(y, n, font="B", size=14) - 2
    for t2, p2 in ps: y = prompt_box(y, t2, p2)
    y -= 6

y = section("Tools & costs", TOOLS["asof"])
for a, b, c2, d in TOOLS["rows"]:
    if y < 130: y = new_page()
    c.setStrokeColor(LINE); c.setDash(2, 3); c.line(M, y + 12, W - M, y + 12); c.setDash()
    c.setFont("B", 11.5); c.setFillColor(INK); c.drawString(M, y - 2, a)
    c.setFont("B", 11); c.setFillColor(GOLD); c.drawRightString(W - M, y - 2, d)
    y -= 18
    y = para(y, "Free: " + b, size=10, color=MUTE)
    y = para(y, "Paid: " + c2, size=10, color=MUTE) - 10
y = para(y - 6, TOOLS["tip"], size=10.5, color=INK)

# checklist + rules
y = new_page() - 10
y = para(y, "Video checklist", font="B", size=22) - 8
for x in CHECKLIST:
    c.setStrokeColor(GOLD); c.roundRect(M, y - 3, 11, 11, 2.5, fill=0, stroke=1)
    y = para(y, x, x=M + 22, width=W - 2 * M - 22, size=11) - 6
y -= 24
y = para(y, RULES["title"], font="B", size=22) - 8
for x in RULES["items"]:
    c.setFillColor(GOLD); c.circle(M + 4, y + 3.5, 3, fill=1, stroke=0)
    y = para(y, x, x=M + 18, width=W - 2 * M - 18, color=MUTE, size=11) - 8
y -= 30
crescent(M + 22, y - 10, 20)
c.setFont("B", 13); c.setFillColor(INK); c.drawString(M + 56, y - 4, "Made something with this kit?")
c.setFont("R", 10.5); c.setFillColor(MUTE); c.drawString(M + 56, y - 20, "Tag @Tajudeen on X — I share the best ones.")
footer(); c.save()

# ---- social preview image ----
from PIL import Image, ImageDraw, ImageFont, ImageFilter
og = Image.new("RGB", (1200, 630), "#08070a"); d = ImageDraw.Draw(og)
glow = Image.new("RGB", (1200, 630), "#08070a"); ImageDraw.Draw(glow).ellipse((760, -160, 1360, 440), fill="#3a2b0e")
og = Image.blend(og, glow.filter(ImageFilter.GaussianBlur(90)), 1); d = ImageDraw.Draw(og)
def font(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
if not os.path.exists(FB): FB = F + "DejaVuSans-Bold.ttf"
if not os.path.exists(FR): FR = F + "DejaVuSans.ttf"
d.text((80, 90), "FREE KIT · BY @TAJUDEEN", font=font(FR, 26), fill="#e8b84a")
d.text((80, 150), "AI creators that", font=font(FB, 84), fill="#f4efe6")
d.polygon([(76, 272), (462, 258), (472, 352), (84, 366)], fill="#e8b84a")
d.text((96, 262), "feel real.", font=font(FB, 84), fill="#140f04")
d.text((80, 420), f"{NC} chapters  ·  {NP} prompts  ·  {NH} hooks  ·  PDF", font=font(FR, 30), fill="#a59e93")
pf = Image.open(os.path.join(A, "pfp.jpg")).resize((300, 300), Image.LANCZOS)
mk = Image.new("L", (300, 300), 0); ImageDraw.Draw(mk).ellipse((0, 0, 299, 299), fill=255)
d.ellipse((826, 176, 1134, 484), fill="#e8b84a"); og.paste(pf, (830, 180), mk)
d.rounded_rectangle((880, 470, 1084, 516), 23, fill="#f4efe6"); d.text((902, 476), "@Tajudeen", font=font(FB, 28), fill="#111111")
og.save(os.path.join(A, "og.png"))
print("built", NC, NS, NP, NH)
