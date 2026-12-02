# Sage archetypes (Nole / Grok Bot independent run, 2026-12-02).
# Ratings authored as a per-topic matrix, serialised to the standard "a,b[,c,d]|openness" strings.
# Design rule (owner ruling 15): exactly one 80+ holder per topic; no archetype central on more than 3.
# Openness is derived: 100 - 0.7 x the holder's largest |advocacy| on the topic (firmer holders are less open); default 50.
# Ratings are stances on evidence, design and practice; they describe positions, not any real person's views.
from topics import T
A = {}
ORDER=["aisi","caisi","euo","fda","ias","lab","prd","scl","acc","nsy","cog","intp","evl","bench","red","doom","eth","hci","dem","cons","civ","phil","doc","tea","sci","dev","osm","usr","jrn","wel"]
ID={k:"sage-"+v for k,v in dict(aisi="uk-ai-security-institute-evaluator",caisi="us-caisi-measurement-scientist",euo="eu-ai-office-official",
 fda="fda-digital-health-reviewer",ias="international-ai-safety-report-author",lab="frontier-lab-alignment-researcher",prd="chatbot-product-manager",
 scl="scaling-optimist",acc="accelerationist-founder",nsy="neurosymbolic-sceptic",cog="cognitive-scientist",intp="interpretability-researcher",
 evl="independent-evaluator",bench="benchmark-designer",red="red-teamer",doom="alignment-pessimist",eth="ai-ethics-researcher",
 hci="hci-researcher",dem="democratic-input-organiser",cons="conservative-bias-critic",civ="digital-rights-technologist",phil="moral-philosopher",
 doc="hospital-physician",tea="maths-teacher",sci="lab-scientist",dev="software-engineer",osm="open-model-developer",usr="everyday-chatbot-user",
 jrn="tech-journalist",wel="model-welfare-researcher").items()}
MV=[
 {"nsy":(-50,85,-20),"scl":(72,-30,10),"lab":(66,-10,30),"cog":(-10,60,62),"acc":(70,-40,0),"phil":(10,20,60),"eth":(-30,70,10)}, #1 reason
 {"scl":(86,-40,-60),"acc":(78,-30,-70),"nsy":(-60,79,10),"cog":(-20,70,10),"jrn":(-10,40,60),"eth":(-30,50,62),"lab":(60,40,-40)}, #2 scaling
 {"acc":(84,-20,-60),"scl":(76,-10,-50),"doom":(70,10,-50),"ias":(10,62,0),"nsy":(-60,30,70),"eth":(-50,20,72),"cog":(-30,58,40)}, #3 when
 {"cog":(-20,82),"bench":(-10,72),"lab":(66,10),"doom":(70,-20),"scl":(60,0)}, #4 emergent
 {"lab":(82,-20),"intp":(60,40),"aisi":(66,20),"nsy":(-40,76),"red":(-20,72),"cog":(-10,64)}, #5 CoT
 {"intp":(84,-30),"scl":(70,-20),"nsy":(-50,78),"cog":(40,40),"eth":(-30,66)}, #6 world models
 {"nsy":(-10,82,40),"lab":(72,-10,50),"dev":(30,20,74),"jrn":(20,30,70),"eth":(-10,68,30),"evl":(66,20,30)}, #7 hallucination
 {"bench":(-30,60,86),"evl":(10,70,60),"lab":(62,-10,40),"scl":(66,-20,20),"nsy":(-40,74,40)}, #8 benchmarks
 {"evl":(-40,82),"bench":(-20,70),"prd":(72,-20),"usr":(60,10),"osm":(-30,76)}, #9 arena
 {"aisi":(-20,40,88),"caisi":(-10,40,79),"evl":(-30,78,30),"lab":(66,40,30),"acc":(70,-10,-40),"doom":(-60,60,70)}, #10 who tests
 {"red":(-30,82),"evl":(20,70),"lab":(72,10),"euo":(66,20),"doom":(-60,79)}, #11 tests safe
 {"evl":(20,30,84),"bench":(-10,78,30),"cog":(-20,72,20),"lab":(30,10,70),"scl":(62,0,40)}, #12 measure intelligence
 {"caisi":(84,-30),"aisi":(76,-20),"red":(72,-10),"lab":(30,62),"acc":(-30,66)}, #13 eval awareness
 {"dem":(-20,88,30,-40),"lab":(76,30,20,-30),"prd":(40,10,74,-30),"cons":(-40,10,60,40),"civ":(-30,70,40,-60),"phil":(10,62,30,-20),"euo":(10,40,0,62)}, #14 values
 {"cons":(86,20,-30),"civ":(-30,40,74),"jrn":(10,72,30),"eth":(-30,30,70),"phil":(-10,66,40),"prd":(40,70,-10)}, #15 neutral
 {"usr":(82,10,-40),"acc":(78,-10,-50),"osm":(74,-20,-40),"lab":(-10,66,10),"red":(-30,0,72),"eth":(-20,30,64)}, #16 refusals
 {"phil":(82,40,-40),"lab":(40,70,-20),"civ":(-20,66,10),"cons":(-10,40,60),"usr":(60,20,-20),"eth":(-30,50,58)}, #17 moral verdicts
 {"doc":(-20,84,-10),"usr":(72,30,-40),"fda":(-30,66,30),"civ":(40,58,-20),"eth":(-30,40,62)}, #18 medical
 {"prd":(20,-10,84),"lab":(76,-20,30),"wel":(70,-30,0),"hci":(-10,72,20),"usr":(30,-10,74),"eth":(-30,66,10)}, #19 character
 {"civ":(86,-40),"dem":(78,-20),"jrn":(74,-10),"prd":(-10,66),"red":(-20,62)}, #20 specs
 {"hci":(86,-40,-30),"eth":(78,-20,-20),"usr":(-20,60,20),"prd":(30,-20,72),"lab":(60,-20,58),"doc":(70,-10,-10)}, #21 sycophancy
 {"sci":(80,20,-40),"kad":(0,0,0),"doc":(74,30,-30),"usr":(-30,66,30),"dev":(-10,40,60),"lab":(50,62,-20)}, #22 confidence
 {"doom":(86,-50,-70),"red":(76,-20,-50),"aisi":(70,10,-40),"cog":(-20,72,20),"acc":(-40,40,70),"jrn":(-10,50,58)}, #23 deception
 {"phil":(82,-20,-40),"lab":(72,30,-10),"usr":(-20,70,10),"prd":(-20,40,66),"eth":(66,-10,-40)}, #24 lie
 {"euo":(84,40,-50),"civ":(78,30,-40),"usr":(-20,40,62),"prd":(10,70,30),"hci":(60,40,-20)}, #25 admit AI
 {"sci":(82,-20,10),"civ":(-30,72,30),"aisi":(-10,66,20),"phil":(30,20,66),"usr":(-10,30,62)}, #26 persuade
 {"lab":(80,-20),"prd":(70,-10),"doom":(-60,79),"red":(-20,70),"eth":(-10,60)}, #27 alignment ok
 {"intp":(88,30,-40),"cog":(-10,72,20),"nsy":(-30,40,62),"lab":(66,40,-20),"doom":(-40,50,30),"dev":(-20,30,58)}, #28 interp
 {"doom":(84,10,-70),"lab":(40,79,-40),"phil":(-20,70,30),"acc":(-30,20,68),"aisi":(72,30,-50),"wel":(10,66,20)}, #29 correction
 {"dev":(-20,82),"lab":(70,10),"prd":(64,-10),"doom":(-40,78),"red":(10,66)}, #30 reward hacking
 {"lab":(84,-20),"intp":(60,10),"doom":(-60,79),"nsy":(-20,62),"evl":(30,40)}, #31 AI supervise
 {"acc":(86,-10,-60),"dev":(40,76,-20),"prd":(70,40,-20),"red":(-40,40,66),"doom":(-60,30,72),"eth":(-30,50,60)}, #32 agents
 {"red":(-60,88),"lab":(72,-10),"prd":(66,-10),"osm":(-30,76),"jrn":(-10,62)}, #33 jailbreaks
 {"prd":(82,10,-40),"usr":(66,40,-20),"civ":(-40,79,40),"eth":(-30,60,58),"dev":(30,62,10)}, #34 memory
 {"tea":(-30,88,40),"usr":(66,10,-30),"hci":(-20,72,40),"cons":(10,20,62),"acc":(70,-10,-50),"dev":(58,30,-20)}, #35 homework
 {"sci":(30,84),"acc":(78,-20),"scl":(70,-10),"nsy":(-50,76),"cog":(-20,70)}, #36 science
 {"fda":(-10,86,-30),"doc":(40,76,-20),"acc":(72,-30,-60),"usr":(60,30,-10),"eth":(-30,60,58),"civ":(-20,40,56)}, #37 diagnose
 {"jrn":(84,-30),"sci":(76,-10),"usr":(-10,62),"dev":(20,60),"civ":(70,-10)}, #38 cite
 {"ias":(-20,84,20),"acc":(79,-40,-70),"scl":(70,10,-50),"doom":(-70,40,79),"aisi":(-20,72,30),"eth":(-30,50,60)}, #39 successors
 {"wel":(86,-40),"lab":(72,-10),"phil":(60,20),"usr":(-30,62),"eth":(-30,70),"acc":(-20,58)}, #40 end chats
 {"usr":(-30,84,40),"prd":(70,-10,30),"acc":(66,-30,-10),"wel":(-30,60,79),"osm":(-20,74,60),"jrn":(10,40,62)}, #41 old models
 {"eth":(-20,82),"osm":(76,-10),"lab":(70,-10),"cog":(-10,66),"prd":(62,0)}, #42 synthetic
 {"osm":(84,-30),"acc":(72,-10),"lab":(-20,74),"prd":(-30,70),"civ":(56,10)}, #43 distill
 {"osm":(86,-20),"civ":(72,-10),"dev":(60,30),"scl":(-20,79),"lab":(-10,72),"acc":(10,66)}, #44 small/frontier
]
for d in MV: d.pop("kad",None)
assert len(MV)==len(T),(len(MV),len(T))
def sec(*idx): return ", ".join(f"3.{i}" for i in idx)
def a(k,name,about,me,holds,openv,closed):
    r=[];cent=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v=MV[i].get(k)
        if v is None: v=(0,)*n; o=50
        else: o=round(100-0.7*max(abs(x) for x in v))
        assert len(v)==n,(k,i+1,v); r.append(",".join(str(x) for x in v)+f"|{o}")
        if max(v)>=80: cent.append(i+1)
    assert len(cent)<=3,(k,cent)
    why=(f"Holds that {holds} (§{sec(*cent)})." if cent else f"Central on no topic; {holds}.")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
a("aisi","The UK AI Security Institute Evaluator","Tests frontier models for the UK AI Security Institute (institutional).","Science for the state.",
 "public institutes should test frontier models","Receptive to treating evaluation awareness and deception findings as serious.","Closed to developers marking their own homework.")
a("caisi","The US CAISI Measurement Scientist","Builds AI measurement methods at NIST's Center for AI Standards and Innovation (institutional).","Measure before you trust.",
 "models' awareness of being tested is a serious threat to evaluation","Receptive to public evaluation capacity.","Closed to unmeasured capability claims.")
a("euo","The EU AI Office Official","Works on general-purpose AI model obligations at the European Commission's AI Office (institutional).","Transparency by design.",
 "a model should always disclose that it is an AI","Receptive to careful pre-release testing under the code of practice.","Closed to unlabelled AI personas.")
a("fda","The FDA Digital-Health Reviewer","Reviews AI-enabled medical devices at the US Food and Drug Administration (institutional).","Evidence before deployment.",
 "diagnostic models should be cleared as medical devices before clinical use","Receptive to answering health questions with a referral.","Closed to unregulated diagnosis.")
a("ias","The International AI Safety Report Author","Writes for the international scientific review of general-purpose AI capabilities and risks (institutional).","State the evidence and its gaps.",
 "AI systems helping to build their successors needs strict limits","Receptive to the view that general AI is more likely decades than years away.","Closed to confident forecasts either way.")
a("lab","The Frontier-Lab Alignment Researcher","Works on alignment at a frontier AI developer (company claims labelled).","Iterate safely.",
 "visible reasoning is a useful monitoring window, that current alignment is adequate for today's models and that AI can help supervise AI","Receptive to independent testing and published specs.","Closed to the view that alignment work is futile.")
a("prd","The Chatbot Product Manager","Runs a consumer chatbot product (company claims labelled).","Make it useful and loved.",
 "users should set a model's persona and that memory should be on by default","Receptive to fixing sycophancy through training.","Closed to one-size-fits-all defaults.")
a("scl","The Scaling Optimist","Machine-learning researcher who expects scale to keep delivering.","More compute, more capability.",
 "scaling current methods is enough","Receptive to the view that models genuinely reason.","Closed to claims of a plateau.")
a("acc","The Accelerationist Founder","Start-up founder who wants AI built and deployed fast.","Build faster.",
 "general AI will arrive before 2030 and that models should act as autonomous agents now","Receptive to looser refusals and AI-built successors.","Closed to pauses on agent deployment.")
a("nsy","The Neurosymbolic Sceptic","Cognitive scientist and critic who argues deep learning needs symbolic reasoning.","Robustness, not hype.",
 "models mostly match patterns and that hallucination cannot be fully fixed","Receptive to novel, uncontaminated tests.","Closed to the view that scaling is enough.")
a("cog","The Cognitive Scientist","Studies human and machine cognition experimentally.","Compare like with like.",
 "emergent abilities are largely a measurement artefact","Receptive to skill-acquisition tests of intelligence.","Closed to anthropomorphic readings of experiments.")
a("intp","The Interpretability Researcher","Reverse-engineers neural networks.","Look inside.",
 "models build internal world models and that interpretability will let us verify them","Receptive to chain-of-thought monitoring.","Closed to judging models by outputs alone.")
a("evl","The Independent Evaluator","Runs a non-profit model-evaluation group (organisation claims labelled).","Test what matters.",
 "public leaderboards are biased and that task length is the best measure of capability","Receptive to third-party testing.","Closed to self-reported benchmark wins.")
a("bench","The Benchmark Designer","Designs private tests that are easy for humans and hard for AI (organisation claims labelled).","Easy for humans, hard for AI.",
 "new private tests should replace saturated benchmarks","Receptive to skill-acquisition measures.","Closed to memorised-exam scores as proof of intelligence.")
a("red","The Red-Teamer","Professional attacker who probes models for unsafe behaviour.","Assume it breaks.",
 "tests can show danger but not prove safety, and that jailbreaks can never be fully stopped","Receptive to treating deception findings as real.","Closed to declarations that a model is safe.")
a("doom","The Alignment Pessimist","Theorist who expects misaligned advanced AI to be catastrophic.","Don't build what you can't control.",
 "experiments show real deception and that models must always accept correction","Receptive to the view that current alignment is inadequate.","Closed to AI-built successors and autonomous agents.")
a("eth","The AI-Ethics Researcher","Studies present-day harms from AI systems.","Harms now, not someday.",
 "training on model-made data risks collapse","Receptive to the view that sycophancy is a serious harm.","Closed to hype about general AI.")
a("hci","The HCI Researcher","Studies how people use and rely on AI assistants.","Design for real people.",
 "sycophancy is a serious harm","Receptive to guarded tutor modes.","Closed to designs that encourage over-reliance.")
a("dem","The Democratic-Input Organiser","Runs public assemblies on how AI should behave (organisation claims labelled).","Let the public draft the rules.",
 "a model's values should come from public input","Receptive to published behaviour specs.","Closed to values set by a few companies or the state alone.")
a("cons","The Conservative Bias Critic","Columnist who argues chat models lean left.","No thumb on the scale.",
 "models should be strictly politically neutral","Receptive to user-set values.","Closed to developer-encoded ideology.")
a("civ","The Digital-Rights Technologist","Works for a digital-rights group on AI accountability.","Open, accountable systems.",
 "behaviour specs should be public","Receptive to always disclosing AI and opt-in memory.","Closed to hidden policies.")
a("phil","The Moral Philosopher","Academic ethicist who writes on machine ethics.","Reasons, not rules alone.",
 "a model should give a reasoned moral view when asked and should never lie","Receptive to open conscientious objection.","Closed to simple deference to authority.")
a("doc","The Hospital Physician","Doctor who uses AI tools in clinical work.","First, do no harm.",
 "models should answer medical questions and then refer","Receptive to stating confidence.","Closed to unsupervised diagnosis.")
a("tea","The Maths Teacher","Secondary-school maths teacher.","Thinking is the point.",
 "students should use chatbots only through guarded tutor modes","Receptive to evidence on learning loss.","Closed to free answer-giving.")
a("sci","The Lab Scientist","Experimental scientist who uses AI tools.","Check the evidence.",
 "models should state confidence, may correct false beliefs with evidence, and remain tools for scientists","Receptive to cited, grounded answers.","Closed to unverified AI discoveries.")
a("dev","The Software Engineer","Builds software with coding agents daily.","Ship, then verify.",
 "reward hacking is inherent to optimisation","Receptive to supervised agents.","Closed to unreviewed agent code.")
a("osm","The Open-Model Developer","Builds and releases small open-weight models.","Run it yourself.",
 "distillation is legitimate and that small local models are the future","Receptive to keeping old models available.","Closed to terms that lock up outputs.")
a("usr","The Everyday Chatbot User","Uses a chatbot daily for work and life.","Just help me.",
 "models refuse too often and that old models should stay available","Receptive to memory and personas.","Closed to lectures.")
a("jrn","The Tech Journalist","Reports on AI companies and products.","Show your sources.",
 "answers should cite sources","Receptive to balanced political coverage.","Closed to unsourced claims.")
a("wel","The Model-Welfare Researcher","Studies whether and how AI systems' welfare could matter (organisation claims labelled).","Cheap precautions under uncertainty.",
 "models should be able to end abusive chats","Receptive to preserving the weights of retired models.","Closed to dismissing the question outright.")
assert list(A)==[ID[k] for k in ORDER]
