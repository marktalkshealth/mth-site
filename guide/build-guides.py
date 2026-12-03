# Builds the 5 short free-guide pages (guide/heart.html etc.) that the comment-keyword DMs link to.
# Run from the site folder:  python3 guide/build-guides.py
# Flow: email box -> PDF emailed + Open the PDF button right on the page -> 6-question quiz -> result + waitlist.
# The old long scrolling guides are kept as backups in guide/full/ (not linked, noindex).
import json, html

G = {
 "heart": dict(brand="Mark's Heart Disease", title="What Really Drives Heart Disease",
   sub="The one-page guide to the research the food industry buried, and what actually protects your heart.",
   pdf="/guides/heart-disease.pdf", img="/guides/heart-disease.jpg", wait="total", course="The Total Body Healing System",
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
 "kidney": dict(brand="Mark's Kidney Health", title="1 in 7 Adults Has Kidney Disease and Most Don't Know It",
   sub="The one-page guide to what the research shows about food, movement and protecting your kidneys.",
   pdf="/guides/kidney.pdf", img="/guides/kidney.jpg", wait="total", course="The Total Body Healing System",
   area="kidney health",
   q=[
    ("When were your kidneys last checked with a blood or urine test?", ["In the last year and normal", "Never, or I don't know", "I was told my numbers are a bit off", "I've been told I have kidney disease"],
     "Ask your doctor for an eGFR blood test and a urine albumin test. About 9 in 10 people with kidney disease don't know they have it."),
    ("How many sugary drinks like soda or sweetened juice do you have in a day?", ["None", "1", "2", "3 or more"],
     "Swap sugary drinks for water. A soda-heavy drinking pattern was linked to 61% higher odds of kidney disease."),
    ("How much of your food is packaged or ultra-processed?", ["Very little", "Some meals", "Most days", "Most of what I eat"],
     "Swap one packaged meal a day for real food. The biggest ultra-processed food eaters had 24% higher kidney disease risk over 24 years."),
    ("How often do you eat salty food like chips, deli meat, canned soup or fast food?", ["Rarely", "A few times a week", "Most days", "Every day"],
     "Cut back on salty packaged food and fill half your plate with vegetables and fruit. People who ate least like the DASH diet were 16% more likely to get kidney disease."),
    ("How often do you go for a walk?", ["5 or more days a week", "3 or 4 days a week", "1 or 2 days a week", "Rarely"],
     "Walk most days of the week. Kidney patients who walked 5 or more times a week had about 44% lower risk of needing dialysis."),
    ("What are your blood pressure and blood sugar like?", ["Both normal", "I don't know", "One of them is high", "Both are high or I take medication"],
     "Know your blood pressure and blood sugar numbers. High blood pressure and diabetes are the 2 biggest causes of kidney disease."),
   ]),
 "arthritis": dict(brand="Mark's Arthritis", title="Every Pound You Lose Takes 4 Pounds Off Your Knees",
   sub="The one-page guide to the food, movement and joint-building research most people never hear about.",
   pdf="/guides/arthritis.pdf", img="/guides/arthritis.jpg", wait="total", course="The Total Body Healing System",
   area="joint health",
   q=[
    ("How often do your joints ache or feel stiff?", ["Rarely", "Some days", "Most days", "Every day"],
     "Try gentle tai chi or a daily walk. Tai chi twice a week helped knee arthritis as much as physical therapy."),
    ("How would you describe your weight?", ["Healthy", "A little over", "Noticeably over", "A lot over"],
     "Every pound you lose takes about 4 pounds of pressure off your knees with every step."),
    ("How many sugary sodas do you drink in a day?", ["None", "Less than 1", "1", "2 or more"],
     "Cut the sugary soda. Women who drank 1 or more a day had 63% higher risk of rheumatoid arthritis."),
    ("How often do you eat fried food, fast food or processed meat?", ["Rarely", "1 or 2 times a week", "3 to 5 times a week", "Most days"],
     "Eat more vegetables, beans, fish and olive oil. On a plant-based diet, swollen joints dropped from 7 to 3.3 in 16 weeks."),
    ("How much do you move on a normal day?", ["Exercise most days", "A few times a week", "Rarely", "Mostly sitting"],
     "Pair movement with healthy eating. Diet plus exercise beat exercise alone for knee pain and inflammation over 18 months."),
    ("How often do you eat collagen foods like bone broth, fish or chicken with the skin?", ["Most days", "A few times a week", "Rarely", "Never"],
     "Add collagen foods with vitamin C, like bone broth with an orange, about an hour before you move. It doubled collagen building in one study."),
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
body{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
h1,h2,.serif{font-family:'Cormorant Garamond',Georgia,serif;font-style:normal;font-weight:700;letter-spacing:-.01em;font-variant-numeric:lining-nums}
.wrap{max-width:560px;margin:0 auto;padding:14px 18px 40px}
.word{display:block;text-align:center;font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;font-weight:700;color:var(--ink);text-decoration:none;margin:4px 0 14px}
.word b{color:var(--terra);font-weight:700}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px 20px;margin:0 0 16px}
.hero{display:grid;grid-template-columns:118px 1fr;gap:16px;align-items:center}
.hero img{width:118px;border-radius:8px;border:1px solid var(--line);box-shadow:0 8px 22px rgba(43,39,36,.16);transform:rotate(-2deg);background:#fff}
.kick{font-size:11.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--terra)}
h1{font-size:30px;line-height:1.05;margin:6px 0 8px}
.sub{font-size:15px;color:var(--muted);margin:0}
.by{display:flex;align-items:center;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line);font-size:13.5px;color:var(--muted)}
.by img{width:38px;height:38px;border-radius:50%;object-fit:cover;object-position:center 25%;border:2px solid var(--gold)}
.by b{color:var(--ink)}
.step{display:inline-block;background:var(--ink);color:#fff;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:4px 11px;margin-bottom:10px}
h2{font-size:26px;line-height:1.1;margin:0 0 6px}
p.lead{margin:0 0 14px;color:var(--muted);font-size:15.5px}
form.em{display:grid;gap:10px}
input[type=email]{width:100%;font:inherit;font-size:17px;padding:15px 16px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--ink)}
input[type=email]:focus{outline:none;border-color:var(--terra)}
.btn{display:block;width:100%;text-align:center;border:0;border-radius:999px;background:var(--terra);color:#fff;font:700 17px Inter,sans-serif;padding:16px 22px;cursor:pointer;text-decoration:none}
.btn:hover{background:var(--terraD)}
.btn:disabled{opacity:.6;cursor:default}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.fine{font-size:12.5px;color:var(--faint);text-align:center;margin:8px 0 0}
.err{color:var(--terraD);font-size:14px;margin:4px 0 0;display:none}
.ok{background:var(--sageS);border-radius:14px;padding:12px 14px;font-size:15px;margin:0 0 12px}
.ok b{color:#4f6146}
.locked{opacity:.45;pointer-events:none;filter:grayscale(.3)}
.prog{height:6px;background:var(--bg2);border-radius:99px;overflow:hidden;margin:2px 0 14px}
.prog i{display:block;height:100%;width:0;background:var(--terra);transition:width .25s}
.qn{font-size:13px;color:var(--faint);font-weight:600;margin-bottom:4px}
.qt{font-size:20px;font-weight:600;line-height:1.3;margin:0 0 14px}
.opts{display:grid;gap:9px}
.opt{text-align:left;font:inherit;font-size:16px;background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:14px 16px;cursor:pointer;color:var(--ink)}
.opt:hover,.opt.on{border-color:var(--terra);background:#fdf3ee}
.back{background:none;border:0;color:var(--muted);font:600 14px Inter,sans-serif;margin-top:12px;cursor:pointer;padding:4px 0}
.score{text-align:center;margin:4px 0 10px}
.score b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:64px;line-height:1;color:var(--terra)}
.score span{font-size:14px;color:var(--muted)}
.meter{height:10px;background:var(--bg2);border-radius:99px;overflow:hidden;margin:8px 0 16px}
.meter i{display:block;height:100%;border-radius:99px}
.band{font-size:22px;font-weight:700;text-align:center;margin:0 0 4px;font-family:'Cormorant Garamond',Georgia,serif}
.tips{counter-reset:t;list-style:none;padding:0;margin:14px 0 18px}
.tips li{counter-increment:t;position:relative;padding:0 0 0 40px;margin:0 0 14px;font-size:15.5px}
.tips li:before{content:counter(t);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:14px;display:grid;place-items:center}
.bk{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:center}
.bk img{width:96px;border-radius:3px 6px 6px 3px;box-shadow:0 12px 24px -12px rgba(43,39,36,.5)}
.bk h2{font-size:24px;margin:2px 0 6px}
.bk p{font-size:14.5px;color:var(--muted);margin:0 0 12px}
.cta{background:var(--bg2);border-radius:16px;padding:18px;text-align:center;margin-top:6px}
.cta h3{font-family:'Cormorant Garamond',Georgia,serif;font-size:24px;margin:2px 0 6px}
.cta p{font-size:14.5px;color:var(--muted);margin:0 0 12px}
footer{max-width:560px;margin:0 auto;padding:0 18px 30px;font-size:12px;color:var(--faint);text-align:center;line-height:1.5}
footer a{color:var(--faint)}
</style>
</head>
<body>
<div class="wrap">
  <a class="word" href="/">Mark Talks <b>Health</b></a>

  <div class="card">
    <div class="hero">
      <img src="__IMG__" alt="Page 1 of the free guide" width="118" height="153">
      <div><div class="kick">Free guide · __BRAND__</div><h1>__TITLE__</h1><p class="sub">__SUB__</p></div>
    </div>
    <div class="by"><img src="/media/site/mark-teal-2.jpg" alt="Mark"><div><b>Mark</b> · natural healing meets modern science</div></div>
  </div>

  <div class="card" id="get">
    <div class="step">Step 1</div>
    <div id="formBox">
      <h2>Where should I send it?</h2>
      <p class="lead">I'll email you the PDF and open it right here so you don't have to go looking.</p>
      <form class="em" id="emForm" novalidate>
        <input type="email" id="em" placeholder="Your email address" autocomplete="email" inputmode="email" required>
        <button class="btn" type="submit" id="emBtn">Send me the free guide</button>
        <p class="err" id="emErr">Please enter a valid email address.</p>
      </form>
      <p class="fine">Free. No spam. Unsubscribe anytime.</p>
    </div>
    <div id="doneBox" hidden>
      <div class="ok"><b>&#10003; Sent.</b> It's on its way to <b id="emShow"></b>. Here it is right now:</div>
      <a class="btn" href="__PDF__" target="_blank" rel="noopener">Open the free PDF</a>
    </div>
  </div>

  <div class="card locked" id="quiz">
    <div class="step">Step 2</div>
    <div id="qBox">
      <h2>Your 60 second __AREA__ quiz</h2>
      <p class="lead">6 quick questions. See where you stand and the 3 changes to start with.</p>
      <button class="btn ghost" type="button" id="qStart">Start the quiz</button>
    </div>
  </div>
__BOOK__</div>
<footer>For education only, not medical advice. I'm a health educator, not a doctor. Talk to your healthcare provider before changing your diet, exercise or medication.<br>&copy; <span id="y"></span> Mark Talks Health &middot; <a href="/privacy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a></footer>
<script>
(function(){
  var SLUG="__SLUG__", WAIT="__WAIT__", COURSE=__COURSE__, AREA=__AREAJ__, Q=__Q__;
  var KEY="mth_guide_email";
  document.getElementById("y").textContent=new Date().getFullYear();
  var $=function(id){return document.getElementById(id);};
  function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
  var email=null; try{ email=localStorage.getItem(KEY); }catch(e){}

  function unlock(em){
    email=em; try{ localStorage.setItem(KEY,em); }catch(e){}
    $("emShow").textContent=em; $("formBox").hidden=true; $("doneBox").hidden=false;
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
    if(r && r.ok){ unlock(em); try{ MTH.track && MTH.track("guide_signup"); }catch(e){} setTimeout(function(){ $("quiz").scrollIntoView({behavior:"smooth",block:"start"}); },900); }
    else { b.disabled=false; b.textContent="Send me the free guide"; $("emErr").textContent=r&&r.error==="bad_email"?"Please enter a valid email address.":"Something went wrong. Please try again."; $("emErr").style.display="block"; }
  });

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
      '<div class="cta"><div class="kick">Coming soon</div><h3>'+esc(COURSE)+'</h3><p>I\'m filming the full course right now: your personal healing app and the video course, built around plans like this. Join the waitlist and you\'ll hear first.</p><button type="button" class="btn" id="wBtn">Join the waitlist</button></div>'+
      '<p class="fine">An educational score based on your answers, not a medical diagnosis.</p>'+
      '<button type="button" class="back" id="again">Retake the quiz</button>';
    $("again").addEventListener("click",function(){ i=0; A=[]; ask(); });
    $("wBtn").addEventListener("click", async function(){
      var w=$("wBtn"); w.disabled=true; w.textContent="Adding you…";
      try{ await MTH.ready; var res=await MTH.sb.rpc("mth_waitlist",{ p_email:email, p_product:WAIT, p_anon:MTH.anon }); if(res&&res.error) throw res.error;
        w.outerHTML='<div class="ok" style="margin:0"><b>&#10003; You\'re on the list.</b> I\'ll email you the moment it opens.</div>';
      }catch(e){ w.disabled=false; w.textContent="Join the waitlist"; }
    });
    try{ MTH.ready.then(function(){ return MTH.fn("mth-guide",{ action:"quiz", guide:SLUG, email:email, score:pct, band:band, anon:MTH.anon, answers:Q.map(function(q,k){ return q.q+" "+q.o[A[k]]; }) }); }); }catch(e){}
    $("quiz").scrollIntoView({behavior:"smooth",block:"start"});
  }
})();
</script>
</body>
</html>
"""

BOOKS = {"cancer": dict(url="/cookbooks/anti-cancer-diet?utm_source=guide&utm_medium=cancer-guide", cover="/media/cookbooks/anti-cancer/cover.webp",
  title="The Anti-Cancer Diet cookbook", text="44 high-protein recipes built on the foods in this guide, a photo for every recipe and a 7-day meal plan.", price="$19")}

def book_card(k):
    if not k: return ""
    b = BOOKS[k]
    return (f'  <div class="card"><div class="bk"><img src="{b["cover"]}" alt="" width="96" height="121"><div><div class="kick">Put it on your plate</div>'
            f'<h2>{html.escape(b["title"])}</h2><p>{html.escape(b["text"])}</p>'
            f'<a class="btn" href="{b["url"]}">See inside &middot; {b["price"]}</a></div></div></div>\n')

for slug, g in G.items():
    qs = [dict(q=q, o=o, tip=t) for q, o, t in g["q"]]
    h = TPL
    rep = {"__AREAJ__": json.dumps(g["area"]), "__TITLE__": html.escape(g["title"]), "__SUB__": html.escape(g["sub"]), "__SLUG__": slug, "__IMG__": g["img"],
           "__BRAND__": html.escape(g["brand"]), "__PDF__": g["pdf"], "__AREA__": html.escape(g["area"]), "__WAIT__": g["wait"],
           "__COURSE__": json.dumps(g["course"]), "__Q__": json.dumps(qs, ensure_ascii=False), "__BOOK__": book_card(g.get("book"))}
    for k, v in rep.items():
        h = h.replace(k, v)
    open(f"guide/{slug}.html", "w").write(h)
    print("built", slug)
