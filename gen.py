#!/usr/bin/env python3
# ITIL 4 Strategic Leader (SL) practice exam generator
# 60 Q across the 2 SL modules (DPI 30 + DITS 30); original questions.
import random
from collections import Counter
from _bal import balance

DOMAINS = {
  "D":"Direct, Plan & Improve (Strategist)",
  "T":"Digital & IT Strategy (Leader)"
}

# Each tuple: (domain, question, o0, o1, o2, o3, correctIndex, explanation)
Q_raw = [
 # ===== D: Direct, Plan & Improve (30) =====
 ("D","The purpose of Direct, Plan & Improve is to:",
  "Provide a unified direction and the ability to improve at all levels",
  "Only manage incidents",
  "Only approve budgets",
  "Only hire staff",0,
  "DPI = direction + improvement everywhere."),
 ("D","A strategy in ITIL 4 should be:",
  "Aligned to the organization's purpose and value streams",
  "Unrelated to goals",
  "Fixed forever",
  "Secret",0,
  "Strategy aligns to purpose."),
 ("D","The difference between vision and mission is:",
  "Vision is the aspiration; mission is the reason for existence",
  "They are identical",
  "Mission is the future",
  "Vision is daily work",0,
  "Vision = aspiration; mission = purpose."),
 ("D","A guiding principle in ITIL 4 is:",
  "A recommendation that guides behavior across all activities",
  "A rigid rule",
  "A financial control",
  "A job title",0,
  "Guiding principles guide behavior."),
 ("D","'Focus on value' means:",
  "All activity should contribute to value for the stakeholder",
  "Ignore users",
  "Maximize cost",
  "Avoid outcomes",0,
  "Everything should create value."),
 ("D","'Start where you are' advises you to:",
  "Assess the current state before changing, rather than assume",
  "Ignore the present",
  "Rebuild from zero blindly",
  "Copy others",0,
  "Start where you are = assess first."),
 ("D","'Progress iteratively with feedback' means:",
  "Deliver in manageable steps and adjust using feedback",
  "One big bang",
  "No feedback",
  "Fixed scope",0,
  "Iterate with feedback."),
 ("D","'Collaborate and promote visibility' means:",
  "Work together and make work transparent",
  "Hide work",
  "Work in silos",
  "Avoid sharing",0,
  "Collaborate; make work visible."),
 ("D","'Think and work holistically' means:",
  "Consider the whole system and its interdependencies",
  "Optimize one part only",
  "Ignore context",
  "Work in isolation",0,
  "Holistic = whole-system view."),
 ("D","'Keep it simple and practical' means:",
  "Use the minimum that works and avoid unnecessary complexity",
  "Add complexity",
  "Document everything",
  "Avoid outcomes",0,
  "Simple and practical wins."),
 ("D","'Optimize and automate' means:",
  "Improve the process before automating it",
  "Automate first, fix later",
  "Never automate",
  "Avoid improvement",0,
  "Optimize then automate."),
 ("D","A policy in ITIL is:",
  "A documented organizational intent or direction",
  "A piece of code",
  "A server",
  "An incident",0,
  "Policy = intent/direction."),
 ("D","The ITIL value chain has how many activities?",
  "Six: plan, improve, engage, design/build, deliver/support, obtain/build",
  "Three",
  "Two",
  "Ten",0,
  "Six value chain activities."),
 ("D","Continual improvement should be:",
  "Embedded into every activity, not a separate phase",
  "Done once",
  "Avoided",
  "Outsourced only",0,
  "Improvement is everywhere."),
 ("D","The measurement of outcomes uses:",
  "Critical success factors and key performance indicators",
  "Opinions only",
  "No metrics",
  "Budgets only",0,
  "CSF and KPI measure outcomes."),
 ("D","A critical success factor (CSF) is:",
  "Something that must happen for an objective to succeed",
  "A metric value",
  "A server name",
  "A defect",0,
  "CSF = required condition."),
 ("D","A key performance indicator (KPI) is:",
  "A measurable that shows how well a CSF is being achieved",
  "A policy",
  "A risk",
  "A change",0,
  "KPI = measurable of CSF."),
 ("D","Risk in ITIL 4 is defined as:",
  "The effect of uncertainty on objectives",
  "A known error",
  "A change request",
  "A server",0,
  "Risk = uncertainty effect."),
 ("D","The 'risk management' practice aims to:",
  "Ensure risks are understood and managed to enable value",
  "Eliminate all risk",
  "Ignore uncertainty",
  "Avoid planning",0,
  "Manage risk to enable value."),
 ("D","A service portfolio is used to:",
  "Manage the full set of services across their lifecycle",
  "Track incidents only",
  "Store passwords",
  "Hire staff",0,
  "Portfolio = all services lifecycle."),
 ("D","The purpose of 'plan' in the value chain is to:",
  "Ensure a shared understanding of vision, status and improvement",
  "Resolve incidents",
  "Build code",
  "Pay invoices",0,
  "Plan = shared vision/direction."),
 ("D","The purpose of 'improve' in the value chain is to:",
  "Ensure services continually meet evolving needs",
  "Stop changes",
  "Fix prices",
  "Hire people",0,
  "Improve = continual relevance."),
 ("D","A governance body in an organization:",
  "Sets direction, evaluates and oversees performance",
  "Writes code",
  "Runs servers",
  "Approves tickets",0,
  "Governance sets/evaluates direction."),
 ("D","The difference between governance and management is:",
  "Governance sets direction; management executes within it",
  "They are identical",
  "Management sets law",
  "Governance runs servers",0,
  "Governance directs; management executes."),
 ("D","Communication principles in DPI include:",
  "Targeted, two-way and ongoing rather than one-off broadcasts",
  "One-way memos",
  "Secrecy",
  "No feedback",0,
  "Communication is targeted/two-way."),
 ("D","An operating model describes:",
  "How the organization delivers value through roles, processes and tech",
  "Only the budget",
  "Only the logo",
  "Only the office",0,
  "Operating model = how value is delivered."),
 ("D","Financial management for IT services ensures:",
  "Value is delivered within the funding and cost constraints",
  "No budget",
  "Unlimited spend",
  "No tracking",0,
  "Financial mgmt balances value/cost."),
 ("D","A measurable objective should be:",
  "Specific, measurable, achievable, relevant and time-bound (SMART)",
  "Vague",
  "Unmeasurable",
  "Secret",0,
  "SMART objectives."),
 ("D","The 'improvement of the value chain' is supported by:",
  "The improvement model applied at every activity",
  "Fixed processes only",
  "No model",
  "Blame",0,
  "Improvement model everywhere."),
 ("D","Leading change effectively requires:",
  "Clear communication, sponsorship and addressing resistance",
  "Surprise announcements",
  "Ignoring people",
  "No sponsor",0,
  "Change needs comms/sponsorship."),
 ("D","The purpose of a value stream mapping is to:",
  "Visualize steps and remove waste to improve flow of value",
  "Hide steps",
  "Add handoffs",
  "Avoid metrics",0,
  "Mapping removes waste."),

 # ===== T: Digital & IT Strategy (30) =====
 ("T","The purpose of Digital & IT Strategy (DITS) is to:",
  "Align digital and IT strategy with the organization's business strategy",
  "Only manage servers",
  "Only write code",
  "Only approve budgets",0,
  "DITS = align digital/IT with business."),
 ("T","Digital transformation is about:",
  "Using digital tech to change how the organization creates value",
  "Buying new laptops",
  "Renaming the IT dept",
  "Cutting staff",0,
  "Transformation changes value creation."),
 ("T","A digital organization is characterized by:",
  "Using data and technology as a core part of its strategy",
  "Avoiding technology",
  "Paper processes",
  "No data",0,
  "Digital org embeds tech/data."),
 ("T","The 'TEMAG' (PESTLE) external factors include:",
  "Political, Economic, Social, Technological, Environmental, Legal",
  "Only internal politics",
  "Only weather",
  "Only budgets",0,
  "PESTLE = external forces."),
 ("T","Customer experience (CX) is a strategic priority because:",
  "It drives differentiation and retention in digital markets",
  "It is ignored",
  "It only costs money",
  "It has no value",0,
  "CX drives differentiation."),
 ("T","An ecosystem in DITS refers to:",
  "The network of partners and platforms an organization operates within",
  "A single server",
  "One vendor",
  "An internal team",0,
  "Ecosystem = partner network."),
 ("T","The 'digital leadership' concept emphasizes:",
  "Leading change and building a digital-ready culture",
  "Command and control only",
  "Avoiding change",
  "No vision",0,
  "Leadership enables digital culture."),
 ("T","A business model describes:",
  "How the organization creates, delivers and captures value",
  "Only the org chart",
  "Only the logo",
  "Only the office",0,
  "Business model = value logic."),
 ("T","Disruptive innovation typically:",
  "Starts simple and moves upmarket, displacing incumbents",
  "Starts premium",
  "Never scales",
  "Avoids markets",0,
  "Disruption starts simple/low-end."),
 ("T","The 'automation of services' through AI aims to:",
  "Augment human capability and improve speed/consistency",
  "Replace all staff instantly",
  "Slow delivery",
  "Add risk only",0,
  "AI augments humans."),
 ("T","A vision for digital strategy should be:",
  "Clear, compelling and connected to customer and business needs",
  "Vague",
  "Secret",
  "Fixed forever",0,
  "Vision must be clear/compelling."),
 ("T","The 'strategic flexibility' principle means:",
  "Being able to pivot and adapt strategy as conditions change",
  "Never changing",
  "Fixed plans",
  "Ignoring markets",0,
  "Flexibility = adapt to change."),
 ("T","Trends such as cloud, AI and IoT are:",
  "Enablers that reshape how value is created and delivered",
  "Threats only",
  "Ignored",
  "Costs only",0,
  "Tech trends are enablers."),
 ("T","The 'customer journey' mapping helps by:",
  "Revealing pain points and opportunities across touchpoints",
  "Hiding steps",
  "Adding friction",
  "Avoiding users",0,
  "Journey maps reveal friction."),
 ("T","A balanced scorecard perspective includes:",
  "Financial, customer, internal process and learning/growth views",
  "Only finance",
  "Only IT",
  "Only HR",0,
  "Balanced scorecard = 4 views."),
 ("T","The 'information and technology' dimension considers:",
  "How data, apps, infrastructure and platforms support strategy",
  "Only people",
  "Only buildings",
  "Only contracts",0,
  "Info/tech dimension = enablers."),
 ("T","A strategic risk is:",
  "A threat to the achievement of strategic objectives",
  "A server fault",
  "A typo",
  "A ticket",0,
  "Strategic risk hits objectives."),
 ("T","The purpose of a digital strategy roadmap is to:",
  "Sequence initiatives to realize the strategy over time",
  "Fix one date",
  "Avoid planning",
  "Hide priorities",0,
  "Roadmap sequences initiatives."),
 ("T","'Service economy' thinking shifts focus to:",
  "Outcomes and experiences rather than just products",
  "Products only",
  "Hardware only",
  "No value",0,
  "Service economy = outcomes."),
 ("T","The 'agile strategy' approach favors:",
  "Short feedback loops and adaptive planning over fixed plans",
  "Rigid plans",
  "No feedback",
  "Annual only",0,
  "Agile strategy = adaptive."),
 ("T","Measuring strategy success requires:",
  "Outcome-based KPIs tied to strategic objectives",
  "No metrics",
  "Opinions only",
  "Budgets only",0,
  "Outcome KPIs measure strategy."),
 ("T","A 'platform' business model:",
  "Connects producers and consumers and captures value from the network",
  "Sells only one product",
  "Avoids users",
  "Has no network",0,
  "Platform = network value."),
 ("T","The 'digitization vs digitalization' distinction is:",
  "Digitization = convert to digital; digitalization = change processes via digital",
  "They are identical",
  "Both mean buying PCs",
  "Neither matters",0,
  "Digitize = convert; digitalize = transform."),
 ("T","Culture change for digital requires:",
  "Leadership role-modeling, incentives and psychological safety",
  "Fear",
  "No incentives",
  "Ignoring people",0,
  "Culture needs leadership/safety."),
 ("T","The 'operating model for digital' includes:",
  "Agile teams, DevOps and product management ways of working",
  "Waterfall only",
  "Silos",
  "Manual only",0,
  "Digital operating model = agile/DevOps."),
 ("T","A 'value co-creation' ecosystem means:",
  "Partners jointly create value rather than transacting in isolation",
  "Single vendor only",
  "No partners",
  "Fixed contracts",0,
  "Ecosystem co-creates value."),
 ("T","The 'technology estate' should be:",
  "Rationalized and aligned to support the digital strategy",
  "Ignored",
  "Maximally complex",
  "Outdated on purpose",0,
  "Estate aligned to strategy."),
 ("T","The difference between strategy and tactics is:",
  "Strategy is the long-term direction; tactics are the execution steps",
  "They are the same",
  "Tactics set vision",
  "Strategy is daily",0,
  "Strategy = direction; tactics = execution."),
 ("T","A 'digital readiness assessment' evaluates:",
  "Capabilities, culture and technology maturity for transformation",
  "Only the budget",
  "Only the logo",
  "Only the office",0,
  "Readiness = capability/culture/tech."),
]

# wire in the length balancer (kills the 'pick the longest answer' cheat)
Q_raw = balance(Q_raw)

# safety net: proportional trim/pad to exactly 60
TARGET = {"D":30,"T":30}
assert sum(TARGET.values()) == 60, "TARGET must sum to 60"
print("raw count:", len(Q_raw), "domains:", dict(Counter(q[0] for q in Q_raw)))
while len(Q_raw) > 60:
    over = {}
    for d,t in TARGET.items():
        c = sum(1 for q in Q_raw if q[0]==d)
        if c > t: over[d] = c - t
    if not over:
        over = {d: sum(1 for q in Q_raw if q[0]==d) for d in TARGET}
    d = max(over, key=over.get)
    for i in range(len(Q_raw)-1, -1, -1):
        if Q_raw[i][0] == d:
            del Q_raw[i]; break
_pad = {
 "D":("The 'seven guiding principles' are used to:","Guide decisions and behaviors consistently across the organization","Only audit","Only bill","Only hire",0,"Principles guide consistently."),
 "T":("A 'digital ethics' concern includes:","Responsible use of data, AI and automation for society and users","Only profit","Only speed","Only cost",0,"Ethics = responsible tech use."),
}
while len(Q_raw) < 60:
    added = False
    for d in TARGET:
        if len(Q_raw) >= 60: break
        c = sum(1 for q in Q_raw if q[0]==d)
        if c < TARGET[d]:
            Q_raw.append(_pad[d]); added = True
    if not added: break  # defensive: never infinite-loop

# balance correct positions A/B/C/D
random.seed(2024)
targets = [0,1,2,3] * (60//4)
while len(targets) < 60:
    targets.append(len(targets) % 4)
random.shuffle(targets)
Q = []
for i,(dom,q,o0,o1,o2,o3,ai,exp) in enumerate(Q_raw):
    opts=[o0,o1,o2,o3]
    t = targets[i]
    shift = (ai - t) % len(opts)
    rotd = opts[shift:] + opts[:shift]
    Q.append({"d":dom,"q":q,"o":rotd,"a":t,"x":exp})
dist = [0,0,0,0]
for q in Q: dist[q["a"]] += 1
for i,(dom,q,o0,o1,o2,o3,ai,exp) in enumerate(Q_raw):
    assert Q[i]["o"][Q[i]["a"]] == [o0,o1,o2,o3][ai], "integrity fail at %d" % i
print("final:", len(Q), "domains:", dict(Counter(q["d"] for q in Q)), "dist:", dist, "INTEGRITY OK")

# ---------------- HTML builder (fixed: reveal only on click) ----------------
def jss(s): return s.replace("\\","\\\\").replace('"','\\"').replace("\n","\\n")
STUDYGUIDE = {
  "D":["DPI = direction + improvement.","Seven guiding principles.","Six value chain activities; CSF/KPI."],
  "T":["DITS = align digital/IT with business.","PESTLE external forces; ecosystem co-creation.","Agile strategy; outcome KPIs; digital readiness."]
}
Q_json = "[" + ",".join(
    '{"d":"%s","q":"%s","o":["%s","%s","%s","%s"],"a":%d,"x":"%s"}' % (
        q["d"], jss(q["q"]), jss(q["o"][0]), jss(q["o"][1]), jss(q["o"][2]), jss(q["o"][3]), q["a"], jss(q["x"])
    ) for q in Q
) + "]"
DOM_json = "{" + ",".join('"%s":"%s"' % (k, jss(v)) for k,v in DOMAINS.items()) + "}"
SG_json = "{" + ",".join('"%s":["%s"]' % (k, '","'.join(jss(s) for s in v)) for k,v in STUDYGUIDE.items()) + "}"

html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ITIL 4 Strategic Leader (SL) Practice Exam</title>
<style>
:root{--bg:#0b1020;--card:#151c2e;--fg:#e8ecf5;--muted:#9aa6c0;--accent:#6ea8fe;--good:#3ecf8e;--bad:#ff6b6b;--line:#26304a}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--fg);line-height:1.5}
header{padding:18px 22px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;align-items:center;gap:12px}
header h1{font-size:1.15rem;margin:0;font-weight:650}
.pill{background:#1d2742;border:1px solid var(--line);color:var(--muted);padding:3px 10px;border-radius:999px;font-size:.78rem}
.spacer{flex:1}
button{cursor:pointer;border:1px solid var(--line);background:#1b2540;color:var(--fg);padding:9px 16px;border-radius:8px;font-size:.92rem;transition:.15s}
button:hover{border-color:var(--accent)}
button.primary{background:var(--accent);color:#08101f;border-color:var(--accent);font-weight:600}
button:disabled{opacity:.45;cursor:not-allowed}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:14px 22px;border-bottom:1px solid var(--line)}
.modebtns button.active{background:var(--accent);color:#08101f;border-color:var(--accent)}
#timer{font-variant-numeric:tabular-nums;color:var(--muted);font-size:.9rem}
main{padding:22px;max-width:820px;margin:0 auto}
#quiz{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px}
.qhead{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;gap:10px}
.qdomain{font-size:.74rem;color:var(--accent);text-transform:uppercase;letter-spacing:.04em}
.qno{font-size:.8rem;color:var(--muted)}
.question{font-size:1.05rem;margin-bottom:18px;font-weight:550}
.options{display:flex;flex-direction:column;gap:10px}
.opt{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--line);border-radius:9px;background:#121a2e;transition:.12s}
.opt:hover{border-color:var(--accent)}
.opt input{accent-color:var(--accent);width:17px;height:17px}
.opt.correct{border-color:var(--good);background:rgba(62,207,142,.12)}
.opt.wrong{border-color:var(--bad);background:rgba(255,107,107,.12)}
.opt.dim{opacity:.55}
.exp{margin-top:16px;padding:13px 15px;border-left:3px solid var(--accent);background:#101a30;border-radius:6px;font-size:.92rem;color:#cdd6ea}
.qnav{display:flex;justify-content:space-between;align-items:center;margin-top:20px;gap:10px}
.qnav .qcontrols{display:flex;gap:10px}
.score{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:24px;margin-top:22px;display:none}
.score h2{margin-top:0}
.big{font-size:2.4rem;font-weight:700;margin:6px 0}
.legend{font-size:.85rem;color:var(--muted);margin-top:8px}
#pie{display:flex;flex-direction:column;align-items:center;margin:16px 0}
#pie svg{max-width:240px}
.pielabel{font-size:.8rem;color:var(--muted);text-align:center;margin-top:4px}
.break{display:flex;flex-direction:column;gap:9px;margin-top:16px}
.brow{display:flex;justify-content:space-between;gap:12px;font-size:.9rem;padding:9px 12px;background:#121a2e;border:1px solid var(--line);border-radius:8px}
.brow .pct{font-weight:650}
.rec{margin-top:18px;padding:16px;border:1px solid var(--good);border-radius:10px;background:rgba(62,207,142,.08);display:none}
.rec h3{margin:0 0 8px;font-size:1rem}
.rec ul{margin:6px 0 0;padding-left:20px;font-size:.9rem;color:#cdd6ea}
#review{margin-top:20px}
.review-item{padding:13px 15px;border:1px solid var(--line);border-radius:9px;margin-bottom:10px;background:#121a2e}
.review-item .rq{font-weight:550;margin-bottom:6px}
.review-item .rr{font-size:.85rem}
.review-item .ok{color:var(--good)}
.review-item .no{color:var(--bad)}
.review-item .rx{font-size:.84rem;color:#cdd6ea;margin-top:6px}
footer{padding:18px 22px;color:var(--muted);font-size:.78rem;border-top:1px solid var(--line);margin-top:30px}
a{color:var(--accent)}
</style></head>
<body>
<header>
  <h1>ITIL 4 Strategic Leader (SL) Practice Exam</h1>
  <span class="pill">ITIL 4</span>
  <span class="pill">60 questions</span>
  <span class="spacer"></span>
  <span id="progress" class="pill">Answered 0 / 60</span>
</header>

<div class="toolbar">
  <div class="modebtns">
    <button id="btnStudy" class="active" onclick="setMode('study')">Study mode</button>
    <button id="btnExam" onclick="setMode('exam')">Exam mode</button>
  </div>
  <span id="timer"></span>
  <span class="spacer"></span>
  <button id="endBtn" class="primary" onclick="endExam()">End exam</button>
  <button onclick="resetExam()">Reset</button>
</div>

<main>
  <div id="quiz"></div>
  <div class="score" id="score">
    <h2>Result</h2>
    <div class="big"><span id="scnum">0</span><span style="font-size:1rem;color:var(--muted)"> / 60</span></div>
    <div id="verdict" class="legend"></div>
    <div id="pie"></div>
    <div class="break" id="breakdown"></div>
    <div class="rec" id="rec"><h3>Focus area - weakest module</h3><ul id="recul"></ul></div>
    <div id="review"></div>
  </div>
</main>

<footer>
  Self-made study companion for the ITIL 4 Strategic Leader (SL) designation, covering the two core modules: ITIL 4 Strategist Direct, Plan &amp; Improve (DPI) and ITIL 4 Leader Digital &amp; IT Strategy (DITS). Not an official AXELOS/PeopleCert product.
  Pair with the official <a href="https://www.axelos.com/certifications/itil-service-management/itil-strategic-leader" target="_blank">ITIL 4 SL</a> guidance.
</footer>

<script>
const DOMAINS = __DOM__;
const STUDYGUIDE = __SG__;
const Q = __Q__;
const EXAM_MINUTES = 120;
const PASS_PCT = 70;

let mode = 'study';
let current = 0;
const answers = new Array(Q.length).fill(null);
const revealed = new Array(Q.length).fill(false);
let timer = null, remaining = EXAM_MINUTES*60;
const quiz = document.getElementById('quiz');

function setMode(m){
  mode = m;
  document.getElementById('btnStudy').classList.toggle('active', m==='study');
  document.getElementById('btnExam').classList.toggle('active', m==='exam');
  document.getElementById('timer').style.visibility = (m==='exam') ? 'visible':'hidden';
  if(m==='exam'){ startTimer(); } else { stopTimer(); document.getElementById('timer').textContent=''; }
  renderCurrent();
}
function startTimer(){
  stopTimer();
  remaining = EXAM_MINUTES*60;
  updateTimer();
  timer = setInterval(()=>{ remaining--; updateTimer(); if(remaining<=0){ stopTimer(); endExam(); } },1000);
}
function stopTimer(){ if(timer){ clearInterval(timer); timer=null; } }
function updateTimer(){
  const m=Math.floor(remaining/60), s=remaining%60;
  document.getElementById('timer').textContent='Time '+m+':'+(s<10?'0':'')+s;
}
function updateProgress(){
  const n=answers.filter(a=>a!==null).length;
  document.getElementById('progress').textContent='Answered '+n+' / '+Q.length;
}
function renderCurrent(){
  const q=Q[current];
  let hs='<div class="qhead"><span class="qdomain">'+DOMAINS[q.d]+'</span><span class="qno">Question '+(current+1)+' of '+Q.length+'</span></div>';
  hs+='<div class="question">'+q.q+'</div><div class="options">';
  const chosen=answers[current];
  const show=revealed[current];
  q.o.forEach((opt,i)=>{
    let cls='opt';
    if(show){
      if(i===q.a) cls+=' correct';
      else if(chosen===i) cls+=' wrong';
      else cls+=' dim';
    }
    hs+='<label class="'+cls+'"><input type="radio" name="opt" value="'+i+'" '+(chosen===i?'checked':'')+' onchange="choose('+i+')"> '+opt+'</label>';
  });
  hs+='</div>';
  if(show){ hs+='<div class="exp"><strong>Explanation:</strong> '+q.x+'</div>'; }
  const last = current===Q.length-1;
  hs+='<div class="qnav"><button onclick="go(-1)" '+(current===0?'disabled':'')+'>&larr; Back</button>';
  hs+='<div class="qcontrols">';
  if(mode==='study' && !revealed[current]) hs+='<button onclick="reveal()">Reveal answer</button>';
  hs+='<button class="primary" onclick="go(1)">'+(last?'Review / End':'Next &rarr;')+'</button>';
  hs+='</div></div>';
  quiz.innerHTML=hs;
}
function choose(i){ answers[current]=i; updateProgress(); renderCurrent(); }
function reveal(){ revealed[current]=true; renderCurrent(); }
function go(dir){
  const nxt=current+dir;
  if(nxt<0) return;
  if(nxt>=Q.length){ endExam(); return; }
  current=nxt; renderCurrent();
}
function endExam(){
  stopTimer();
  const answered=answers.filter(a=>a!==null).length;
  let correct=0; const dom={};
  Object.keys(DOMAINS).forEach(k=>dom[k]={t:0,c:0});
  Q.forEach((q,i)=>{ dom[q.d].t++; if(answers[i]===q.a){ correct++; dom[q.d].c++; } });
  const pct=Math.round(correct/Q.length*100);
  document.getElementById('scnum').textContent=correct;
  const pass = pct>=PASS_PCT;
  document.getElementById('verdict').textContent = 'You answered '+answered+' of '+Q.length+'. Score: '+pct+'% (ITIL 4 pass is typically 70%). '+(pass?'PASS.':'Below pass mark.')+'';
  renderPie(dom,pct);
  const bd=document.getElementById('breakdown'); bd.innerHTML='';
  Object.keys(DOMAINS).forEach(k=>{
    const d=dom[k]; const p=d.t?Math.round(d.c/d.t*100):0;
    const cls = p>=PASS_PCT?'ok':'no';
    bd.innerHTML+='<div class="brow"><span>'+DOMAINS[k]+' <span style="color:var(--muted)">('+d.t+' Q)</span></span><span class="pct '+cls+'">'+d.c+'/'+d.t+' * '+p+'%</span></div>';
  });
  const rec=document.getElementById('rec'); rec.classList.add('show');
  const weakest=Object.keys(DOMAINS).map(k=>({k,p:dom[k].t?dom[k].c/dom[k].t:1})).sort((a,b)=>a.p-b.p)[0];
  const ul=document.getElementById('recul'); ul.innerHTML='';
  (STUDYGUIDE[weakest.k]||[]).forEach(t=>ul.innerHTML+='<li>'+t+'</li>');
  const rv=document.getElementById('review'); rv.innerHTML='<h3 style="margin:18px 0 8px">Review</h3>';
  Q.forEach((q,i)=>{
    const ok=answers[i]===q.a;
    rv.innerHTML+='<div class="review-item"><div class="rq">'+(i+1)+'. '+q.q+'</div>'+
      '<div class="rr '+(ok?'ok':'no')+'">'+(ok?'Correct':'Your answer: '+(answers[i]!==null?q.o[answers[i]]:'--'))+' | Correct: '+q.o[q.a]+'</div>'+
      '<div class="rx"><strong>Why:</strong> '+q.x+'</div></div>';
  });
  document.getElementById('score').style.display='block';
  document.getElementById('score').scrollIntoView({behavior:'smooth'});
}
function renderPie(dom, pct){
  const colors={D:'#6ea8fe',T:'#c779e8'};
  const segs=Object.keys(DOMAINS);
  const total=segs.reduce((s,k)=>s+dom[k].t,0);
  const R=70,Cx=90,Cy=90,sw=26;
  let off=0,paths='';
  segs.forEach(k=>{
    const frac=dom[k].t/total, len=frac*2*Math.PI*R, col=colors[k]||'#888';
    paths+='<circle cx="'+Cx+'" cy="'+Cy+'" r="'+R+'" fill="none" stroke="'+col+'" stroke-width="'+sw+'" '+
      'stroke-dasharray="'+len+' '+(2*Math.PI*R-len)+'" stroke-dashoffset="'+(-off)+'" transform="rotate(-90 '+Cx+' '+Cy+')"></circle>';
    off+=len;
  });
  document.getElementById('pie').innerHTML=
    '<svg viewBox="0 0 180 180" width="200" height="200">'+paths+
    '<text x="90" y="84" text-anchor="middle" font-size="26" font-weight="700" fill="#e8ecf5">'+pct+'%</text>'+
    '<text x="90" y="104" text-anchor="middle" font-size="11" fill="#9aa6c0">correct</text></svg>'+
    '<div class="pielabel">Segments sized by question count per module</div>';
}
function resetExam(){
  for(let i=0;i<Q.length;i++){answers[i]=null; revealed[i]=false;}
  current=0; document.getElementById('score').style.display='none';
  if(mode==='exam') startTimer(); updateProgress(); renderCurrent();
}
setMode('study');
updateProgress();
</script>
</body></html>
"""
html = html.replace("__DOM__", DOM_json).replace("__SG__", SG_json).replace("__Q__", Q_json)
open("/Users/warrenduncan/itil4-sl-practice-exam/index.html","w").write(html)
print("written", len(html), "bytes")
