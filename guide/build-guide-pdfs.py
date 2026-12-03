# Builds the one-page free-guide PDFs (and their page-1 preview JPGs) for guides that were made in the cloud.
# Run from the site folder:  python3 guide/build-guide-pdfs.py [slug ...]
# Output: guides/<file>.pdf and guides/<file>.jpg, same look as the original 5 (cream, charcoal, terracotta, sage, gold; Inter only).
import sys, html, asyncio
from playwright.async_api import async_playwright

PDFS = {
 "kidney": dict(file="kidney", brand="MARK TALKS HEALTH",
   title="1 in 7 Adults Has Kidney Disease and Most Don't Know It",
   sub="What the research shows about food, movement and protecting your kidneys",
   why="Your kidneys filter your whole blood supply about 30 times a day, and they can lose most of their function before you feel a thing. That is why kidney disease is called silent. The good news: everyday food and movement habits show up again and again in the research as ways to protect them.",
   rows=[
    ("The silent problem", "About 37 million American adults, roughly 1 in 7, have chronic kidney disease, and about 87% of them don't know it.", "CDC 2023"),
    ("Ultra-processed food", "In 14,679 adults followed for 24 years, the biggest ultra-processed food eaters had 24% higher risk of kidney disease.", "Am J Kidney Dis 2022"),
    ("Sugary drinks", "A drinking pattern heavy in soda and sweetened fruit drinks was linked to 61% higher odds of developing kidney disease.", "Kidney Int Rep 2019"),
    ("Plant-based eating", "A healthy plant-based diet was linked to 14% lower kidney disease risk and slower loss of kidney function.", "CJASN 2019"),
    ("DASH diet", "People who ate least like the DASH diet were 16% more likely to develop kidney disease over 23 years.", "Am J Kidney Dis 2016"),
    ("Mediterranean diet", "Men who ate most like the Mediterranean diet were 42% less likely to have kidney disease.", "CJASN 2013"),
    ("Fruits and vegetables", "In stage 3 kidney disease, extra fruits and vegetables protected kidney function over 3 years as well as bicarbonate pills.", "Kidney Int 2014"),
    ("Walking", "In 6,363 kidney patients, walkers had 33% lower risk of death and 21% lower risk of needing dialysis.", "CJASN 2014"),
    ("Walk more often", "Walking 5 or more times a week was linked to about 44% lower dialysis risk, the more often the better.", "CJASN 2014"),
    ("Activity minutes", "Kidney patients active over 150 minutes a week lost kidney function more slowly than inactive patients (6.2% vs 9.6% a year).", "JASN 2014"),
    ("Salt", "Kidney patients eating the most salt had 36% more heart events and 81% more strokes than those eating the least.", "JAMA 2016"),
   ],
   take="your kidneys respond to what you eat and how much you move, years before problems show up on their own.",
   practice="Ask your doctor for 2 simple tests, an eGFR blood test and a urine albumin test, especially if you have high blood pressure or diabetes. Swap sugary drinks for water. Cut back on packaged, salty and ultra-processed food and fill your plate with vegetables, fruit, beans and olive oil. Walk most days of the week. Go easy on over-the-counter pain pills like ibuprofen. If you already have kidney disease, talk to your doctor before changing your diet, protein, potassium or fasting, because some changes need to be tailored to you.",
   refs="CDC Chronic Kidney Disease in the United States 2023 · Am J Kidney Dis 2022 (PMID 35679994) · Kidney Int Rep 2019 (PMID 30591520) · CJASN 2019 (PMID 31023928) · Am J Kidney Dis 2016 (PMID 27519166) · CJASN 2013 (PMID 23744002) · Kidney Int 2014 (PMID 24694986) · CJASN 2014 (PMID 24832096) · JASN 2014 (PMID 24335971) · JAMA 2016 (PMID 27218629)"),
 "arthritis": dict(file="arthritis", brand="MARK TALKS HEALTH",
   title="Every Pound You Lose Takes 4 Pounds Off Your Knees",
   sub="What the research shows about food, movement and rebuilding your joints",
   why="Arthritis is the number one cause of disability in America, and most people are told it's just wear and tear. But joints are living tissue. The research shows that weight, inflammatory food, movement and the building blocks of collagen all change how your joints feel and work.",
   rows=[
    ("How common", "About 53 million American adults, more than 1 in 5, have been diagnosed with arthritis.", "CDC MMWR 2023"),
    ("Knee load", "Every pound of weight lost took about 4 pounds of pressure off the knee with every step.", "Arthritis Rheum 2005"),
    ("Diet + exercise", "Older adults with knee arthritis who lost about 11% of their weight with diet and exercise had less pain, better function and lower inflammation after 18 months.", "JAMA 2013"),
    ("Plant-based food", "On a vegan diet, people with rheumatoid arthritis saw swollen joints drop from 7 to 3.3 in 16 weeks.", "Am J Lifestyle Med 2022"),
    ("Fasting", "A 7 to 10 day fast followed by a vegetarian diet cut tender joints, swelling, pain and morning stiffness, and the benefits held for a year.", "Lancet 1991"),
    ("Mediterranean diet", "People with rheumatoid arthritis on a Mediterranean diet had less inflammation, better function and more energy within 12 weeks.", "Ann Rheum Dis 2003"),
    ("Sugary soda", "Women who drank 1 or more sugary sodas a day had 63% higher risk of rheumatoid arthritis. Diet soda showed no link.", "Am J Clin Nutr 2014"),
    ("Collagen", "250 people with knee arthritis took 10 g of collagen a day for 6 months and had less knee pain. Those who ate the least meat benefited most.", "Int J Food Sci Nutr 2009"),
    ("Gelatin + vitamin C", "15 g of gelatin with vitamin C taken 1 hour before exercise doubled a blood marker of collagen building.", "Am J Clin Nutr 2017"),
    ("Turmeric", "In 367 people with knee arthritis, turmeric extract worked as well as ibuprofen for pain, with fewer stomach complaints.", "Clin Interv Aging 2014"),
    ("Tai chi", "Tai chi twice a week for 12 weeks helped knee arthritis as much as physical therapy, plus better mood, and lasted a full year.", "Ann Intern Med 2016"),
   ],
   take="joints are not just worn out parts, they respond to your weight, your food and the way you move.",
   practice="If you carry extra weight, start there, because every pound counts 4 times at the knee. Cut sugary soda, fried food and processed meat, and eat more vegetables, fruit, beans, fish and olive oil. Move every day, gently at first: walking, tai chi or simple strength work. Feed your joints collagen foods like bone broth, fish and chicken with the skin, paired with vitamin C foods like oranges, berries or peppers, ideally before you move. Talk to your doctor before fasting, starting turmeric or changing any arthritis medication.",
   refs="CDC MMWR 2023;72(41) · Arthritis Rheum 2005 (PMID 15986358) · JAMA 2013 (PMID 24065013) · Am J Lifestyle Med 2022 (PMID 39981557) · Lancet 1991 (PMID 1681264) · Ann Rheum Dis 2003 (PMID 12594104) · Am J Clin Nutr 2014 (PMID 25030783) · Int J Food Sci Nutr 2009 (PMID 19212858) · Am J Clin Nutr 2017 (PMID 27852613) · Clin Interv Aging 2014 (PMID 24672232) · Ann Intern Med 2016 (PMID 27183035)"),
}

CSS = """
@page{size:Letter;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{width:8.5in;height:11in;background:#f7f1e7;color:#2b2724;font-family:'Inter',sans-serif;font-size:9.3pt;line-height:1.38;padding:.38in .5in .28in;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:7.6pt;font-weight:600;letter-spacing:.16em;color:#6e6259;text-transform:uppercase}
.top b{color:#b8924a;font-weight:600}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:24pt;line-height:1.05;letter-spacing:-.01em;margin:.12in 0 .05in}
.sub{color:#c0623f;font-weight:600;font-size:10.5pt;margin:0 0 .11in}
p{margin:0 0 .1in}
h2{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:12.5pt;color:#7a8f6e;margin:.06in 0 .06in}
table{width:100%;border-collapse:collapse;font-size:8.7pt}
th{background:#2b2724;color:#fff;text-align:left;font-weight:600;font-size:8pt;padding:5px 8px}
td{padding:4.5px 8px;vertical-align:top;border-bottom:1px solid #e2d6c4}
tr:nth-child(even) td{background:#efe5d6}
td.a{color:#c0623f;font-weight:700;width:1.35in}
td.s{color:#6e6259;width:1.35in;font-size:8pt}
.take{margin:.1in 0 .08in}
.take b,.why b,.prac b{font-weight:700}
.take b{color:#c0623f}
.cta{margin-top:auto;background:#2b2724;color:#fff;border-left:5px solid #b8924a;border-radius:10px;padding:12px 18px;display:flex;justify-content:space-between;align-items:center}
.cta h3{margin:0;font-size:11.5pt;font-weight:700}
.cta h3 span{color:#e0b76a}
.cta p{margin:2px 0 0;font-size:9pt;color:#ece4d8}
.kw{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:22pt;color:#e0b76a;letter-spacing:.04em}
.refs{font-size:6.6pt;color:#8a7d70;margin:.08in 0 .05in;line-height:1.35}
.foot{display:flex;justify-content:space-between;font-size:7pt;color:#6e6259;border-top:1px solid #e2d6c4;padding-top:5px}
"""

def page(g):
    e = html.escape
    rows = "".join(f'<tr><td class="a">{e(a)}</td><td>{e(f)}</td><td class="s">{e(s)}</td></tr>' for a, f, s in g["rows"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><span>{e(g['brand'])}</span><span>Free guide <b>&bull;</b> marktalkshealth.com</span></div>
<h1>{e(g['title'])}</h1>
<div class="sub">{e(g['sub'])}</div>
<p class="why"><b>Why it matters.</b> {e(g['why'])}</p>
<h2>What the research shows</h2>
<table><tr><th>Area</th><th>What the studies found</th><th>Source</th></tr>{rows}</table>
<p class="take"><b>The takeaway:</b> {e(g['take'])}</p>
<p class="prac"><b>Putting it into practice.</b> {e(g['practice'])}</p>
<div class="cta"><div><h3>Want a plan built around <span>you</span>?</h3><p>Comment HEAL on any of my posts and I'll send you my free healing assessment, or visit marktalkshealth.com</p></div><div class="kw">HEAL</div></div>
<div class="refs">References: {e(g['refs'])}. Full studies on PubMed (pubmed.ncbi.nlm.nih.gov/PMID).</div>
<div class="foot"><span>Mark Talks Health</span><span>For education only, not medical advice. Talk to your doctor before changing medication or treatment.</span></div>
</body></html>"""

async def main(slugs):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for s in slugs:
            g = PDFS[s]
            pg = await b.new_page(viewport={"width": 816, "height": 1056}, device_scale_factor=2)
            await pg.set_content(page(g), wait_until="networkidle")
            over = await pg.evaluate("document.body.scrollHeight > 1056")
            if over: print("WARNING: page runs over one page:", s)
            await pg.pdf(path=f"guides/{g['file']}.pdf", width="8.5in", height="11in", print_background=True)
            await pg.screenshot(path=f"guides/{g['file']}.png")
            await pg.close()
            from PIL import Image
            im = Image.open(f"guides/{g['file']}.png").convert("RGB"); im = im.resize((700, 906), Image.LANCZOS)
            im.save(f"guides/{g['file']}.jpg", quality=86); import os; os.remove(f"guides/{g['file']}.png")
            print("built", g["file"])
        await b.close()

asyncio.run(main(sys.argv[1:] or list(PDFS)))
