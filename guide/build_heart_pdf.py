# Dec 28 2026: the PDF that goes out by email with the heart guide. Same 4 parts as the page (words come from mini_heart.py).
# Run from the site folder: python3 guide/build_heart_pdf.py   -> guides/protect-yourself-from-heart-disease.pdf
import os, sys; sys.path.insert(0, "guide")
import mini_heart as M
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = "file://" + os.getcwd(); C = "file:///tmp/hp/i/"; SITE = "https://marktalkshealth.com"
os.makedirs("/tmp/hp/i", exist_ok=True)   # plain JPEGs keep the PDF small enough to open fast on a phone
def shrink(src, name, w): im = Image.open(src).convert("RGB"); im.thumbnail((w, w)); im.save(f"/tmp/hp/i/{name}.jpg", quality=84)
for d in M.DAYS: shrink(f"media/cookbooks/heart/{d[1]}.webp", d[1], 1500 if d[1] == "r13" else 420)
shrink("media/cookbooks/heart/cover.webp", "cover", 500); shrink("media/guides/artery-plaque.jpg", "artery", 1500)
its = lambda xs, n=False: "".join(f'<div class="it">{f"<i>{k+1}</i>" if n else ""}<div><b>{a}</b><span>{b}</span></div></div>' for k, (a, b) in enumerate(xs))
foot = lambda n: f'<footer><span>Mark Talks Health &middot; marktalkshealth.com</span><span>This is not medical advice. &nbsp; {n}</span></footer>'
def page(n, part, title, body): return f'<section><p class="n">{part}</p><h2>{title}</h2>{body}{foot(n)}</section>'
days = "".join(f'<div class="day"><img src="{C}{d[1]}.jpg"><div><b>Day {i+1}</b><p><u>Eat</u>{d[0]}</p><p><u>Move</u>{d[2]}</p><p><u>Change</u>{d[3]}</p></div></div>' for i, d in enumerate(M.DAYS))
H = f'''<!doctype html><meta charset="utf-8"><title>Protect Yourself From Heart Disease</title><style>
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter;color:#2b2724;font-size:17px;line-height:1.45;-webkit-print-color-adjust:exact}}
section{{width:8.5in;height:11in;padding:.55in .65in .7in;background:#fbf6ee;position:relative;break-after:page;overflow:hidden}}section:last-child{{break-after:auto}}
h1{{font-size:66px;line-height:1.03;letter-spacing:-.03em;font-weight:800;margin:0 0 18px}}h2{{font-size:42px;line-height:1.08;letter-spacing:-.02em;font-weight:800;margin:0 0 16px}}h3{{font-size:24px;line-height:1.15;margin:16px 0 8px}}
p{{margin:0 0 12px}}.n{{font-weight:700;color:#a34d2f;margin:0 0 6px}}
footer{{position:absolute;left:.65in;right:.65in;bottom:.35in;display:flex;justify-content:space-between;font-size:12.5px;color:#6e6259}}
.it{{display:flex;gap:16px;border-top:1px solid #e0d3bf;padding:12px 0}}.it b{{display:block;font-size:19px;line-height:1.3}}.it i{{flex:none;width:34px;height:34px;border-radius:50%;background:#c0623f;color:#fff;font-style:normal;font-weight:700;display:grid;place-items:center}}
.box{{background:#e6ebdf;border-radius:14px;padding:16px 20px;margin:12px 0}}.box p:last-child{{margin:0}}.warn{{background:#fbe6dc}}
.hero{{width:100%;height:3.5in;object-fit:cover;border-radius:16px;display:block;margin:0 0 22px}}
.less{{display:grid;grid-template-columns:1fr 1fr;gap:6px 20px;font-weight:600}}.less div:before{{content:"\\2715";color:#c0623f;margin-right:10px}}
.day{{display:flex;gap:18px;border-top:1px solid #e0d3bf;padding:9px 0;align-items:center}}.day img{{width:120px;height:88px;object-fit:cover;border-radius:10px;flex:none}}.day b{{font-size:18px;color:#a34d2f}}.day p{{margin:0;font-size:15.5px;line-height:1.38;padding-left:66px;text-indent:-66px}}.day u{{display:inline-block;width:66px;text-indent:0;text-decoration:none;font-weight:700}}
.two{{display:grid;grid-template-columns:1fr 1.25fr;gap:28px}}ul{{margin:0;padding-left:20px}}li{{margin-bottom:6px}}.src{{font-size:13.5px;color:#6e6259;margin:10px 0 0}}
a.btn{{display:block;text-align:center;background:#c0623f;color:#fff;font-weight:700;font-size:19px;text-decoration:none;border-radius:99px;padding:15px}}
.bk{{display:flex;gap:22px;align-items:center;background:#fff;border-radius:16px;padding:18px 22px;margin-top:16px}}.bk img{{width:112px;border-radius:5px}}.bk h3{{margin:0 0 6px}}.bk .btn{{background:#2b2724;font-size:17px;padding:12px}}
</style>
<section><img class="hero" src="{C}artery.jpg"><h1>Protect Yourself From Heart Disease</h1><p class="n">Part 1 of 4</p><h2 style="font-size:32px;margin-bottom:10px">{M.L[0][0]}</h2>
<p>Most people picture a clogged pipe. That's not what happens.</p><p>Plaque grows <b>inside the wall</b> of your artery. Cholesterol slips into the wall and goes bad. Your immune system rushes in to clean it up, and gets stuck there. After 20 or 30 years of that, the artery gets narrow and stiff.</p>
<div class="box"><p><b>What speeds it up:</b> smoking, high blood pressure, high LDL cholesterol, high blood sugar and sitting all day.</p><p><b>The good news:</b> you can work on every one of those.</p></div>{foot(1)}</section>
{page(2, "Part 2 of 4", M.L[1][0], f"""<p>Your legs are often one of the first places it shows. Take your socks off and look.</p>{its(M.SIGNS, True)}
<div class="box warn"><p><b>Call 911</b> if you have chest pain or pressure, or if a leg suddenly goes cold, pale and numb.</p><p><b>See a doctor this week</b> about a sore that hasn't healed in 2 weeks, or foot pain that wakes you up.</p></div>
<h3>The test to ask for</h3><p>These signs can have other causes. A quick, painless test can tell you. Say this to your doctor:</p><div class="box"><p><b>&ldquo;Would an ankle brachial index, an ABI, make sense for me?&rdquo;</b></p></div><p class="src">From the 2024 American Heart Association leg artery guideline.</p>""")}
{page(3, "Part 3 of 4", M.L[2][0], f"""<img class="hero" style="height:1.75in;margin-bottom:14px" src="{C}r13.jpg"><h3 style="margin-top:0">Eat more of these</h3>{its(M.FOODS)}<h3>Cut back on these</h3><div class="less">{"".join(f"<div>{x}</div>" for x in M.LESS)}</div>
<p class="src">Taking warfarin? Talk to your doctor before you add a lot of leafy greens. Skip the nuts if you're allergic. Studies: olive oil and nuts, New England Journal of Medicine 2018. Beans, CMAJ 2014. The rest are listed in The Heart Disease Diet.</p>""")}
{page(4, "Part 4 of 4", M.L[3][0], f"""{days}<p class="src">Talk to your doctor before you start if you have any of the 5 signs, a heart problem or diabetes. If walking gives you chest pain, stop and call 911. Keep taking your medicine.</p>""")}
{page(5, "Start here", "Your day 1 dinner", f"""<img class="hero" style="height:2.3in;margin-bottom:14px" src="{C}r13.jpg"><h3 style="margin-top:0">Lemon garlic salmon with broccoli and tomatoes</h3><div class="two"><div><p><b>You need (serves 4)</b></p><ul><li>4 salmon fillets, about 6 oz each</li><li>1 large head of broccoli</li><li>2 cups cherry tomatoes</li><li>3 tbsp extra virgin olive oil</li><li>4 cloves garlic, grated</li><li>1 lemon</li></ul></div>
<div><p><b>Make it</b></p><ul><li>Heat the oven to 425&deg;F. Toss the broccoli and tomatoes in 2 tbsp of the oil and roast 10 minutes.</li><li>Mix the rest of the oil with the garlic and lemon zest. Brush it on the salmon.</li><li>Add the salmon to the pan and roast 10 to 12 minutes. Squeeze the lemon over everything.</li></ul></div></div>
<h3 style="margin-top:20px">Now see where your heart stands</h3><a class="btn" href="{SITE}/guide/heart?utm_source=pdf&utm_medium=guide&utm_campaign=heart#quiz">Take the 60 second quiz</a>
<div class="bk"><img src="{C}cover.jpg"><div><h3>The Heart Disease Diet</h3><p>All the recipes from your 7 day plan, plus 37 more. 44 in total, with a photo of every one.</p><a class="btn" href="{SITE}/cookbooks/heart-disease-diet?utm_source=pdf&utm_medium=heart-guide">See inside &middot; $19</a></div></div>""")}'''
os.makedirs("/tmp/hp", exist_ok=True); open("/tmp/hp/h.html", "w").write(H)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=816, height=1056)); g.goto("file:///tmp/hp/h.html"); g.wait_for_timeout(500)
    for i, (h, room) in enumerate(g.evaluate("[...document.querySelectorAll('section')].map(s=>{const f=s.querySelector('footer').getBoundingClientRect().top,l=[...s.children].filter(x=>x.tagName!='FOOTER').pop().getBoundingClientRect().bottom;return [s.scrollHeight,Math.round(f-l)]})")): print("page", i+1, "space left", room); assert room > 4
    g.pdf(path="guides/protect-yourself-from-heart-disease.pdf", prefer_css_page_size=True, print_background=True); b.close()
