# Builds the 5 short free-guide pages (guide/heart.html etc.) that the comment-keyword DMs link to.
# Run from the site folder:  python3 guide/build-guides.py
# Flow: email box -> PDF emailed + Open the PDF button right on the page -> 6-question quiz -> result + waitlist.
# The old long scrolling guides are kept as backups in guide/full/ (not linked, noindex).
import json, html

G = {
 "heart": dict(brand="Mark's Heart Disease", title="Protect Yourself From Heart Disease",
   sub="How plaque really starts, 5 signs you can check tonight, what to eat, and a 7 day starter plan.",
   pdf="/guides/protect-yourself-from-heart-disease.pdf", img="/guides/protect-yourself-from-heart-disease.jpg", wait="total", course="The Total Body Healing System",
   area="heart health",
   q=[
    ("How often do you eat fried food, fast food or processed meat?", ["Rarely", "1 or 2 times a week", "3 to 5 times a week", "Most days"],
     "Cook with olive oil and add a handful of nuts most days. In the PREDIMED trial this Mediterranean pattern cut major heart events by about 30%."),
    ("How many sugary drinks or sweets do you have in a day?", ["None", "1", "2", "3 or more"],
     "Cut the sugary drinks first. Added sugar is tied to higher heart disease deaths even in people who aren't overweight."),
    ("How much do you move on a normal day?", ["8,000+ steps", "5,000 to 8,000 steps", "2,000 to 5,000 steps", "Mostly sitting"],
     "Build up to 8,000 steps a day. Large step studies show heart risk keeps dropping as daily steps climb toward that range."),
    ("What's your blood pressure like?", ["Normal and checked recently", "I don't know", "A bit high", "High or on medication"],
     "Check your blood pressure at home this week and fill half your plate with vegetables and fruit. The DASH diet lowered blood pressure in about 2 weeks."),
    ("How are your sleep and stress?", ["Sleeping well and stress is manageable", "One of those is off", "Both are often off", "Running on empty"],
     "Protect 7 or more hours of sleep and build in one daily wind-down. Short sleep and chronic stress both push blood pressure up."),
    ("Do you smoke or vape?", ["Never", "Quit over a year ago", "Quit recently or now and then", "Daily"],
     "Quitting smoking is the single biggest win for your heart. Talk to your doctor about support, it doubles your chances."),
   ]),
 "gut": dict(brand="Mark's Gut Health", title="The Gut Reset",
   sub="The one-page guide to what modern food is doing to your gut bacteria, and how fast you can change it.",
   pdf="/guides/gut-health.pdf", img="/guides/gut-health.jpg", wait="gut", course="The Gut Health Protocol",
   area="gut health",
   q=[
    ("How often do you feel bloated or gassy?", ["Rarely", "Sometimes", "Most weeks", "Almost every day"],
     "Slow your meals down and keep a 7-day food and symptom note. Patterns usually show up within a week."),
    ("How regular are your bowel movements?", ["Regular", "Sometimes off", "Often constipated or loose", "Off most of the time"],
     "Add fiber slowly with plenty of water. Going too fast is what makes most people quit."),
    ("How many different plant foods do you eat in a week?", ["30 or more", "15 to 30", "5 to 15", "Under 5"],
     "Aim for 30 different plants a week. People who hit that number had more diverse gut bacteria in the American Gut Project."),
    ("How much of your food is packaged or ultra-processed?", ["Very little", "Some meals", "Most days", "Most of what I eat"],
     "Swap one packaged meal a day for real food. Ultra-processed diets are linked to a less diverse gut."),
    ("How many antibiotic courses have you had in the last 2 years?", ["None", "1", "2 or 3", "4 or more"],
     "Add a fermented food every day like yogurt, kefir or sauerkraut. A Stanford trial found it raised gut diversity in 10 weeks."),
    ("How stressed are you most days?", ["Low", "Some", "High", "Constant"],
     "Take a 10-minute walk after meals and try slow breathing before you eat. Your gut and brain talk all day long."),
   ]),
 "diabetes": dict(brand="Mark's Diabetes", title="Type 2 Diabetes Can Go Into Remission",
   sub="The one-page guide to the blood sugar research most people never hear about.",
   pdf="/guides/diabetes.pdf", img="/guides/diabetes.jpg", wait="sugar", course="The Diabetes Protocol",
   area="blood sugar",
   q=[
    ("What did your last blood sugar or A1c test show?", ["Normal", "I don't know", "Prediabetes range", "Type 2 diabetes"],
     "Get your A1c checked if it's been over a year. Knowing your number is the starting line."),
    ("How many sugary drinks or sweets do you have in a day?", ["None", "1", "2", "3 or more"],
     "Cut the sugary drinks first. Liquid sugar hits your blood sugar faster than anything else."),
    ("How often are bread, pasta or rice the main part of your meal?", ["Rarely", "Some meals", "Most meals", "Every meal"],
     "Eat your protein and vegetables first and your carbs last. That order alone flattens the blood sugar spike."),
    ("Do you move after you eat?", ["I walk after most meals", "Sometimes", "Rarely", "Mostly sitting"],
     "Take a 10 to 15 minute walk after your biggest meal. Your muscles pull sugar out of your blood as you move."),
    ("How much extra weight do you carry around your middle?", ["Not really", "A little", "Noticeable", "Most of my extra weight"],
     "Losing belly fat is the key lever. In the DiRECT trial most people who lost about 30 pounds put their type 2 diabetes into remission."),
    ("How do you usually sleep?", ["7 to 9 hours, well", "6 to 7 hours", "5 to 6 hours", "Under 5 or broken"],
     "Protect 7 or more hours of sleep. Even a few short nights make your body more resistant to insulin."),
   ]),
 "weight-loss": dict(brand="Mark's GLP 1 Weight Loss", title="Why the Weight Keeps Coming Back",
   sub="The one-page guide to cravings, metabolism and keeping the weight off, on the shots or off them.",
   pdf="/guides/weight-loss.pdf", img="/guides/weight-loss.jpg", wait="glp1", course="The GLP-1 Protocol",
   area="weight",
   q=[
    ("How many times have you lost weight and gained it back?", ["Never", "Once", "2 or 3 times", "More times than I can count"],
     "Stop crash dieting. Slower loss with high protein keeps the muscle that keeps your metabolism up."),
    ("Do you get protein at every meal?", ["Every meal", "Most meals", "Some meals", "Rarely"],
     "Build every meal around 25 to 30 grams of protein. It keeps you full and protects your muscle."),
    ("How often do you do strength training?", ["2 or more times a week", "Once a week", "Rarely", "Never"],
     "Lift something 2 times a week, even just bodyweight. It's the best defense against losing muscle while you lose weight."),
    ("How often do evening cravings get you?", ["Rarely", "Sometimes", "Most nights", "Every night"],
     "Eat a high-protein dinner and close the kitchen 3 hours before bed. Cravings drop when you're actually full."),
    ("Where are you with GLP-1 shots like Ozempic or Wegovy?", ["Not interested", "Thinking about it", "On them now", "Coming off them"],
     "If you're on the shots or coming off them, protein and strength training matter even more. Most people regain the weight when they stop without a plan."),
    ("How much of your food is packaged snacks or fast food?", ["Very little", "Some", "Most days", "Most of what I eat"],
     "Swap one packaged snack a day for real food. In an NIH study people ate about 500 more calories a day on ultra-processed food."),
   ]),
 "cancer": dict(brand="Mark's Cancer", title="4 in 10 Cancers Are Linked to Things We Can Change",
   sub="The one-page guide to what the research shows about food, movement, weight and cancer risk.",
   pdf="/guides/cancer.pdf", img="/guides/cancer.jpg", book="cancer", wait="total", course="The Total Body Healing System",
   area="cancer risk",
   q=[
    ("How much do you exercise in a week?", ["150+ minutes", "60 to 150 minutes", "Under 60 minutes", "Almost none"],
     "Build up to 150 minutes of movement a week. Regular exercise is linked to lower risk of 13 different cancers."),
    ("How often do you eat processed meat like bacon, deli meat or hot dogs?", ["Rarely", "Once a week", "Several times a week", "Daily"],
     "Cut processed meat down to rare. The World Health Organization lists it as a known cause of colorectal cancer."),
    ("How many alcoholic drinks do you have in a week?", ["None", "1 to 3", "4 to 10", "More than 10"],
     "Drink less, or not at all. Alcohol is linked to at least 7 types of cancer, and risk rises with every drink."),
    ("How would you describe your weight?", ["Healthy", "A little over", "Noticeably over", "A lot over"],
     "Even modest weight loss helps. Excess body fat is linked to 13 types of cancer."),
    ("Do you smoke or vape?", ["Never", "Quit over a year ago", "Quit recently or now and then", "Daily"],
     "Quitting smoking is the biggest cancer-prevention step there is. Talk to your doctor about support."),
    ("Are your cancer screenings up to date?", ["Yes, all of them", "Mostly", "Not sure", "I'm behind"],
     "Ask your doctor which screenings you're due for and book them. Catching things early changes everything."),
   ]),
 "kidney": dict(brand="Mark's Kidney Health", title='The Silent Kidney Crisis',
   sub='The one-page guide to what quietly wears your kidneys down, and what actually protects them.',
   pdf='/guides/kidney.pdf', img='/guides/kidney.jpg', wait='total', course='The Total Body Healing System',
   area='kidney health',
   q=[
    ('How many sodas or sweetened drinks do you have in a day?', ['None', '1', '2', '3 or more'],
     'Swap soda and sweetened drinks for water, unsweetened tea or coffee. 2 or more colas a day was linked to about 2.3 times the odds of kidney disease.'),
    ('How often do you eat packaged, fast or ultra-processed food?', ['Rarely', '1 or 2 times a week', '3 to 5 times a week', 'Most days'],
     'Cook from whole foods more often. Swapping just 1 serving a day of ultra-processed food was linked to 6% lower kidney disease risk.'),
    ('How often do you take ibuprofen, naproxen or similar painkillers?', ['Rarely or never', 'A few times a month', 'Most weeks', 'Almost every day'],
     "Don't take anti-inflammatory painkillers every day without talking to your doctor. Heavy use was linked to faster kidney decline."),
    ('Do you have diabetes, high blood pressure or kidney disease in your family?', ['None of these', "I'm not sure", 'One of these', 'Two or more'],
     "Ask your doctor for the 2 simple kidney checks: a blood test (eGFR) and a urine test (albumin). About 9 in 10 people with kidney disease don't know they have it."),
    ('How much do you usually sleep?', ['7 to 8 hours', 'About 6 hours', '5 hours or less', "It's all over the place"],
     'Protect 7 to 8 hours of sleep. Sleeping 5 hours or less was linked to 79% higher odds of rapid kidney decline.'),
    ('Do you smoke or vape?', ['Never', 'Quit over a year ago', 'Quit recently or now and then', 'Daily'],
     'Quitting smoking protects your kidneys too. Current smokers had about 91% higher risk of kidney failure. Talk to your doctor about support.'),
   ]),
}

TPL = r"""<!doctype html>
<html lang="en" class="mx-bare">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__ · Free Guide · Mark Talks Health</title>
<meta name="description" content="__SUB__">
<meta property="og:title" content="__TITLE__ · Free guide">
<meta property="og:description" content="__SUB__">
<meta property="og:image" content="https://marktalkshealth.com/media/site/mark-teal-2.jpg">
<meta property="og:url" content="https://marktalkshealth.com/guide/__SLUG__">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b2724">
<link rel="canonical" href="https://marktalkshealth.com/guide/__SLUG__">
<link rel="icon" href="/assets/app-icon-192.png">
<link rel="apple-touch-icon" href="/assets/app-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script src="/assets/vendor/supabase-2.118.0.js"></script>
<script src="/assets/mth.js?v=202612021000"></script>
<style>
:root{--bg:#f7f1e7;--bg2:#efe5d6;--card:#fffcf7;--ink:#2b2724;--muted:#6e6259;--faint:#a8998b;--line:#e7dccb;--terra:#c0623f;--terraD:#a8522f;--gold:#b8924a;--sage:#7a8f6e;--sageS:#e4eadf}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
h1,h2,h3,.serif{font-family:'Cormorant Garamond',Georgia,serif;font-style:normal;font-weight:700;letter-spacing:-.01em;font-variant-numeric:lining-nums}
.in{max-width:1120px;margin:0 auto;padding:0 24px}
.top{border-bottom:1px solid var(--line);background:rgba(247,241,231,.92)}
.top .in{display:flex;align-items:center;justify-content:space-between;height:62px}
.word{font-family:'Cormorant Garamond',Georgia,serif;font-size:24px;font-weight:700;color:var(--ink);text-decoration:none}
.word b{color:var(--terra);font-weight:700}
.top nav a{color:var(--muted);text-decoration:none;font-size:15px;font-weight:500;margin-left:22px}
.top nav a:hover{color:var(--ink)}
.hero{background:linear-gradient(160deg,var(--bg) 55%,#efdccb 100%);padding:44px 0 50px}
.hgrid{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:54px;align-items:center}
.kick{font-size:12px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--terra)}
h1{font-size:58px;line-height:1.02;margin:12px 0 16px}
.sub{font-size:19px;color:var(--muted);margin:0 0 18px;max-width:560px}
.ticks{list-style:none;padding:0;margin:0 0 24px;display:grid;gap:8px}
.ticks li{position:relative;padding-left:32px;font-size:16px}
.ticks li:before{content:"\2713";position:absolute;left:0;top:1px;width:22px;height:22px;border-radius:50%;background:var(--sageS);color:#4f6146;font-size:13px;font-weight:700;display:grid;place-items:center}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 22px;margin:0 0 18px;box-shadow:0 18px 40px -30px rgba(43,39,36,.35)}
.hero .card{max-width:520px;margin:0}
.shot{position:relative;justify-self:center}
.shot img{display:block;width:100%;max-width:400px;height:auto;border-radius:10px;border:1px solid var(--line);background:#fff;box-shadow:0 30px 60px -28px rgba(43,39,36,.55);transform:rotate(2.5deg)}
.shot .badge{position:absolute;left:-18px;bottom:34px;width:104px;height:104px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;text-align:center;font-weight:700;font-size:13px;line-height:1.2;letter-spacing:.06em;text-transform:uppercase;box-shadow:0 14px 28px -12px rgba(43,39,36,.6)}
.shot .badge b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:30px;letter-spacing:0;text-transform:none;line-height:1}
.by{display:flex;align-items:center;gap:10px;margin-top:18px;font-size:14px;color:var(--muted)}
.by img{width:42px;height:42px;border-radius:50%;object-fit:cover;object-position:center 25%;border:2px solid var(--gold)}
.by b{color:var(--ink)}
.steps{background:var(--card);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.steps .in{display:grid;grid-template-columns:repeat(3,1fr)}
.steps div{padding:20px 18px;text-align:center;border-left:1px solid var(--line);font-size:14.5px;color:var(--muted)}
.steps div:first-child{border-left:0}
.steps b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;color:var(--ink);line-height:1.2}
.wrap{max-width:720px;margin:0 auto;padding:36px 20px 10px}
.step{display:inline-block;background:var(--ink);color:#fff;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:4px 11px;margin-bottom:10px}
h2{font-size:30px;line-height:1.1;margin:0 0 6px}
p.lead{margin:0 0 14px;color:var(--muted);font-size:16px}
form.em{display:grid;gap:10px}
input[type=email]{width:100%;font:inherit;font-size:17px;padding:15px 16px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--ink)}
input[type=email]:focus{outline:none;border-color:var(--terra)}
.btn{display:block;width:100%;text-align:center;border:0;border-radius:999px;background:var(--terra);color:#fff;font:700 17px Inter,sans-serif;padding:16px 22px;cursor:pointer;text-decoration:none}
.btn:hover{background:var(--terraD)}
.btn:disabled{opacity:.6;cursor:default}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.btn.dark{background:var(--ink)}
.fine{font-size:12.5px;color:var(--faint);text-align:center;margin:8px 0 0}
.err{color:var(--terraD);font-size:14px;margin:4px 0 0;display:none}
.ok{background:var(--sageS);border-radius:14px;padding:12px 14px;font-size:15px;margin:0 0 12px}
.ok b{color:#4f6146}
.pg{display:block}.pg img{display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--line);background:#fff;box-shadow:0 10px 26px -14px rgba(43,39,36,.45)}
.locked{opacity:.5;pointer-events:none;filter:grayscale(.3)}
.prog{height:6px;background:var(--bg2);border-radius:99px;overflow:hidden;margin:2px 0 14px}
.prog i{display:block;height:100%;width:0;background:var(--terra);transition:width .25s}
.qn{font-size:13px;color:var(--faint);font-weight:600;margin-bottom:4px}
.qt{font-size:21px;font-weight:600;line-height:1.3;margin:0 0 14px}
.opts{display:grid;gap:9px}
.opt{text-align:left;font:inherit;font-size:16px;background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:14px 16px;cursor:pointer;color:var(--ink)}
.opt:hover,.opt.on{border-color:var(--terra);background:#fdf3ee}
.back{background:none;border:0;color:var(--muted);font:600 14px Inter,sans-serif;margin-top:12px;cursor:pointer;padding:4px 0}
.score{text-align:center;margin:4px 0 10px}
.score b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:72px;line-height:1;color:var(--terra)}
.score span{font-size:14px;color:var(--muted)}
.meter{height:10px;background:var(--bg2);border-radius:99px;overflow:hidden;margin:8px 0 16px}
.meter i{display:block;height:100%;border-radius:99px}
.band{font-size:24px;font-weight:700;text-align:center;margin:0 0 4px;font-family:'Cormorant Garamond',Georgia,serif}
.tips{counter-reset:t;list-style:none;padding:0;margin:14px 0 18px}
.tips li{counter-increment:t;position:relative;padding:0 0 0 40px;margin:0 0 14px;font-size:16px}
.tips li:before{content:counter(t);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:14px;display:grid;place-items:center}
.next{padding:8px 0 46px}
.next .in{max-width:980px}
.next h2{text-align:center;font-size:36px;margin:6px 0 22px}
.next .kick{text-align:center}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.offer{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 22px;display:flex;flex-direction:column;box-shadow:0 18px 40px -30px rgba(43,39,36,.35)}
.offer .ohead{display:grid;grid-template-columns:104px 1fr;gap:18px;align-items:center;margin-bottom:14px}
.offer img.cv{width:104px;border-radius:3px 7px 7px 3px;box-shadow:0 14px 26px -12px rgba(43,39,36,.55)}
.offer .ph{width:104px;height:104px;border-radius:50%;object-fit:cover;object-position:center 22%;border:3px solid var(--gold)}
.offer h3{font-size:26px;line-height:1.1;margin:4px 0 0}
.offer p{font-size:15px;color:var(--muted);margin:0 0 16px;flex:1}
.offer .price{font-weight:700;color:var(--ink)}
.offer .price s{color:var(--faint);font-weight:500;margin-right:6px}
.mini{display:grid;grid-template-columns:72px 1fr;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px;margin:0 0 12px;text-align:left}
.mini img{width:72px;border-radius:2px 5px 5px 2px;box-shadow:0 10px 20px -10px rgba(43,39,36,.5)}
.mini b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:21px;line-height:1.1}
.mini span{display:block;font-size:14px;color:var(--muted);margin:3px 0 8px}
.mini a{color:var(--terra);font-weight:700;font-size:15px;text-decoration:none}
.cta{background:var(--bg2);border-radius:16px;padding:18px;text-align:center;margin-top:6px}
.cta h3{font-size:24px;margin:2px 0 6px}
.cta p{font-size:14.5px;color:var(--muted);margin:0 0 12px}
footer{max-width:720px;margin:0 auto;padding:0 18px 30px;font-size:12px;color:var(--faint);text-align:center;line-height:1.5}
footer a{color:var(--faint)}
@media(max-width:860px){
  .hero{padding:22px 0 30px}.hgrid{grid-template-columns:1fr;gap:26px}
  h1{font-size:38px}.sub{font-size:17px}
  .ticks{display:none}.shot img{max-width:230px;transform:rotate(-2deg)}.shot .badge{width:78px;height:78px;font-size:10px;left:-34px;bottom:14px}.shot .badge b{font-size:22px}
  .hero .card{max-width:none}
  .steps div{padding:14px 6px;font-size:12.5px}.steps b{font-size:17px}
  .two{grid-template-columns:1fr}.next h2{font-size:30px}
  .top nav a{margin-left:14px;font-size:14px}.in{padding:0 18px}
}
</style>
</head>
<body>
<header class="top"><div class="in"><a class="word" href="/">Mark Talks <b>Health</b></a><nav><a href="/free">Free guides</a><a href="/cookbooks/">Cookbooks</a></nav></div></header>

<section class="hero"><div class="in hgrid">
  <div>
    <div class="kick">Free guide · __BRAND__</div>
    <h1>__TITLE__</h1>
    <p class="sub">__SUB__</p>
    <ul class="ticks"><li>The one-page guide, opened right here and emailed to you</li><li>A 60 second __AREA__ quiz with your score out of 100</li><li>The 3 changes that matter most for you</li></ul>
    <div class="card" id="get">
      <div id="formBox">
        <h2>Where should I send it?</h2>
        <p class="lead">Pop your email in and the guide opens right here. I'll email you a copy too.</p>
        <form class="em" id="emForm" novalidate>
          <input type="email" id="em" placeholder="Your email address" autocomplete="email" inputmode="email" required>
          <button class="btn" type="submit" id="emBtn">Send me the free guide</button>
          <p class="err" id="emErr">Please enter a valid email address.</p>
        </form>
        <p class="fine">Free. No spam. Unsubscribe anytime.</p>
      </div>
      <div id="sentBox" hidden>
        <div class="ok" style="margin:0 0 12px"><b>&#10003; Sent.</b> It's on its way to <b id="emShow"></b>.</div>
        <a class="btn" href="#guide">Read the guide now</a>
      </div>
    </div>
    <div class="by"><img src="/media/site/mark-teal-2.jpg" alt="Mark"><div><b>Mark</b> · natural healing meets modern science</div></div>
  </div>
  <div class="shot"><img src="__IMG__" alt="Page 1 of the free guide" width="700" height="906"><div class="badge"><span><b>Free</b>1 page guide</span></div></div>
</div></section>

<section class="steps"><div class="in"><div><b>1. Get the guide</b>Free, on this page</div><div><b>2. Take the quiz</b>60 seconds, 6 questions</div><div><b>3. Get your plan</b>Your 3 changes to start with</div></div></section>

<div class="wrap">
  <div class="card" id="guide" hidden>
    <div class="step">Your guide</div>
    <div id="doneBox">
      <h2>__TITLE__</h2>
      <p class="lead">Tap the page to zoom in.</p>
      <a class="pg" href="__PAGE__" target="_blank" rel="noopener"><img id="pgImg" data-src="__PAGE__" alt="__TITLE__, the full one-page guide" width="1445" height="1870"></a>
      <a class="btn ghost" style="margin-top:14px" href="__PDF__" target="_blank" rel="noopener">Download the PDF</a>
    </div>
  </div>

  <div class="card locked" id="quiz">
    <div class="step">The quiz</div>
    <div id="qBox">
      <h2>Your 60 second __AREA__ quiz</h2>
      <p class="lead">6 quick questions. See where you stand and the 3 changes to start with.</p>
      <button class="btn ghost" type="button" id="qStart">Start the quiz</button>
      <p class="fine" id="qLock">Enter your email above to unlock the quiz.</p>
    </div>
  </div>
</div>

<section class="next"><div class="in">
  <div class="kick">Go further</div>
  <h2>Put it into practice</h2>
  <div class="two">
__BOOK__
    <div class="offer">
      <div class="ohead"><img class="ph" src="/media/site/mark-teal-2.jpg" alt="Mark" width="104" height="104"><div><div class="kick">The full course · coming soon</div><h3>__COURSEH__</h3></div></div>
      <p>I'm filming the full course right now: the step by step video lessons plus your personal healing app, built around your own symptoms. Join the waitlist and you'll hear first.</p>
      <div id="w2Box"><button type="button" class="btn dark" id="wBtn2">Join the course waitlist</button></div>
    </div>
  </div>
</div></section>
<footer>For education only, not medical advice. I'm a health educator, not a doctor. Talk to your healthcare provider before changing your diet, exercise or medication.<br>&copy; <span id="y"></span> Mark Talks Health &middot; <a href="/privacy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a></footer>
<script>
(function(){
  var SLUG="__SLUG__", WAIT="__WAIT__", COURSE=__COURSE__, AREA=__AREAJ__, BOOK=__BOOKJ__, Q=__Q__;
  var KEY="mth_guide_email";
  document.getElementById("y").textContent=new Date().getFullYear();
  var $=function(id){return document.getElementById(id);};
  function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
  var email=null; try{ email=localStorage.getItem(KEY); }catch(e){}

  function unlock(em){
    email=em; try{ localStorage.setItem(KEY,em); }catch(e){}
    $("emShow").textContent=em; $("formBox").hidden=true; $("sentBox").hidden=false; $("guide").hidden=false; var ql=$("qLock"); if(ql) ql.hidden=true;
    var pg=$("pgImg"); if(pg && !pg.getAttribute("src")) pg.src=pg.getAttribute("data-src");   // the guide itself, right on the page (PDFs don't open inside Instagram on many phones)
    $("quiz").classList.remove("locked");
  }
  if(email){ unlock(email); if(location.hash==="#quiz") setTimeout(function(){ $("quiz").scrollIntoView({behavior:"smooth"}); },200); }

  $("emForm").addEventListener("submit", async function(ev){
    ev.preventDefault();
    var em=$("em").value.trim().toLowerCase(), b=$("emBtn");
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){ $("emErr").style.display="block"; return; }
    $("emErr").style.display="none"; b.disabled=true; b.textContent="Sending…";
    var r={};
    try{ await MTH.ready; r=await MTH.fn("mth-guide",{ action:"send", guide:SLUG, email:em, anon:MTH.anon, utm:MTH.utm?MTH.utm():null }); }catch(e){ r={error:"net"}; }
    if(r && r.ok){ unlock(em); try{ MTH.track && MTH.track("guide_signup"); }catch(e){} setTimeout(function(){ $("guide").scrollIntoView({behavior:"smooth",block:"start"}); },300); }
    else { b.disabled=false; b.textContent="Send me the free guide"; $("emErr").textContent=r&&r.error==="bad_email"?"Please enter a valid email address.":"Something went wrong. Please try again."; $("emErr").style.display="block"; }
  });

  async function joinWait(w,label){
    if(!email){ $("get").scrollIntoView({behavior:"smooth",block:"center"}); try{ $("em").focus({preventScroll:true}); }catch(e){} return; }
    w.disabled=true; w.textContent="Adding you…";
    try{ await MTH.ready; var res=await MTH.sb.rpc("mth_waitlist",{ p_email:email, p_product:WAIT, p_anon:MTH.anon }); if(res&&res.error) throw res.error;
      var ok='<div class="ok" style="margin:0"><b>&#10003; You\'re on the list.</b> I\'ll email you the moment it opens.</div>';
      ["wBtn","wBtn2"].forEach(function(id){ var x=$(id); if(x) x.outerHTML=ok; });
    }catch(e){ w.disabled=false; w.textContent=label; }
  }
  $("wBtn2").addEventListener("click", function(){ joinWait($("wBtn2"),"Join the course waitlist"); });

  var A=[], i=0;
  $("qStart").addEventListener("click", function(){ i=0; A=[]; ask(); });
  function ask(){
    var q=Q[i];
    $("qBox").innerHTML='<div class="prog"><i style="width:'+(i/Q.length*100)+'%"></i></div><div class="qn">Question '+(i+1)+' of '+Q.length+'</div><p class="qt">'+esc(q.q)+'</p><div class="opts">'+
      q.o.map(function(t,k){ return '<button type="button" class="opt'+(A[i]===k?' on':'')+'" data-k="'+k+'">'+esc(t)+'</button>'; }).join("")+'</div>'+
      (i>0?'<button type="button" class="back">&larr; Back</button>':'');
    [].forEach.call($("qBox").querySelectorAll(".opt"),function(btn){ btn.addEventListener("click",function(){ A[i]=+btn.getAttribute("data-k"); btn.classList.add("on"); setTimeout(function(){ i++; if(i<Q.length) ask(); else result(); },180); }); });
    var bk=$("qBox").querySelector(".back"); if(bk) bk.addEventListener("click",function(){ i--; ask(); });
  }
  function result(){
    var tot=A.reduce(function(s,v){return s+v;},0), max=Q.length*3, pct=Math.round(tot/max*100);
    var band=pct<34?"low":pct<67?"moderate":"high";
    var label={low:"Low concern",moderate:"Some room to improve",high:"Time to make changes"}[band];
    var col={low:"#7a8f6e",moderate:"#b8924a",high:"#c0623f"}[band];
    var msg={low:"You're doing a lot right. Keep these habits strong.",moderate:"A few habits are working against your "+AREA+". These 3 changes will make the biggest difference.",high:"Several habits are working against your "+AREA+". The good news: these 3 changes move the needle fastest."}[band];
    var order=Q.map(function(q,k){return {k:k,v:A[k]};}).sort(function(a,b){return b.v-a.v||a.k-b.k;}).slice(0,3);
    $("qBox").innerHTML='<div class="score"><b>'+pct+'</b><span>out of 100 · higher means more risk factors</span></div>'+
      '<div class="meter"><i style="width:'+Math.max(4,pct)+'%;background:'+col+'"></i></div>'+
      '<p class="band" style="color:'+col+'">'+label+'</p><p class="lead" style="text-align:center">'+esc(msg)+'</p>'+
      '<h2 style="font-size:22px;margin-top:18px">Your 3 changes to start with</h2><ol class="tips">'+order.map(function(o){return '<li>'+esc(Q[o.k].tip)+'</li>';}).join("")+'</ol>'+
      (BOOK?'<div class="mini"><img src="'+BOOK.cover+'" alt=""><div><b>'+esc(BOOK.title)+'</b><span>'+esc(BOOK.line)+'</span><a href="'+BOOK.url+'">'+esc(BOOK.cta)+' &rarr;</a></div></div>':'')+
      '<div class="cta"><div class="kick">Coming soon</div><h3>'+esc(COURSE)+'</h3><p>I\'m filming the full course right now: your personal healing app and the video course, built around plans like this. Join the waitlist and you\'ll hear first.</p><button type="button" class="btn" id="wBtn">Join the waitlist</button></div>'+
      '<p class="fine">An educational score based on your answers, not a medical diagnosis.</p>'+
      '<button type="button" class="back" id="again">Retake the quiz</button>';
    $("again").addEventListener("click",function(){ i=0; A=[]; ask(); });
    $("wBtn").addEventListener("click", function(){ joinWait($("wBtn"),"Join the waitlist"); });
    try{ MTH.ready.then(function(){ return MTH.fn("mth-guide",{ action:"quiz", guide:SLUG, email:email, score:pct, band:band, anon:MTH.anon, answers:Q.map(function(q,k){ return q.q+" "+q.o[A[k]]; }) }); }); }catch(e){}
    $("quiz").scrollIntoView({behavior:"smooth",block:"start"});
  }
})();
</script>
</body>
</html>
"""

# Dec 7 2026: every guide page ends with a cookbook + the course waitlist.
# OWN = topics whose own cookbook is finished. Every other topic shows the series card until its book is built: add it to OWN then.
ANTI = dict(url="/cookbooks/anti-cancer-diet", cover="/media/cookbooks/anti-cancer/cover.webp", title="The Anti-Cancer Diet",
  text="44 high-protein recipes built on the foods in this guide, a photo for every recipe and a 7-day meal plan.", price="$19", was="$29")
def _bk(sl, m, t): return dict(url="/cookbooks/" + sl, cover="/media/cookbooks/" + m + "/cover.webp", title=t,
  text="44 high-protein recipes built on the foods in this guide, a photo for every recipe and a 7-day meal plan.", price="$19", was="$29")
OWN = {"cancer": ANTI, "heart": _bk("heart-disease-diet", "heart", "The Heart Disease Diet"), "diabetes": _bk("diabetes-diet", "sugar", "The Diabetes Diet"),
       "gut": _bk("gut-healing-diet", "gut", "The Gut Healing Diet"), "weight-loss": _bk("glp1-high-protein-diet", "glp1", "The GLP-1 High-Protein Diet")}
SERIES = dict(url="/cookbooks/", cover="/media/cookbooks/anti-cancer/cover.webp", title="The Diet Cookbooks",
  text="High-protein healing cookbooks with a photo for every recipe and a real study behind every chapter. There's one for cancer, heart disease, diabetes, gut health and GLP-1 weight loss.", price="$19", was="$29")

def book_for(slug, g):
    b = dict(OWN.get(slug) or SERIES); own = slug in OWN
    b["text"] = b["text"].format(area=g["area"]); b["url"] += "?utm_source=guide&utm_medium=" + slug + "-guide"
    b["kick"] = "The cookbook" if own else "The cookbooks"; b["cta"] = ("See inside" if own else "See the cookbooks")
    return b

def book_card(b):
    return (f'    <div class="offer"><div class="ohead"><img class="cv" src="{b["cover"]}" alt="" width="104" height="131"><div><div class="kick">{b["kick"]}</div>'
            f'<h3>{html.escape(b["title"])}</h3></div></div><p>{html.escape(b["text"])}</p>'
            f'<a class="btn" href="{b["url"]}">{b["cta"]} &middot; <s style="opacity:.7;font-weight:500">{b["was"]}</s> {b["price"]}</a></div>')

# Dec 28 2026: Mark asked for a much simpler, bigger page (most viewers are 65+, on a phone). No top bar, no small label, no photo line,
# no tiny guide picture, no 3-step strip. Just the title, one line and the email box. The quiz shows once the email is in, and the
# cookbook + waitlist show in the quiz result. To move another topic to this look, add it to SIMPLE and give it a line.
SIMPLE = {"heart": "Protect Yourself From Heart Disease"}   # slug: the one big title
SIMPLE_CSS = """
/* simple look: bigger and calmer */
input[type=email].bad{border-color:#c0392b;background:#fdf0ee}
body{font-size:20px;line-height:1.5}
.hero{padding:64px 0 56px}.hgrid{display:block;max-width:680px;margin:0 auto}
h1{font-family:Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.03em;font-size:72px;line-height:1.05;margin:0 0 32px;text-align:center;text-wrap:balance}
.sub{font-size:25px;line-height:1.4;color:var(--ink);margin:0 auto 30px;text-align:center;max-width:600px}
.hero .card{max-width:none}.card{padding:32px 30px}
h2{font-size:40px;line-height:1.08;margin:0 0 14px}
p.lead{font-size:21px;line-height:1.45;color:var(--ink);margin:0 0 20px}
form.em{gap:14px}
input[type=email]{font-size:22px;padding:20px;border-width:2px;border-color:#cdbda6}
.btn{font-size:22px;padding:21px 20px}
.fine{font-size:17px;color:var(--muted);margin-top:14px}
.err{font-size:18px}.ok{font-size:20px;padding:16px 18px;overflow-wrap:anywhere}
.wrap{padding-top:28px}.step{display:none}
.prog{height:10px}.qn{font-size:18px;color:var(--muted)}.qt{font-size:28px;line-height:1.25}
.opts{gap:12px}.opt{font-size:21px;padding:19px 18px;border-width:2px}.back{font-size:19px;padding:10px 0}
.score b{font-size:96px}.score span{font-size:19px}.band{font-size:34px}
.tips li{font-size:20px;padding-left:48px;margin-bottom:20px}.tips li:before{width:34px;height:34px;font-size:18px}
.mini{grid-template-columns:96px 1fr;padding:18px}.mini img{width:96px}.mini b{font-size:27px}.mini span{font-size:18px}.mini a{font-size:20px}
.kick{font-size:15px;letter-spacing:.1em}.cta{padding:26px 20px}.cta h3{font-size:32px;line-height:1.1}.cta p{font-size:19px;color:var(--ink)}
footer{font-size:15px;color:var(--muted);padding-top:14px}footer a{color:var(--muted)}
.score b{font-variant-numeric:lining-nums;margin-bottom:8px}.band{line-height:1.1;margin:10px 0 12px}
#qBox h2{font-size:32px!important;margin:26px 0 16px!important}
.mini{display:block;text-align:center;padding:24px 20px}.mini img{width:170px;margin:0 auto 16px;display:block}.mini b{font-size:32px}.mini span{font-size:20px;color:var(--ink);margin:6px 0 16px}
.mini a{display:block;background:var(--terra);color:#fff;border-radius:999px;padding:20px;font-size:22px}.cta .btn{background:var(--ink)}
@media(max-width:860px){.hero{padding:34px 0 24px}h1{font-size:50px;margin-bottom:26px}.sub{font-size:23px;margin-bottom:24px}.card{padding:26px 20px}h2{font-size:36px}.qt{font-size:26px}}
@media(max-width:350px){h1{font-size:42px}}
"""

def simplify(t, line):
    def cut(a, b, new=""):
        nonlocal t
        i = t.index(a); j = t.index(b, i) + len(b); t = t[:i] + new + t[j:]
    cut('<header class="top">', '</header>\n')
    cut('    <div class="kick">Free guide ·', '</div>\n')
    cut('    <h1>', '</h1>\n', '    <h1>' + html.escape(line) + '</h1>\n')
    cut('    <p class="sub">', '</p>\n')
    cut('    <ul class="ticks">', '</ul>\n')
    cut('    <div class="by">', '</div></div>\n')
    cut('  <div class="shot">', '</span></div></div>\n')
    cut('<section class="steps">', '</section>\n')
    cut('<section class="next">', '</section>\n')
    cut('<footer>For education only', 'medication.<br>', '<footer>This is not medical advice.<br>')
    def sub(a, b):
        nonlocal t
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    sub("</style>", SIMPLE_CSS + "</style>")
    cut('        <h2>Where should I send it?</h2>', '</p>\n')
    cut('        <p class="fine">Free. No spam.', '</p>\n')
    assert t.count("Send me the free guide") == 2; t = t.replace("Send me the free guide", "Get your free guide")
    # empty or mistyped email: the box turns red, no extra line of text
    sub('$("emErr").style.display="block"; return; }', '$("em").classList.add("bad"); $("em").focus(); return; }\n    $("em").classList.remove("bad");')
    sub("family=Inter:wght@400;500;600;700&display=swap", "family=Inter:wght@400;500;600;700;800&display=swap")
    sub('<div class="card locked" id="quiz">', '<div class="card locked" id="quiz" hidden>')
    sub('$("quiz").classList.remove("locked");', '$("quiz").classList.remove("locked"); $("quiz").hidden=false;')
    sub('<button class="btn ghost" type="button" id="qStart">', '<button class="btn" type="button" id="qStart">')
    sub('Tap the page to zoom in.', 'Tap the page to make it bigger.')
    sub('  $("wBtn2").addEventListener("click", function(){ joinWait($("wBtn2"),"Join the course waitlist"); });\n', '')
    return t

for slug, g in G.items():
    qs = [dict(q=q, o=o, tip=t) for q, o, t in g["q"]]
    bk = book_for(slug, g)
    h = simplify(TPL, SIMPLE[slug]) if slug in SIMPLE else TPL
    rep = {"__AREAJ__": json.dumps(g["area"]), "__TITLE__": html.escape(g["title"]), "__SUB__": html.escape(g["sub"]), "__SLUG__": slug, "__IMG__": g["img"],
           "__BRAND__": html.escape(g["brand"]), "__PDF__": g["pdf"], "__PAGE__": g["pdf"].replace(".pdf", "-page.jpg"), "__AREA__": html.escape(g["area"]), "__WAIT__": g["wait"],
           "__COURSE__": json.dumps(g["course"]), "__COURSEH__": html.escape(g["course"]), "__Q__": json.dumps(qs, ensure_ascii=False), "__BOOK__": book_card(bk),
           "__BOOKJ__": json.dumps(dict(cover=bk["cover"], title=bk["title"], url=bk["url"], cta=bk["cta"] + " · " + bk["price"], line="High-protein recipes, a photo for every one."))}
    for k, v in rep.items():
        h = h.replace(k, v)
    open(f"guide/{slug}.html", "w").write(h)
    print("built", slug)


# ---- Dec 7 2026: the front door, marktalkshealth.com/free. One short link Mark can paste anywhere (e.g. under videos on his
# personal Facebook, where the comment keywords can't work). People pick their topic and land on that topic's guide page.
ORDER = ["heart", "diabetes", "gut", "weight-loss", "cancer", "kidney"]
NAME = {"heart": "Heart", "diabetes": "Blood sugar", "gut": "Gut health", "weight-loss": "Weight loss", "cancer": "Cancer", "kidney": "Kidneys"}
cards = "".join(
    f'<a class="pick" href="/guide/{k}?utm_source=free"><img src="{G[k]["img"]}" alt="" width="700" height="906" loading="lazy"><div><div class="kick">{NAME[k]}</div>'
    f'<h3>{html.escape(G[k]["title"])}</h3><p>{html.escape(G[k]["sub"])}</p><span>Get the free guide &rarr;</span></div></a>' for k in ORDER)
css = TPL[TPL.index("<style>"):TPL.index("</style>")]
FREE = f"""<!doctype html>
<html lang="en" class="mx-bare">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Free Guides · Mark Talks Health</title>
<meta name="description" content="Pick your free one-page guide: heart, blood sugar, gut health, weight loss, cancer or kidneys. Each comes with a 60 second quiz and your 3 changes to start with.">
<meta property="og:title" content="Free guides · Mark Talks Health">
<meta property="og:description" content="Pick your free one-page guide and take the 60 second quiz.">
<meta property="og:image" content="https://marktalkshealth.com/media/site/mark-teal-2.jpg">
<meta property="og:url" content="https://marktalkshealth.com/free">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b2724">
<link rel="canonical" href="https://marktalkshealth.com/free">
<link rel="icon" href="/assets/app-icon-192.png">
<link rel="apple-touch-icon" href="/assets/app-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script src="/assets/vendor/supabase-2.118.0.js"></script>
<script src="/assets/mth.js?v=202612021000"></script>
{css}
.fhero{{text-align:center;padding:44px 0 30px}}
.fhero h1{{margin:10px auto 12px;max-width:820px}}
.fhero .sub{{margin:0 auto;max-width:640px}}
.fhero .by{{justify-content:center}}
.picks{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding-bottom:34px}}
.pick{{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:20px 18px;text-decoration:none;color:var(--ink);box-shadow:0 18px 40px -30px rgba(43,39,36,.35);transition:transform .15s,border-color .15s}}
.pick:hover{{transform:translateY(-3px);border-color:var(--terra)}}
.pick img{{width:96px;height:auto;border-radius:6px;border:1px solid var(--line);background:#fff;box-shadow:0 10px 22px -12px rgba(43,39,36,.5);transform:rotate(-2deg)}}
.pick h3{{font-size:23px;line-height:1.08;margin:5px 0 6px}}
.pick p{{font-size:13.5px;color:var(--muted);margin:0 0 8px;line-height:1.45}}
.pick span{{color:var(--terra);font-weight:700;font-size:15px}}
@media(max-width:1000px){{.picks{{grid-template-columns:1fr 1fr}}}}
@media(max-width:860px){{.fhero{{padding:26px 0 20px}}.picks{{grid-template-columns:1fr;gap:12px}}.pick{{grid-template-columns:80px 1fr;padding:16px 14px}}.pick img{{width:80px}}.pick p{{display:none}}}}
</style>
</head>
<body>
<header class="top"><div class="in"><a class="word" href="/">Mark Talks <b>Health</b></a><nav><a href="/cookbooks/">Cookbooks</a><a href="/assessment">Healing quiz</a></nav></div></header>
<section class="in fhero">
  <div class="kick">Free guides · Mark Talks Health</div>
  <h1>Which one do you want help with?</h1>
  <p class="sub">Pick your topic. You get the one-page guide, a 60 second quiz, and the 3 changes that matter most for you.</p>
  <div class="by"><img src="/media/site/mark-teal-2.jpg" alt="Mark"><div><b>Mark</b> · natural healing meets modern science</div></div>
</section>
<section class="in picks">{cards}</section>
<section class="next"><div class="in">
  <div class="kick">More from Mark</div>
  <h2>Want the recipes?</h2>
  <div class="two">
{book_card(dict(ANTI, url=ANTI["url"] + "?utm_source=free", kick="The cookbook", cta="See inside", text="44 high-protein recipes built on the foods cancer research keeps pointing to, a photo for every recipe and a 7-day meal plan."))}
    <div class="offer"><div class="ohead"><img class="ph" src="/media/site/mark-teal-2.jpg" alt="Mark" width="104" height="104"><div><div class="kick">Free · 4 minutes</div><h3>The Healing Assessment</h3></div></div>
      <p>Not sure where to start? 20 questions about your food, sleep, stress and surroundings. You get your Healing Score and what's most likely holding your healing back.</p>
      <a class="btn dark" href="/assessment?utm_source=free">Take the free assessment</a></div>
  </div>
</div></section>
<footer>For education only, not medical advice. I'm a health educator, not a doctor. Talk to your healthcare provider before changing your diet, exercise or medication.<br>&copy; 2026 Mark Talks Health &middot; <a href="/privacy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a></footer>
<script>try{{ MTH.ready.then(function(){{ MTH.track && MTH.track("free_page"); }}); }}catch(e){{}}</script>
</body>
</html>
"""
open("free.html", "w").write(FREE)
print("built free")

# ---- Dec 28 2026: PREVIEW of the free heart mini course at /guide/heart-new (not linked, noindex). Nothing typed there is sent or saved.
# When Mark approves it, set MINI_LIVE = True and it becomes guide/heart.html with the real email box.
import mini_heart as M
MINI_LIVE = True   # Dec 28 2026: Mark said go. The emailed PDF is made by guide/build_heart_pdf.py
def mini(live):
    h = open("guide/heart.html").read()
    def sub(a, b):
        nonlocal h
        assert h.count(a) == 1, a
        h = h.replace(a, b)
    def cut(a, b, new=""):
        nonlocal h
        i = h.index(a); j = h.index(b, i) + len(b); h = h[:i] + new + h[j:]
    sub("</style>", M.CSS + "</style>")
    cut('    <div id="doneBox">', 'Download the PDF</a>\n    </div>\n', '    <div id="doneBox">' + M.lessons() + '</div>\n')
    sub('$("quiz").hidden=false;', '')
    sub('  var A=[], i=0;\n', M.JS + '  var A=[], i=0;\n')
    sub("44 recipes" if "44 recipes" in h else "High-protein recipes, a photo for every one.", "All the recipes from your 7 day plan, plus 37 more. 44 in total, with a photo of every one.")
    if not live:
        sub('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">')
        sub('var email=null; try{ email=localStorage.getItem(KEY); }catch(e){}', 'var email=null;   // preview: always starts fresh')
        sub('email=em; try{ localStorage.setItem(KEY,em); }catch(e){}', 'email=em;')
        sub('r=await MTH.fn("mth-guide",{ action:"send", guide:SLUG, email:em, anon:MTH.anon, utm:MTH.utm?MTH.utm():null });', 'r={ok:true}; /* preview: nothing is sent */')
        sub('try{ MTH.track && MTH.track("guide_signup"); }catch(e){}', '')
        sub('var res=await MTH.sb.rpc("mth_waitlist",{ p_email:email, p_product:WAIT, p_anon:MTH.anon }); if(res&&res.error) throw res.error;', '')
        i = h.index('    try{ MTH.ready.then(function(){ return MTH.fn("mth-guide",{ action:"quiz"'); j = h.index("\n", i); h = h[:i] + h[j+1:]
        sub('<b>&#10003; Sent.</b> It\'s on its way to <b id="emShow"></b>.', '<b>&#10003; You\'re in.</b> <span id="emShow" hidden></span>(Preview: no email was sent.)')
    open("guide/heart.html" if live else "guide/heart-new.html", "w").write(h)
    print("built mini", "LIVE" if live else "preview")
mini(MINI_LIVE)
