# Dec 28 2026: the free heart mini course (4 short lessons, then the quiz, then cookbook + course waitlist).
# Built from the Dec 23 "5 artery signs" draft and The Heart Disease Diet cookbook. Used by build-guides.py for guide/heart-new.html (preview).
R = "/media/cookbooks/heart/"
SIGNS = [
 ("Your calf hurts when you walk, and stops when you rest", "Walking muscles need a lot more blood. A narrow artery can't send it, so the muscle hurts."),
 ("One foot is colder than the other", "The warmth in your feet comes from your blood. Less blood, colder foot."),
 ("Shiny skin on your shin, with the hair gone", "Hair and skin need a steady supply of blood. When it runs short, they go first."),
 ("A sore on your foot that won't heal", "Healing takes far more blood than normal. Without it, the repair starts, then stalls."),
 ("Burning foot pain that wakes you up at night", "Lying down takes away the help from gravity. Hanging your leg off the bed brings it back."),
]
FOODS = [
 ("Olive oil and nuts", "About 30% fewer heart attacks, strokes and heart deaths in a study of 7,447 people."),
 ("Beans and lentils", "1 serving a day lowered LDL cholesterol across 26 studies."),
 ("Leafy greens", "About 1 cup a day was linked to 12% less heart disease."),
 ("Oats and barley", "Their fiber grabs cholesterol and carries it out."),
 ("Salmon and sardines", "Omega 3 fats help calm inflammation."),
 ("Beets", "Beet juice lowered blood pressure about 8 points in 4 weeks."),
]
LESS = ["Sugary drinks", "Fried and fast food", "Bacon, hot dogs and deli meat", "Packaged snacks"]
DAYS = [
 ("Lemon garlic salmon with broccoli and tomatoes", "r13", "Walk 10 minutes", "Check both feet and shins tonight. That's your starting point."),
 ("Chicken and white bean soup with kale", "r07", "Walk 10 minutes", "Make olive oil your main cooking oil."),
 ("Garlic shrimp with white beans and spinach", "r15", "Walk 10 minutes, right after dinner", "Swap 1 sugary drink for water."),
 ("Herb-crusted cod with lemon barley", "r19", "Rest day. Just stay on your feet around the house", "Check your blood pressure at home or at a pharmacy."),
 ("Salmon patties with dill yogurt sauce", "r23", "Walk 15 minutes", "Skip 1 fried food today."),
 ("Big green salad with lemon tahini dressing", "r29", "Walk 15 minutes, and bring somebody", "Have a handful of nuts in place of a packaged snack."),
 ("Blueberry walnut protein oats", "r01", "Walk 15 minutes", "Check your feet again. Was the walk easier than day 1?"),
]
CSS = """
.les .n{font-size:18px;font-weight:700;color:var(--terraD);margin:0 0 6px}
.les h2{font-size:42px;margin:0 0 16px}.les p{font-size:21px;line-height:1.5;margin:0 0 18px}.les h3{font-size:30px;line-height:1.1;margin:28px 0 12px}
.les img.big{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:16px;margin:0 0 20px}
.les ol,.les ul{list-style:none;margin:0 0 20px;padding:0}
.les .it{border-top:1px solid var(--line);padding:18px 0}.les .it b{display:block;font-size:22px;line-height:1.3;margin-bottom:4px}.les .it span{font-size:20px;line-height:1.45}
.les .num .it{position:relative;padding-left:50px;counter-increment:s}.les .num{counter-reset:s}
.les .num .it:before{content:counter(s);position:absolute;left:0;top:18px;width:36px;height:36px;border-radius:50%;background:var(--terra);color:#fff;font-weight:700;font-size:19px;display:grid;place-items:center}
.les .less{display:grid;gap:10px}.les .less li{font-size:21px;font-weight:600;padding-left:34px;text-indent:-34px}.les .less li:before{content:"\\2715";color:var(--terra);font-weight:700;margin-right:12px}
.les .box{background:var(--sageS);border-radius:16px;padding:20px;margin:0 0 20px}.les .box p:last-child{margin:0}
.les .warn{background:#fbe6dc}
.les details{border:2px solid var(--line);border-radius:16px;margin:0 0 12px;background:#fff;overflow:hidden}
.les summary{list-style:none;cursor:pointer;padding:20px;font-size:23px;font-weight:700;display:flex;justify-content:space-between;align-items:center}.les summary::-webkit-details-marker{display:none}
.les summary:after{content:"+";font-size:32px;line-height:1;color:var(--terraD)}.les details[open]>summary:after{content:"\\2013"}
.les details img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.les .dd{padding:18px 20px 6px}.les .dd p{font-size:20px;margin:0 0 14px}.les .dd p b{display:block;font-size:17px;color:var(--terraD)}
.les .dd ul li,.les .dd ol li{font-size:19px;margin:0 0 8px;padding-left:22px;position:relative}.les .dd li:before{content:"\\2022";position:absolute;left:4px;color:var(--terra)}
.lnav{display:grid;gap:6px;margin-top:24px}.lbar{height:10px;background:var(--bg2);border-radius:99px;overflow:hidden;margin:0 0 20px}.lbar i{display:block;height:100%;background:var(--terra);transition:width .25s}
.les .src,.src{font-size:16px;line-height:1.45;color:var(--muted);margin:18px 0 0}
"""
def li(items): return "".join(f'<li class="it"><b>{a}</b><span>{b}</span></li>' for a, b in items)
def day(i, d):
    return (f'<details{" open" if i==0 else ""}><summary>Day {i+1}</summary><img src="{R}{d[1]}.webp" alt="{d[0]}" loading="lazy" width="600" height="450"><div class="dd">'
            f'<p><b>Eat</b>{d[0]}</p><p><b>Move</b>{d[2]}</p><p><b>One small change</b>{d[3]}</p></div></details>')
L = [
 ("How plaque really starts", f'''<img class="big" src="/media/guides/artery-plaque.jpg" alt="An artery narrowed by plaque" width="1000" height="667">
<p>Most people picture a clogged pipe. That's not what happens.</p>
<p>Plaque grows <b>inside the wall</b> of your artery. Cholesterol slips into the wall and goes bad. Your immune system rushes in to clean it up, and gets stuck there.</p>
<p>After 20 or 30 years of that, the artery gets narrow and stiff.</p>
<div class="box"><p><b>What speeds it up:</b> smoking, high blood pressure, high LDL cholesterol, high blood sugar and sitting all day.</p><p><b>The good news:</b> you can work on every one of those.</p></div>'''),
 ("5 signs you can check tonight", f'''<p>Your legs are often one of the first places it shows. Take your socks off and look.</p>
<ol class="num">{li(SIGNS)}</ol>
<div class="box warn"><p><b>Call 911</b> if you have chest pain or pressure, or if a leg suddenly goes cold, pale and numb.</p><p><b>See a doctor this week</b> about a sore that hasn't healed in 2 weeks, or foot pain that wakes you up.</p></div>
<h3>The test to ask for</h3><p>These signs can have other causes. A quick, painless test can tell you. Say this to your doctor:</p>
<div class="box"><p><b>&ldquo;Would an ankle brachial index, an ABI, make sense for me?&rdquo;</b></p></div><p class="src">From the 2024 American Heart Association leg artery guideline.</p>'''),
 ("What to eat, and what to cut", f'''<img class="big" src="{R}r13.webp" alt="Salmon with broccoli and tomatoes" loading="lazy" width="600" height="400"><h3 style="margin-top:0">Eat more of these</h3><ul>{li(FOODS)}</ul>
<h3>Cut back on these</h3><ul class="less">{"".join(f"<li>{x}</li>" for x in LESS)}</ul>
<div class="box"><p><b>The easy way to build a plate:</b> half vegetables, a quarter protein, a quarter beans or whole grains, and a drizzle of olive oil.</p></div>
<p class="src">Taking warfarin? Talk to your doctor before you add a lot of leafy greens. Skip the nuts if you're allergic.</p><p class="src">Studies: olive oil and nuts, New England Journal of Medicine 2018. Beans, CMAJ 2014. The rest are listed in The Heart Disease Diet.</p>'''),
 ("Your 7 day starter plan", f'''<p>3 easy things a day. Tap a day to open it.</p>{"".join(day(i,d) for i,d in enumerate(DAYS))}
<h3>Make the day 1 dinner</h3><details><summary>Lemon garlic salmon</summary><div class="dd"><p><b>You need (serves 4)</b></p><ul><li>4 salmon fillets, about 6 oz each</li><li>1 large head of broccoli</li><li>2 cups cherry tomatoes</li><li>3 tbsp extra virgin olive oil</li><li>4 cloves garlic, grated</li><li>1 lemon</li></ul>
<p><b>Make it</b></p><ul><li>Heat the oven to 425&deg;F. Toss the broccoli and tomatoes in 2 tbsp of the oil and roast 10 minutes.</li><li>Mix the rest of the oil with the garlic and lemon zest. Brush it on the salmon.</li><li>Add the salmon to the pan and roast 10 to 12 minutes. Squeeze the lemon over everything.</li></ul></div></details>
<p class="src">Talk to your doctor before you start if you have any of the 5 signs, a heart problem or diabetes. If walking gives you chest pain, stop and call 911. Keep taking your medicine.</p>'''),
]
def lessons():
    n = len(L); out = []
    for i, (t, b) in enumerate(L):
        nxt = f'<button class="btn" type="button" data-go="{i+1}">Next: {L[i+1][0]}</button>' if i < n-1 else '<button class="btn" type="button" id="toQuiz">Take the 60 second quiz</button>'
        back = f'<button class="back" type="button" data-go="{i-1}">&larr; Back</button>' if i else ''
        out.append(f'<div class="les" data-l="{i}"{" hidden" if i else ""}><div class="lbar"><i style="width:{(i+1)/n*100:.0f}%"></i></div><p class="n">Part {i+1} of {n}</p><h2>{t}</h2>{b}<div class="lnav">{nxt}{back}</div></div>')
    return "".join(out) 
JS = '''  if(email && location.hash==="#quiz") $("quiz").hidden=false;   // the "take the quiz" link in the email and the PDF
  [].forEach.call(document.querySelectorAll("[data-go]"),function(b){ b.addEventListener("click",function(){ var k=b.getAttribute("data-go");
    [].forEach.call(document.querySelectorAll(".les"),function(x){ x.hidden=x.getAttribute("data-l")!==k; }); $("guide").scrollIntoView({block:"start"}); }); });
  $("toQuiz").addEventListener("click",function(){ $("quiz").hidden=false; $("quiz").scrollIntoView({behavior:"smooth",block:"start"}); });
'''
