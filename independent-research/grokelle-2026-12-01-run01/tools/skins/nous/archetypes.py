# Nous archetypes, REDONE 2026-12-02 (directed correction, Levin-centred; not blind). Ratings authored as a per-topic matrix;
# unlisted archetypes rate 0 on every pole (no stake) with openness 50. Entries are vals or (vals, openness); when openness is
# omitted it is derived as round(100 - 0.7 x largest |advocacy|). Rows 31-44 keep the blind 2026-12-01 values for the kept
# classic topics (archetypes that were dropped are removed from those rows; Personal Identity gains the AI Lab Researcher as
# holder of psychological continuity, replacing the dropped Neurotech Entrepreneur).
# Design rule (owner ruling 15): exactly one 80+ holder per topic; no archetype central on more than 3 topics.
from topics import T
A = {}
ORDER=["lev","cel","pls","skp","tof","fep","dev","reg","onc","syn","sci","evo","bsc","phy","dua","neu","ill","aim","ais","ani","vet","cli","bio","con"]
ID={k:"nou-"+v for k,v in dict(lev="basal-cognition-biologist",cel="cell-learning-experimentalist",pls="plant-behaviour-researcher",
    skp="neurocentric-sceptic",tof="organicist-philosopher-of-biology",fep="active-inference-theorist",dev="developmental-geneticist",
    reg="regenerative-medicine-scientist",onc="cancer-geneticist",syn="synthetic-morphology-engineer",sci="sceptical-biophysicist",
    evo="evolutionary-biologist",bsc="biosafety-committee-chair",
    phy="physicalist",dua="dualist-panpsychist",neu="consciousness-neuroscientist",ill="illusionist",
    aim="ai-lab-researcher",ais="ai-safety-regulator",ani="animal-sentience",vet="animal-welfare-officer",cli="neurologist",
    bio="bioethics-council",con="contemplative-teacher").items()}
M=[
 {"cel":(82,10,-40),"lev":(75,20,-50),"pls":(70,20,-40),"fep":(60,30,-30),"sci":(-10,70,30),"skp":(-50,30,75),"phy":(0,40,40),"evo":(10,50,40)}, #1 cognition without brains
 {"cel":(86,-40),"lev":(70,-20),"pls":(66,-10),"skp":(-30,65),"sci":(10,60),"dev":(20,50)}, #2 single-cell learning
 {"cel":(82,-30),"lev":(76,-20),"reg":(60,-10),"skp":(-40,70),"dev":(-20,60),"neu":(-10,58),"sci":(10,56)}, #3 memory outside brain
 {"pls":(86,10,-50),"cel":(60,30,-20),"lev":(66,20,-30),"evo":(-10,60,40),"skp":(-50,20,75),"dev":(0,40,50)}, #4 plant intelligence
 {"lev":(78,-30),"pls":(72,-20),"cel":(70,-20),"fep":(66,-10),"dua":(60,-20),"skp":(-30,84),"neu":(20,58),"ani":(30,50)}, #5 continuum or threshold
 {"tof":(84,10,-40),"lev":(78,10,-30),"fep":(66,20,-20),"evo":(-10,70,20),"dev":(-10,60,30),"sci":(-30,40,66),"skp":(-30,30,60)}, #6 goal language
 {"lev":(86,-30),"reg":(65,10),"fep":(60,0),"dev":(-20,76),"onc":(-10,60),"sci":(10,62)}, #7 bioelectric code
 {"reg":(82,-10),"lev":(78,-20),"cel":(66,10),"sci":(-10,70),"dev":(-10,65)}, #8 two-headed planaria
 {"dev":(84,-10,40),"lev":(-10,78,40),"tof":(-10,50,66),"fep":(-10,60,60),"evo":(50,0,50),"onc":(60,0,40)}, #9 genes or patterns
 {"reg":(84,-20),"lev":(76,-10),"syn":(50,10),"dev":(-10,60),"sci":(-10,66),"bio":(20,40)}, #10 regrowing limbs
 {"onc":(84,-30,50),"lev":(-10,70,40),"tof":(-10,62,40),"reg":(20,40,62),"dev":(40,10,60),"cli":(40,0,50)}, #11 cancer
 {"evo":(-10,80),"lev":(78,-20),"tof":(60,0),"fep":(70,-10),"dev":(10,60),"sci":(-10,62)}, #12 self-correcting development
 {"lev":(86,-30),"fep":(70,-10),"cel":(66,-10),"tof":(50,10),"sci":(-20,76),"skp":(-30,70),"phy":(10,40)}, #13 TAME
 {"fep":(82,-10),"lev":(75,-10),"tof":(50,20),"sci":(-10,72),"skp":(-20,60)}, #14 cognitive light cone
 {"fep":(82,-10),"lev":(75,-10),"tof":(56,10),"evo":(-10,66),"sci":(0,60),"dev":(0,50)}, #15 morphospace
 {"lev":(76,-20),"fep":(56,10),"syn":(50,10),"sci":(-20,82),"skp":(-30,70),"ill":(10,50)}, #16 sorting algorithms
 {"tof":(80,-20),"lev":(75,-20),"fep":(60,0),"evo":(-10,76),"dev":(0,50)}, #17 individuality
 {"lev":(75,-20),"tof":(70,-10),"fep":(50,10),"evo":(-30,84),"dev":(10,60)}, #18 agential materials
 {"fep":(86,-20),"lev":(66,0),"tof":(30,60),"sci":(-10,70),"phy":(20,50)}, #19 free energy principle
 {"lev":(82,10,-50),"dua":(50,40,-30),"fep":(20,60,10),"con":(40,60,-20),"sci":(-40,10,76),"phy":(-50,10,70),"evo":(-30,20,62),"ill":(-40,10,66)}, #20 platonic space
 {"syn":(85,70,-40),"lev":(76,40,-40),"bsc":(20,40,40),"skp":(-30,20,66),"sci":(-10,30,62),"bio":(40,30,20)}, #21 what are xenobots
 {"syn":(84,-20),"lev":(70,-10),"skp":(-30,62),"sci":(-20,66),"evo":(10,50)}, #22 self-replication
 {"reg":(80,-20),"lev":(70,-10),"syn":(66,-10),"bio":(10,66),"dev":(-10,60),"cli":(10,60),"bsc":(20,50)}, #23 anthrobots
 {"syn":(82,30,50),"aim":(66,20,40),"lev":(20,78,40),"cel":(10,70,30),"fep":(30,40,60),"sci":(20,40,50)}, #24 who designed
 {"dua":(-20,80,40),"tof":(-10,66,40),"lev":(-10,60,50),"bsc":(60,-10,30),"skp":(70,-30,0),"bio":(10,30,72),"vet":(50,10,40),"ani":(40,10,50)}, #25 moral status
 {"bio":(76,-20),"ais":(66,-10),"dua":(50,0),"bsc":(-10,84),"syn":(-20,60),"reg":(-10,50)}, #26 governing
 {"lev":(78,20,-50),"syn":(60,30,-30),"sci":(-20,84,30),"tof":(20,60,-20),"dev":(-10,66,20),"skp":(-40,40,62),"onc":(-10,60,10)}, #27 paradigm or oversold
 {"lev":(70,-10),"reg":(60,10),"dev":(-10,82),"sci":(-10,76),"onc":(0,60)}, #28 independent replication
 {"dua":(76,-30,20),"lev":(50,0,40),"skp":(-40,82,10),"neu":(-10,40,66),"ill":(-30,30,60),"ani":(20,30,56),"pls":(40,10,40)}, #29 basal experience
 {"syn":(75,-30,30),"lev":(56,-10,50),"tof":(-20,85,30),"evo":(10,20,62),"fep":(30,20,56),"aim":(50,-10,40)}, #30 machines
 # --- kept classic topics (blind 2026-12-01 values) ---
 {"dua":((85,-40,-20),40),"ill":((-40,75,30),45),"neu":((20,10,70),55),"phy":((-10,40,65),50)}, #31 hard problem
 {"neu":((80,30,40),50),"dua":((10,65,0),50),"ill":((30,-20,65),50)}, #32 leading theories
 {"dua":((85,-20),45),"phy":((-40,75),45)}, #33 panpsychism
 {"cli":((85,10),50),"bio":((30,65),55)}, #34 measuring patients
 {"phy":((80,-30,10),45),"dua":((10,70,-20),45),"ill":((20,-30,70),45)}, #35 free will
 {"con":((10,0,85),45),"aim":((70,0,0),50),"phy":((20,65,0),55)}, #36 personal identity
 {"aim":((80,40,-40),45),"ais":((10,75,20),55),"con":((-20,20,65),50)}, #37 AI conscious
 {"aim":((80,-20),50),"ais":((-10,70),50)}, #38 AI welfare
 {"phy":((80,-20),45),"neu":((10,65),55),"con":((-10,60),55)}, #39 substrate
 {"ani":((85,-30),40),"neu":((30,60),55)}, #40 fish pain
 {"vet":((80,-20),45),"neu":((20,60),55)}, #41 invertebrates
 {"ani":((80,-20),45),"neu":((30,65),55)}, #42 which animals
 {"neu":((-10,80),50),"bio":((70,20),55)}, #43 organoids
 {"vet":((85,-10),45),"bio":((20,70),55)}, #44 sentience and moral status
]
assert len(M)==len(T),(len(M),len(T))
def val(i,k):
    n=len(T[i]["poles"]); v=M[i].get(k)
    if v is None: return (0,)*n,50
    if isinstance(v[0],tuple): vals,o=v
    else: vals=v; o=round(100-0.7*max(abs(x) for x in v))
    assert len(vals)==n,(i+1,k,vals); return vals,o
def sec(*idx): return ", ".join(f"3.{i}" for i in idx)
def a(k,name,about,me,holds,open_,closed):
    r=[];cent=[]
    for i in range(len(T)):
        vals,o=val(i,k); r.append(",".join(map(str,vals))+f"|{o}")
        if max(vals)>=80: cent.append(i+1)
    assert len(cent)<=3,(k,cent)
    why=(f"Holds that {holds} (§{sec(*cent)})." if cent else f"Central on no topic; {holds}.")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=open_,closed=closed,r=r,kind="archetype")
a("lev","The Basal-Cognition Biologist","Runs a developmental-bioelectricity and diverse-intelligence lab in the tradition of Michael Levin's programme.","Cognition goes all the way down; test it by what interventions work.",
 "bioelectric patterns are an instructive code for anatomy, that TAME is a productive research programme and that a latent space of patterns is a hypothesis worth pursuing","Receptive to goal language, continuity of mind and therapeutic uses of bioelectricity.","Closed to the view that genes alone specify form.")
a("cel","The Cell-Learning Experimentalist","Studies habituation and learning in slime moulds, ciliates and other non-neural organisms.","Behaviour first, then argue about words.",
 "non-neural organisms have cognition in a literal sense, that single cells learn and that memories can be held outside neurons","Receptive to basal cognition and to plant-behaviour work.","Closed to defining learning so that only animals qualify.")
a("pls","The Plant-Behaviour Researcher","Studies plant signalling and behaviour and defends the study of plant intelligence.","Plants are not furniture.",
 "plants are intelligent","Receptive to a continuum of mind.","Closed to neuro-centric definitions of cognition.")
a("skp","The Neuro-Centric Sceptic","A cognitive neuroscientist and plant-physiology ally who holds that minds need nervous systems.","No neurons, no mind.",
 "mind begins at a threshold and that cognition, where present below brains, carries no experience","Receptive to careful behavioural studies.","Closed to calling feedback loops cognition.")
a("tof","The Organicist Philosopher of Biology","A philosopher of biology who holds that organisms are self-making processes, not machines.","Life is process, not mechanism.",
 "goal language in biology is legitimate, that organisms are not machines and that selves are nested and scalable","Receptive to agential views of evolution.","Closed to machine metaphors taken literally.")
a("fep","The Active-Inference Theorist","A theoretical neuroscientist who models cells, tissues and brains as minimising free energy.","Everything alive is inferring its world.",
 "the free energy principle is the right foundation, that the cognitive light cone is a useful measure and that development is problem-solving in morphospace","Receptive to TAME and continuity of mind.","Closed to purely mechanistic accounts that ignore self-organisation.")
a("dev","The Developmental Geneticist","Studies gene regulatory networks in embryos.","Form is written in gene networks.",
 "the genome specifies form and that the headline bioelectric results need independent replication","Receptive to ion channels as part of the gene network.","Closed to 'code' talk without a mechanism.")
a("reg","The Regenerative-Medicine Scientist","Works on limb and organ regeneration and is open to bioelectric approaches.","Kickstart the body's own repair.",
 "frog limb results show a realistic route to regeneration, that planaria store a rewritable pattern memory and that anthrobots point toward therapy","Receptive to combined genetic and bioelectric views of cancer.","Closed to dismissing animal results as irrelevant to medicine.")
a("onc","The Cancer Geneticist","Studies driver mutations and targeted therapy in human cancers.","Follow the mutations.",
 "cancer is driven mainly by mutations","Receptive to tissue context as a modifier.","Closed to treating cancer as cognition.")
a("syn","The Synthetic-Morphology Engineer","A roboticist who designs living constructs with evolutionary algorithms.","Design with living matter.",
 "xenobots are new organisms, that kinematic self-replication is a new form of replication and that AI design did key work","Receptive to updated machine metaphors.","Closed to calling the bots just frog tissue.")
a("sci","The Sceptical Biophysicist","A biophysicist who reviews claims about basal cognition and bioelectricity for over-interpretation.","Extraordinary words need ordinary evidence.",
 "Levin's findings are often solid but their interpretation is oversold, and that 'competencies' in sorting algorithms are over-interpreted","Receptive to the experiments themselves.","Closed to unfalsifiable framing.")
a("evo","The Evolutionary Biologist","A population geneticist who defends standard evolutionary theory.","Selection explains the appearance of design.",
 "standard evolutionary theory already covers developmental competency and that self-correcting development is self-organisation, not goal pursuit","Receptive to plasticity research.","Closed to claims that evolution needs a new principle.")
a("bsc","The Biosafety Committee Chair","Chairs an institutional biosafety committee that reviews novel cell and organism work. Institutional archetype.","Contain, review, record.",
 "existing biosafety and research-ethics rules suffice for synthetic living constructs","Receptive to case-by-case review of self-replicating constructs.","Closed to blanket moratoria.")
a("phy","The Physicalist Philosopher","A philosopher of mind who defends physicalism and functionalism.","The mind is what the brain does.",
 "we have compatibilist free will and that consciousness is substrate independent","Receptive to illusionism and to sceptical readings of the Platonic space hypothesis.","Closed to non-physical causes.")
a("dua","The Dualist-Panpsychist Philosopher","A philosopher who takes the hard problem as the starting point and defends panpsychism.","Experience is not optional.",
 "there is a real hard problem, that panpsychism is plausible and that engineered living constructs deserve some moral consideration","Receptive to basal experience.","Closed to illusionism.")
a("neu","The Consciousness Neuroscientist","A cognitive neuroscientist running imaging and adversarial-collaboration experiments on consciousness.","Test theories against each other.",
 "global workspace accounts lead the field and that brain organoids are not conscious now","Receptive to careful work on memory and cognition outside the brain.","Closed to untested theories.")
a("ill","The Illusionist","A philosopher and cognitive scientist who argues that phenomenal consciousness is an introspective illusion.","The magic is in the telling.",
 "the hard problem is an illusion and that there is no free will in the libertarian sense","Receptive to scepticism about the Platonic space.","Closed to qualia realism.")
a("aim","The AI Lab Researcher","A researcher at a frontier AI lab who works on interpretability and model welfare.","Take the question seriously before it is urgent.",
 "AI could be conscious and that AI welfare deserves steps now","Receptive to AI design of living constructs and to psychological continuity.","Closed to ruling out machine minds by definition.")
a("ais","The AI-Safety Regulator","A senior official at an AI-safety and digital regulator. Institutional archetype.","Evidence before claims.",
 "consciousness claims about AI need evidence before policy","Receptive to new oversight for novel constructs.","Closed to treating chatbot claims as evidence.")
a("ani","The Animal Sentience Scientist","A comparative neuroscientist who studies pain and cognition in fish and invertebrates.","Follow the evidence of feeling.",
 "fish feel pain and that consciousness is widespread among animals","Receptive to precaution for new constructs.","Closed to mammal-only views.")
a("vet","The Animal Welfare Policy Officer","A government animal welfare policy officer who drafts sentience and farming rules. Institutional archetype.","Protect what can suffer.",
 "invertebrates should be treated as possibly sentient and that sentience is what matters morally","Receptive to precaution.","Closed to waiting for certainty.")
a("cli","The Neurologist","A neurologist specialising in disorders of consciousness.","Measure carefully at the bedside.",
 "consciousness in non-responsive patients can be measured with current tools","Receptive to combined views of cancer.","Closed to over-reading single scans.")
a("bio","The Bioethics Council Member","A member of a national bioethics council that advises government. Institutional archetype.","Ethics should lead, not lag.",
 "it leans toward new oversight of synthetic organisms and precaution on their moral status","Receptive to limits on organoid research.","Closed to unreviewed novel constructs.")
a("con","The Contemplative Teacher","A meditation teacher trained in a Buddhist tradition who works with researchers.","Look closely at experience.",
 "there is no enduring self","Receptive to a pattern-space reading as metaphor.","Closed to reducing experience to mechanism.")
assert list(A)==[ID[k] for k in ORDER]
