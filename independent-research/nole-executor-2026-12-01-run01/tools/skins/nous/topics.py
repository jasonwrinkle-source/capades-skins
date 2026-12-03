# Nouscapades taxonomy data (Nole/Grok Bot independent run). REDONE 2026-12-02 as an owner-directed correction (NOT blind):
# re-centred on Michael Levin's work and the questions it raises (basal cognition, bioelectric patterning, diverse intelligences,
# TAME, xenobots and anthrobots, competency of cells and tissues) and its critiques; 14 classic mind/consciousness topics kept
# verbatim from the blind 2026-12-01 version. See FIXES-2026-12-02.md and research §1.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-basal","Basal Cognition"),
 ("cat-bioel","Bioelectric Patterning"),
 ("cat-diverse","Diverse Intelligences and TAME"),
 ("cat-synth","Xenobots and Anthrobots"),
 ("cat-crit","Weighing the Evidence"),
 ("cat-classic","Consciousness: Classic Questions"),
 ("cat-minds","Machine and Animal Minds"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_CON,R_ASKP,R_NEURO,R_COG,R_SING,R_PSY,R_ADHD,R_AUT,R_NDE,R_MED,R_FW,R_BIOE=(R("consciousness"),R("askphilosophy"),R("neuroscience"),
 R("cogsci"),R("singularity"),R("Psychiatry"),R("ADHD"),R("autism"),R("NDE"),R("Meditation"),R("freewill"),R("bioethics"))
R_LEV,R_BIO,R_DEV,R_PHB,R_SYN=(R("MichaelLevinBiology"),R("biology"),R("evolution"),R("PhilosophyofScience"),R("bioengineering"))
from stats import *
from cites import K, W
DIR="Directed correction (2026-12-02): added when Nous was re-centred on Levin's work after the owner's ruling; not blind."
# ---------- Basal Cognition ----------
t("cat-basal","Cognition Without Brains","Do cells, tissues, bacteria and other organisms without brains literally have cognition, is 'cognition' only a useful metaphor for them, or is the word a mislabel for ordinary mechanism?",
 DIR+" Basal cognition claims that memory, learning and decision-making exist below and before nervous systems; the dispute is whether that is literal.","brain",[
 ("lit","Literally cognitive","Sensing, memory, learning and choice in cells are cognition in the full sense, scaled down.",["Non-neural organisms meet behavioural criteria for learning","Brains evolved from older cellular machinery","A narrow definition hides continuity"],BOIS,"A clear behavioural or mechanistic mark that only nervous systems meet.",K("lyon2015","lyon2021","fabregas2025")),
 ("meta","A useful metaphor","Cognitive words help frame experiments but should not be read literally.",["Metaphors guide research","Literal claims outrun the evidence","Keeps the programme testable"],NS,"Evidence that non-neural systems share the mechanisms, not just the behaviour, of animal cognition.",K("rorot2026")),
 ("mis","A mislabel","Calling cell behaviour cognition confuses adaptive mechanism with mind.",["Cognition needs representations with non-derived content","Every feedback loop would count","Inflated terms mislead funders and the public"],NS,"A non-arbitrary criterion that admits cells and excludes thermostats.",K("adams2001")),
 ],[R_LEV,R_COG])
t("cat-basal","Can Single Cells Learn?","Have single cells and non-neural organisms been shown to learn, including associative learning, or has that not yet been established?",
 DIR+" Habituation in slime moulds and ciliates is reported; associative learning in single cells was contested for a century.","puzzle",[
 ("yes","Yes, they learn","Habituation, and probably association, have been shown in non-neural organisms.",["Slime-mould habituation passed standard controls","Stentor shows hierarchies of avoidance","Old Paramecium conditioning results can be reread"],BOIS,"Well-powered replications that fail to show learning once fatigue and adaptation are excluded.",K("boisseau2016","dexter2019","gershman2021")),
 ("notyet","Not yet established","Only simple habituation is solid; associative learning in single cells is not shown.",["Early results failed to replicate","Sensory adaptation can mimic learning","Associative claims rest on old, small studies"],NS,"Independent, preregistered demonstrations of associative learning in a single cell.",K("gershman2021")),
 ],[R_BIO])
t("cat-basal","Memory Outside the Brain","Can memories be stored outside neurons, in body tissue or molecules, as planarian and sea-slug experiments suggest?",
 DIR+" Planarian memory surviving head regeneration and RNA transfer in Aplysia are the headline cases.","layers",[
 ("yes","Yes, memory is not only neural","Memory traces can be held in tissue, bioelectric state or molecules.",["Trained planarians show savings after regrowing heads","RNA from trained Aplysia induced sensitisation","Bioelectric states persist like memories"],SHOM,"Replications that find no savings once confounds such as residual brain tissue are controlled.",K("shomrat2013","bedecarrats2018","levin2019")),
 ("no","Memory is neural","The findings are small, few and better explained by surviving neural tissue or general sensitisation.",["Planarians keep nerve cords outside the head","Sensitisation is not specific memory","Few independent labs have replicated"],NS,"Independent replications with full controls that still show specific memory outside neurons.",KNONE),
 ],[R_NEURO])
t("cat-basal","Plant Intelligence","Do plants have intelligence, a useful metaphor for adaptive behaviour, or no cognition at all?",
 DIR+" Plant behaviour research and 'plant neurobiology' make strong claims; plant physiologists push back.","tree",[
 ("yes","Plants are intelligent","Plants sense, integrate, remember and anticipate; that is intelligence.",["Plants integrate many signals","Some studies report plant learning","Neuro-centrism biases what we see"],NS,"Evidence that plant behaviour is fully explained by reactive tropisms.",K("calvo2022")),
 ("meta","Adaptive, not intelligent","Plants show sophisticated adaptation; calling it intelligence adds little.",["Behaviour is mostly reactive","Terminology inflates claims","Adaptation already explains it"],NS,"Evidence of anticipatory, flexible plant behaviour beyond reflex.",KNONE),
 ("no","No cognition, no consciousness","Plants neither possess nor need cognition or consciousness.",["No integrative nervous system","Plant electrical signals serve physiology","Pavlovian claims are disputed and irrelevant to consciousness"],MALL,"A demonstration of anticipatory, operant learning in plants.",K("taiz2019","mallatt2021")),
 ],[R_BIO])
t("cat-basal","A Continuum of Mind or a Threshold?","Is mind a continuum running from cells to people, or does it begin at a threshold such as a nervous system?",
 DIR+" Levin and basal-cognition researchers argue for continuity; others hold that minds need neurons.","link",[
 ("cont","A continuum","There is no sharp line; competencies scale up from cells to selves.",["Evolution builds on what came before","Ion channels and gap junctions are shared by brain and body","Bright lines are hard to place"],NS,"A sharp behavioural or mechanistic discontinuity at the origin of nervous systems.",K("levin2019","lyon2021")),
 ("thr","A threshold","Mind begins with nervous systems, or later; below that there is mechanism.",["Neurons enable fast integration","Continuity talk blurs important differences","Gradualism can still have thresholds"],NS,"Cognitive capacities in non-neural systems indistinguishable from simple animal ones.",K("adams2001","godfreysmith2020")),
 ],[R_LEV,R_PHB])
t("cat-basal","Goal Language in Biology","Should biologists say that cells and tissues pursue goals, use the words only as shorthand, or avoid them?",
 DIR+" Teleology was long banished from biology; TAME brings goal talk back as an experimental stance.","compass",[
 ("real","Goals are real","Living systems have goals in a naturalistic sense, and saying so guides experiments.",["Systems correct toward set points despite perturbation","Goal talk predicts new interventions","Organisms are not passive mechanisms"],NS,"A case where goal-free models predict and control better than goal-directed ones.",K("levin2022","nicholson2019")),
 ("short","Shorthand only","Goal words are convenient shorthand for selected feedback mechanisms.",["Teleonomy explains apparent purpose","Shorthand is harmless if decoded","Mechanisms do the explaining"],NS,"Evidence that goal-level models add predictions mechanism-level models cannot.",KNONE),
 ("avoid","Avoid it","Goal language invites anthropomorphism and should be dropped.",["It smuggles in intention","It confuses the public","It shields claims from testing"],NS,"Evidence that goal framing leads to discoveries mechanism framing missed.",JAEG),
 ],[R_PHB])
# ---------- Bioelectric Patterning ----------
t("cat-bioel","The Bioelectric Code","Do patterns of voltage across cells act as an instructive code for anatomy, or are they a permissive condition that gene networks need?",
 DIR+" Levin's lab argues that bioelectric patterns store and instruct large-scale form; mainstream developmental biology centres gene regulatory networks.","atom",[
 ("instr","Instructive code","Bioelectric patterns encode target anatomy and can be rewritten to change it.",["Altering voltage patterns changes organ identity and number","Effects are specific, not just toxic","Patterns act upstream of gene expression"],DURA,"Evidence that every bioelectric effect reduces to downstream gene-network changes with no pattern-level information.",K("levin2014","durant2017","pezzulo2016")),
 ("perm","Permissive condition","Voltage is necessary background; gene regulatory networks carry the information.",["Gene networks explain body plans","Ion channel mutations act through known pathways","'Code' is a loose metaphor"],NS,"A bioelectric pattern that specifies a novel, predicted anatomy independently of gene expression.",K("davidson2006","brette2019","bates2015")),
 ],[R_LEV,R_BIO])
t("cat-bioel","Two-Headed Planaria","Do planaria that keep regrowing two heads after a brief bioelectric treatment show that the body stores a rewritable pattern memory?",
 DIR+" The 2017 planarian results are a headline case for bioelectric pattern memory.","split",[
 ("mem","A stored pattern memory","The target body plan is stored in bioelectric state and was rewritten.",["The change persists through later cuts with no new treatment","Histology and polarity genes look normal","The pattern can be reset"],DURA,"Findings that the double-head state is carried by an unmeasured genetic or cellular change.",K("durant2017")),
 ("phys","An unusual physiological state","A persistent physiological change explains it without implying memory of a plan.",["'Memory' is an interpretation","One species and lab","Many stable states exist in physiology"],NS,"Independent replications showing that rewriting the voltage map predicts the anatomy each time.",K("rorot2026")),
 ],[R_LEV])
t("cat-bioel","Genes or Patterns?","What specifies an organism's form: the genome and its regulatory networks, higher-level bioelectric and field patterns, or both in layers?",
 DIR+" A long debate in developmental biology, sharpened by Levin's claim that bioelectric states can override genome-default morphology.","dna",[
 ("gene","The genome","Gene regulatory networks specify body plans; higher levels are read-outs.",["Gene networks explain body-plan evolution","Mutations predictably change form","Molecular detail is where control lies"],NS,"Repeatable cases where the same genome yields different stable anatomies by pattern change alone.",K("davidson2006")),
 ("pattern","Higher-level patterns","Bioelectric and other field patterns hold anatomical goals that genes supply hardware for.",["Planarian double heads with normal genomes","Top-down models enable control","Regeneration restores form, not just cells"],DURA,"Evidence that pattern-level models never beat gene-level models at prediction.",K("pezzulo2016","durant2017")),
 ("both","Both, in layers","Genes and patterns are layers of one control system.",["Each level constrains the other","Both kinds of intervention work","Reductive and top-down models complement"],NS,"Evidence that one level is fully redundant.",K("pezzulo2016")),
 ],[R_BIO,R_DEV])
t("cat-bioel","Regrowing Limbs","Do frog limb-regeneration results show a realistic route to regrowing human limbs and organs, or is that far off and overhyped?",
 DIR+" A 24-hour drug cocktail triggered long-term hindlimb regrowth in adult frogs; translation to mammals is untested.","leaf",[
 ("path","A realistic route","Brief interventions that trigger the body's own patterning could regrow complex organs.",["Frogs, like humans, regenerate poorly as adults","A short trigger had long-term effects","The body does the detailed work"],MURU,"Failure of the approach in mammals.",K("murugan2022","levin2023")),
 ("far","Far off, overhyped","Frog results are a long way from human medicine.",["Mammals differ in wound healing","One lab and one species so far","Media coverage outran the data"],NS,"Successful, replicated regrowth of a patterned limb in a mammal.",KNONE),
 ],[R_BIO])
t("cat-bioel","Cancer: Mutation or Lost Coordination?","Is cancer mainly driven by mutations in cells, by a breakdown in tissue-level coordination including bioelectric signalling, or by both?",
 DIR+" The somatic mutation view dominates oncology; tissue-organisation and bioelectric views treat cancer as cells escaping the collective.","target",[
 ("mut","Mutations drive it","Cancer is a disease of accumulating mutations in cells.",["Driver mutations are well mapped","Targeted drugs work against them","Hallmarks follow genetic change"],NS,"Cancers that arise and progress without driver mutations.",K("hanahan2011")),
 ("coord","Lost coordination","Cancer is a tissue-level failure; cells disconnected from the collective's goals revert to selfish behaviour.",["Depolarisation marks and predicts tumour-like growth in frogs","Tissue context can normalise tumour cells","Mutations are common in healthy tissue"],CHER,"Evidence that restoring tissue signals cannot suppress established tumours.",K("chernet2013","soto2011","levin2019")),
 ("both","Both","Mutations and tissue context interact.",["Mutations change signalling","Context gates mutation effects","Combined therapies"],NS,"Evidence that one factor alone accounts for most cancers.",K("hanahan2011","soto2011")),
 ],[R_BIO])
t("cat-bioel","Self-Correcting Development","When scrambled tadpole faces rearrange into normal faces, is development pursuing an anatomical goal, or is it self-organisation without goals?",
 DIR+" The 'Picasso tadpole' result shows displaced craniofacial organs moving to correct places.","face",[
 ("goal","Pursuing a goal","Tissues measure error from a target form and act to reduce it.",["Organs moved along abnormal paths to normal places","Error-correction is a mark of goal-directedness","Predicts repair from novel starting points"],VAND,"A goal-free local-rule model that reproduces the corrections.",K("vandenberg2012","levin2022")),
 ("self","Self-organisation","Local rules and physics produce the correction; no goal is represented.",["Self-organisation is well understood","Goals add no mechanism","Correction was partial in some animals"],NS,"Evidence that the correction requires an encoded target pattern.",KNONE),
 ],[R_DEV])
# ---------- Diverse Intelligences and TAME ----------
t("cat-diverse","TAME as a Research Programme","Is the Technological Approach to Mind Everywhere (TAME) a productive, testable research programme, or does it relabel biology with mind words?",
 DIR+" TAME proposes judging how much mind to ascribe to any system by what interventions work on it.","gear",[
 ("prod","Productive programme","Treating cognition as a continuum, tested by intervention, yields new experiments and therapies.",["It generated regeneration and bot experiments","It is empirical: ascribe what works","It unites biology and cognitive science"],NS,"A record of TAME-motivated predictions that fail more than conventional ones.",K("levin2022","fabregas2025")),
 ("relabel","Relabelling with baggage","TAME smuggles metaphysics in under an empirical label and is hard to falsify.",["Its terms stretch to cover anything","Success can come from the biology, not the framing","Critics call its empiricism a pose"],NS,"A risky prediction that only TAME made and that was confirmed.",JAEG),
 ],[R_LEV,R_PHB])
t("cat-diverse","The Cognitive Light Cone","Is Levin's 'cognitive light cone', the size of the goals a system can pursue, a useful measure of selves from cells to people?",
 DIR+" The idea defines a self by the spatial and temporal scale of the goals it can work toward.","eye",[
 ("use","A useful measure","It lets selves of any scale be compared on one axis.",["Scales across cells, tissues and animals","Explains how cells join into larger selves","Suggests interventions"],NS,"An attempt to measure it that gives inconsistent rankings.",K("levin2019")),
 ("vague","Too vague","It is an evocative image, not yet an operational measure.",["No agreed way to quantify it","Depends on contested goal talk","Hard to test"],NS,"A validated, operational way to measure light cones that predicts behaviour.",K("rorot2026")),
 ],[R_LEV])
t("cat-diverse","Problem-Solving in Morphospace","Is development a kind of problem-solving, navigating a space of possible shapes the way animals navigate physical space?",
 DIR+" Fields and Levin propose competency in navigating arbitrary spaces as a common measure of cognition.","compass",[
 ("yes","Yes, problem-solving","Morphogenesis navigates anatomical space toward targets and around obstacles.",["Novel solutions under perturbation","Same formal tools as behaviour","Unifies cognition across substrates"],NS,"Evidence that development fails rather than reroutes under novel perturbations.",K("fields2022","levin2022")),
 ("no","A stretched analogy","Development is not search; the analogy hides real mechanism.",["No representation of the space","Analogy is not explanation","Selection, not problem-solving, made development robust"],NS,"A case where a navigation model predicts a developmental outcome a mechanistic model missed.",KNONE),
 ],[R_DEV])
t("cat-diverse","Unexpected Competencies in Simple Algorithms","Do sorting algorithms that show 'unexpected competencies' when run bottom-up reveal basal intelligence, or is that over-interpretation?",
 DIR+" A 2024 study treated array elements as minimal agents and reported robustness and clustering.","gear",[
 ("reveal","Reveals basal agency","Even simple, deterministic systems show competencies nobody built in.",["Arrays sorted reliably despite damaged elements","Temporary backtracking around defects","Unexpected clustering in mixed arrays"],SORT,"Evidence that every reported competency follows trivially from the algorithm's rules.",K("zhang2024")),
 ("over","Over-interpretation","Calling algorithm behaviour intelligence projects psychology onto code.",["The behaviour follows from the rules","Words like 'delayed gratification' mislead","Robustness is not intelligence"],NS,"A competency that cannot be derived from the rules even in principle.",JAEG),
 ],[R_COG])
t("cat-diverse","Where Does an Individual End?","Are selves nested and scalable, with cells forming larger selves, or is the organism the privileged individual?",
 DIR+" Levin treats individuality as a scalable collective property; evolutionary biology debates organismality.","people",[
 ("nest","Nested, scalable selves","Cells, tissues, organisms and colonies are selves at different scales.",["Cells merge goals via gap junctions","Cancer shows cells leaving the larger self","Colonies can act as individuals"],NS,"Evidence that only organisms show unified goals.",K("levin2019","queller2009")),
 ("org","The organism is privileged","The organism is the unit of agency and selection; parts are not selves.",["Selection acts mainly on organisms","Talking of cell selves confuses levels","Organismality has clear criteria"],NS,"A sub-organism collective that meets organismality criteria.",K("queller2009")),
 ],[R_PHB])
t("cat-diverse","Agential Materials and Evolution","Does the competency of cells and tissues ('agential materials') change how evolution works, or does standard evolutionary theory already cover it?",
 DIR+" Levin argues that evolution acting on competent materials has distinct dynamics; the 'rethink' debate in evolutionary biology is older.","dna",[
 ("rethink","It needs a rethink","Competent parts buffer and redirect mutation, so evolution searches differently.",["Development can hide or repair genetic change","Evolvability depends on competent parts","Extended evolutionary synthesis arguments"],NS,"Models showing competency changes nothing in evolutionary dynamics.",K("levin2023","laland2014")),
 ("covered","Already covered","Standard theory already handles plasticity and development.",["Plasticity is part of the theory","No new principle is needed","Claims of crisis are overstated"],NS,"Evolutionary outcomes that standard models cannot fit but competency models can.",K("laland2014")),
 ],[R_DEV])
t("cat-diverse","The Free Energy Principle as Foundation","Is the free energy principle (active inference) the right foundation for basal cognition and pattern regulation, or is it too general to explain anything?",
 DIR+" Friston and Levin modelled pattern regulation as free-energy minimisation; philosophers question its explanatory power.","atom",[
 ("found","The right foundation","Living systems minimise surprise; pattern regulation and cognition are both active inference.",["One principle covers cells and brains","Models reproduce regeneration","Gives a formal account of self"],NS,"A living system that clearly violates free-energy minimisation.",K("friston2015")),
 ("gen","Too general","A principle that fits everything explains nothing specific.",["Any system can be redescribed this way","Testable predictions come from added assumptions","Mechanism does the real work"],NS,"A novel, risky prediction derived from the principle alone.",K("colombo2021")),
 ],[R_COG])
t("cat-diverse","The Platonic Space Hypothesis","Do forms and minds draw on a latent space of patterns beyond genes and environment, as Levin has proposed, or is that an unfalsifiable step?",
 DIR+" Levin's 2025 'Ingressing Minds' preprint proposes a latent space of patterns 'ingressing' into physical systems; critics call it metaphysics. [Revision: preprint versions 2025–2026; checked 2026-12-02.]","star",[
 ("real","A real latent space","Surprising competencies with no history of selection point to patterns not set by genes or environment.",["Bots show unselected abilities","Mathematics already has such patterns","It motivates a research roadmap"],NS,"A full genetic and environmental account of every unselected competency.",K("levin2025")),
 ("meta","A useful metaphor","Talk of a pattern space can guide research without metaphysical commitment.",["Heuristic value","Avoids premature reduction","Keeps options open"],NS,"Evidence that the metaphor misleads experimental design.",KNONE),
 ("unf","Unfalsifiable","It adds a non-physical cause that no experiment could rule out.",["No mechanism of 'ingression'","Emergence explains surprise","Same objections as dualism"],NS,"A test the hypothesis could fail.",JAEG),
 ],[R_LEV,R_PHB])
# ---------- Xenobots and Anthrobots ----------
t("cat-synth","What Are Xenobots?","Are xenobots, self-assembled constructs of frog cells, new organisms, machines, or just frog tissue behaving normally?",
 DIR+" Xenobots were introduced in 2020 as AI-designed 'reconfigurable organisms'.","gear",[
 ("org","New organisms","They are novel living forms with their own behaviours.",["They move, heal and replicate in new ways","No genetic change was needed","Their behaviour was not selected for"],NS,"Evidence that every xenobot behaviour is normal embryonic epithelium behaviour.",K("kriegman2020","blackiston2021")),
 ("mach","Living machines","They are biological machines designed for tasks.",["Designed for function","Built with a construction toolkit","Engineering frames help control them"],NS,"Evidence that design contributes little to their behaviour.",K("kriegman2020","bongard2021")),
 ("tissue","Frog tissue","They are clumps of frog skin cells doing what such cells do.",["Cilia-driven motion is normal for this tissue","'Organism' and 'robot' are hype","No new genome"],NS,"Behaviours the parent tissue never shows in any context.",K("coghlan2020")),
 ],[R_LEV,R_SYN])
t("cat-synth","Kinematic Self-Replication","Did xenobots that push loose cells into new bots show a new form of replication, or is that aggregation, not replication?",
 DIR+" A 2021 study reported 'kinematic self-replication', a form not seen in any organism.","link",[
 ("new","A new form of replication","Bots built functional copies by moving cells, a new mode of reproduction.",["Copies were functional and could repeat it","It arose in days, not by evolution","AI design extended it"],KRIE,"Evidence that the copies are not functional or cannot continue the cycle.",K("kriegman2021")),
 ("agg","Aggregation","Herding cells into clumps is assembly, not reproduction.",["The copies come from other embryos' cells","Cycles die out quickly","'Replication' is a loaded word"],NS,"Sustained multi-generation replication without human supply of cells.",KNONE),
 ],[R_SYN])
t("cat-synth","Anthrobots and Repair","Do anthrobots, self-assembled from adult human airway cells, point toward therapies such as repairing tissue, or is that premature?",
 DIR+" Anthrobots induced repair of scratches in neural cell sheets in a dish. [Revision: 2025 life-cycle paper added epigenetic-age and transcriptome findings; this run found no in-vivo or clinical test, checked 2026-12-02.]","heart",[
 ("ther","A path to therapy","Patient-derived bots could deliver repair without genetic engineering.",["Made from a patient's own cells","Induced neural repair in vitro","No transgenes or scaffolds"],GUMU,"Failure to show any benefit in living tissue or animals.",K("gumuskaya2024","gumuskaya2025")),
 ("prem","Premature","A dish result is far from a therapy.",["Only in vitro","Mechanism of repair unknown","Safety untested"],NS,"Replicated in-vivo repair with acceptable safety.",KNONE),
 ],[R_SYN])
t("cat-synth","Who Designed the Bots?","Was the key work in xenobots done by the AI design pipeline, by the cells' own competency, or by both?",
 DIR+" Early coverage stressed AI design; later work stresses cells' self-assembly.","gear",[
 ("ai","AI design","Evolutionary algorithms found designs humans would not.",["Designs were found in simulation","Transferable to living cells","Automation scales"],NS,"Evidence that undesigned constructs perform as well.",K("kriegman2020")),
 ("cells","The cells' competency","The cells' own ability to self-assemble did most of the work.",["Bots self-assemble without sculpting","Anthrobots needed no design","Unselected abilities appear anyway"],NS,"Evidence that designed shapes outperform self-assembled ones by a wide margin.",K("blackiston2021","gumuskaya2024")),
 ("both","Both","Design and competency work together.",["AI picks among what cells can do","Cells fill in details","Credit is shared"],NS,"Evidence that one contributes nothing.",K("kriegman2021")),
 ],[R_SYN])
t("cat-synth","Moral Status of Engineered Living Constructs","Do xenobots, anthrobots and similar constructs deserve moral consideration?",
 DIR+" Ethicists ask what is owed to engineered living constructs that may have basal cognition but no nervous system.","scale",[
 ("none","Not without sentience","No nervous system, no sentience, no moral status of their own.",["Moral status tracks sentience","No evidence of feeling","Over-caution would block research"],NS,"Evidence of sentience-like states in such constructs.",KNONE),
 ("some","Some consideration","As living, goal-directed agents they merit some consideration.",["Agency may matter morally","Basal cognition blurs the line","Respect for life"],NS,"A principled argument that agency without sentience carries no moral weight.",K("coghlan2020")),
 ("prec","Precaution as they grow complex","Little is owed now, but rules should anticipate more complex constructs.",["Complexity may increase","Ethics should lead, not lag","Precedent from organoid ethics"],NS,"Evidence that complexity is capped well below concern.",K("coghlan2020")),
 ],[R_BIOE])
t("cat-synth","Governing Synthetic Organisms","Do novel synthetic living constructs need new oversight, or do existing biosafety and research-ethics rules suffice?",
 DIR+" Self-replicating or human-derived constructs raise questions for biosafety committees and regulators. Mapped, not ruled on.","shield",[
 ("new","New oversight","Novel constructs need dedicated review and reporting.",["Self-replication is new","Human-derived bots raise consent questions","Public trust needs visible rules"],NS,"Evidence that existing committees handle such constructs well.",K("coghlan2020")),
 ("exist","Existing rules suffice","Biosafety and research-ethics rules already cover them.",["They cannot survive outside the lab","Committees already review novel cell work","New rules could chill research"],NS,"A construct that escapes existing categories or containment.",KNONE),
 ],[R_BIOE],risk=True)
# ---------- Weighing the Evidence ----------
t("cat-crit","Paradigm Shift or Oversold?","Is Levin's programme a paradigm shift in biology, solid findings with oversold interpretation, or mostly hype?",
 DIR+" The work draws wide interest and sharp criticism; the dispute is often about interpretation, not data.","scale",[
 ("shift","A paradigm shift","It changes how biology understands form, cognition and medicine.",["New results across regeneration, cancer and bots","New tools and models","Cross-disciplinary uptake"],NS,"A decade of findings that fail to replicate or to yield therapies.",K("levin2022","levin2023")),
 ("over","Solid findings, oversold interpretation","Many experiments are sound; the cognitive and metaphysical reading outruns them.",["Interpretations are 'key-sketches' not yet earned","Mind words do no extra work","Media amplify the strong claims"],NS,"Predictions that only the strong interpretation makes, confirmed.",K("rorot2026","fabregas2025")+"; "+JAEG),
 ("hype","Mostly hype","The claims far outrun the evidence.",["Few independent replications","Popular reach exceeds peer acceptance","Unfalsifiable framing"],NS,"Independent replication of the central findings.",KNONE),
 ],[R_LEV,R_BIO])
t("cat-crit","Replicating the Bioelectric Findings","Have the central bioelectric and basal-cognition findings been independently replicated enough, or do they need more work from other labs?",
 DIR+" Many headline results come from one lab network; other labs work on ion channels in development.","search",[
 ("enough","Enough support","Independent work on ion channels in development and cancer supports the core claims.",["Other labs show ion-channel roles in patterning","Channelopathies affect human development","Convergent evidence"],NS,"Failed independent replications of headline results.",K("bates2015","levin2014")),
 ("more","More needed","Headline results need independent, preregistered replication.",["Many results from one network","Interpretation-heavy designs","Small samples in some studies"],NS,"Published independent replications of the planarian and regeneration results.",K("rorot2026")),
 ],[R_BIO])
t("cat-crit","Does Basal Cognition Mean Basal Experience?","If cells have cognition, do they also have some experience, or can there be cognition without experience, or can we not tell?",
 DIR+" This joins Levin's programme to the classic consciousness questions below.","eye",[
 ("yes","Some experience","Where there is cognition there is likely some experience, however faint.",["Continuity of mechanism suggests continuity of experience","Panpsychist arguments","Avoids a magic threshold"],NS,"A principled account of why cognition at small scales lacks experience.",K("levin2022")),
 ("no","Cognition without experience","Cells can process information without anything being felt.",["Experience needs specific neural architecture","Most brain processing is unconscious","Plants and cells lack marks of consciousness"],MALL,"Evidence of experiential markers in non-neural systems.",K("mallatt2021","godfreysmith2020")),
 ("unk","We cannot tell","There is no current way to settle it.",["No accepted test for experience","Theories disagree","Behaviour underdetermines experience"],NS,"An accepted, validated test of experience in non-human systems.",KNONE),
 ],[R_CON])
t("cat-crit","Are Organisms Machines?","Are living things machines in a new sense, not machines at all, or is the machine metaphor useful but limited?",
 DIR+" Bongard and Levin argue for updating the machine metaphor; organicists argue the cell is not a machine.","gear",[
 ("new","Machines in a new sense","Modern machines learn and adapt; living things fit an updated machine concept.",["Machine behaviour science has changed","Engineering tools work on cells","Removes the life/machine gap"],NS,"A feature of life no machine concept can include.",K("bongard2021")),
 ("not","Not machines","Organisms are self-making processes, not machines.",["Cells are processes, not fixed parts","Machine metaphors mislead research","Agency is intrinsic, not designed"],NS,"Evidence that machine models capture cell behaviour fully.",K("nicholson2019")),
 ("lim","Useful but limited","The metaphor helps for some questions and misleads for others.",["Pragmatic use","Different questions need different models","Metaphors have costs"],NS,"Evidence that one framing always wins.",K("bongard2021","nicholson2019")),
 ],[R_PHB])
# ---------- Kept classic topics (unchanged text from the blind 2026-12-01 version) ----------
t("cat-classic","The Hard Problem","Is there a 'hard problem' of why physical processes give rise to experience, or is it an illusion, or one that science is already dissolving?",
 "How this question is answered decides what a theory of consciousness must explain at all.","brain",[
 ("real","A real hard problem","Explaining functions leaves open why any of it is felt; experience is not captured by structure and dynamics.",
  ["Every functional story seems compatible with no experience","Conceivability of zombies shows a gap","Most philosophers accept the problem"],
  PP_HARD,"A functional account that leaves nobody, on reflection, asking 'but why is it felt?'.",
  "Chalmers (1995, *J. Conscious. Stud.* 2(3), 200) 'Facing up to the problem of consciousness'; Nagel (1974, *Philos. Rev.* 83, 435) 'What is it like to be a bat?'."),
 ("illusion","The problem is an illusion","We are built to represent our states as having ineffable qualities; explain that representation and nothing is left over.",
  ["Introspection is unreliable","The 'meta-problem' of why we think there is a hard problem is tractable","Qualia talk resists clear definition"],
  NS,"A demonstration that the illusion story itself presupposes experience it cannot explain.",
  "Frankish (2016, *J. Conscious. Stud.* 23(11–12), 11) 'Illusionism as a theory of consciousness'; Dennett (1991) *Consciousness Explained*."),
 ("explained","Science will dissolve it","As with 'life', the mystery will fade as the real problems of consciousness are explained piece by piece.",
  ["Vitalism dissolved without a single 'hard' answer","Neural correlates are accumulating","Predictive and workspace models explain more each decade"],
  NS,"Decades of detailed neural explanation that leave the felt quality untouched.",
  "Seth (2021) *Being You*; Churchland (1986) *Neurophilosophy*."),
 ],[R_CON,R_ASKP])
t("cat-classic","Leading Scientific Theories","Which family of theories best explains consciousness: global workspace, integrated information, or higher-order theories?",
 "Funding, experiments and claims about AI and patients depend on which theory is taken seriously.","target",[
 ("gwt","Global workspace","Consciousness is information broadcast widely across the brain, with prefrontal 'ignition'.",
  ["Explains access and reportability","Ignition signatures are found in masking studies","Fits attention and working memory"],
  COG,"Robust conscious experience with no broadcast or frontal involvement.",
  "Baars (1988) *A Cognitive Theory of Consciousness*; Dehaene & Naccache (2001, *Cognition* 79, 1); Cogitate Consortium (2025, *Nature*)."),
 ("iit","Integrated information","Consciousness is integrated information (Φ), a property of a system's causal structure, centred on posterior cortex.",
  ["Starts from the properties of experience itself","Explains why the cerebellum is not conscious","Gives a quantity in principle"],
  IITL,"Failure of IIT's core predictions in further adversarial tests.",
  "Tononi (2004, *BMC Neurosci.* 5, 42); Albantakis et al. (2023, *PLoS Comput. Biol.* 19, e1011465) 'IIT 4.0'."),
 ("hot","Higher-order theories","A state is conscious when the brain represents itself as being in it; metacognition is key.",
  ["Explains blindsight (processing without awareness)","Links consciousness to confidence and metacognition","Fits prefrontal lesion data"],
  NS,"Conscious experience with the higher-order (prefrontal) system knocked out.",
  "Rosenthal (2005) *Consciousness and Mind*; Lau & Rosenthal (2011, *Trends Cogn. Sci.* 15, 365); Brown, Lau & LeDoux (2019, *Trends Cogn. Sci.* 23, 754)."),
 ],[R_NEURO,R_CON])
t("cat-classic","Panpsychism","Is consciousness a fundamental and widespread feature of matter, present in some form even in particles?",
 "Panpsychism has moved from fringe to serious debate, with knock-on views about AI, animals and physics.","spark",[
 ("pan","Panpsychism is a live option","Experience is the intrinsic nature of matter; it avoids both dualism and the hard problem.",
  ["Physics describes only structure","Emergence of experience from none seems magic","It is parsimonious about kinds"],
  NS,"A solution to the 'combination problem' that is no better than physicalism's explanatory gap.",
  "Strawson (2006, *J. Conscious. Stud.* 13(10–11), 3) 'Realistic monism'; Goff (2019) *Galileo's Error*."),
 ("nopan","Panpsychism is implausible","It multiplies minds without evidence and cannot explain how micro-experiences combine.",
  ["The combination problem","It is untestable","It attributes mind to things showing no sign of it"],
  NS,"A testable panpsychist prediction that is borne out.",
  "James (1890) *The Principles of Psychology*, ch. 6 (the combination objection); Goff (2009) 'Why panpsychism doesn't help us explain consciousness', *Dialectica* 63, 289."),
 ],[R_CON,R_ASKP])
t("cat-classic","Measuring Consciousness in Patients","Can we reliably measure whether a non-responsive patient is conscious?",
 "Decisions to continue or withdraw care depend on the answer.","chart",[
 ("meas","Yes, with new tools","Brain imaging, EEG and complexity indices can detect consciousness the bedside misses.",
  ["Covert command-following is found in a quarter of unresponsive patients","Perturbational complexity separates conscious from unconscious states","Guidelines now recommend multimodal assessment"],
  BODIEN,"High rates of false positives in patients later shown to be unconscious.",
  "Owen et al. (2006, *Science* 313, 1402); Casali et al. (2013, *Sci. Transl. Med.* 5, 198ra105) perturbational complexity index; Bodien et al. (2024, *NEJM* 391, 598)."),
 ("nomeas","Not yet reliable","Tests are inconsistent across sites, a negative result proves nothing, and families may be misled.",
  ["Methods differ between centres","No gold standard exists","Negative tests are uninterpretable"],
  NS,"Standardised tests validated against outcome across many centres.",
  "Giacino et al. (2018, *Neurology* 91, 450) AAN practice guideline on disorders of consciousness (calls for caution and multimodal assessment)."),
 ],[R_NEURO,R_BIOE])
t("cat-classic","Free Will","Do we have free will: compatible with determinism, requiring indeterminism, or not at all?",
 "Blame, punishment and self-understanding rest on the answer.","gear",[
 ("compat","Compatibilism","Free will is acting from one's own reasons without coercion, which is compatible with determinism.",
  ["Explains why we hold people responsible","Determinism doesn't make deliberation idle","Majority view among philosophers"],
  PP_FREE,"A compelling argument that responsibility needs the ability to do otherwise in an undetermined sense.",
  "Frankfurt (1971, *J. Philos.* 68, 5) 'Freedom of the will and the concept of a person'; Dennett (1984) *Elbow Room*."),
 ("libert","Libertarian free will","Real freedom needs choices not fixed by prior causes.",
  ["We experience open alternatives","Compatibilist freedom seems too thin","Physics is not deterministic"],
  NS,"A demonstration that indeterminism adds only randomness, not control.",
  "Kane (1996) *The Significance of Free Will*; O'Connor (2000) *Persons and Causes*."),
 ("none","No free will","Our choices are products of causes we did not choose; desert-based blame should go.",
  ["Luck goes all the way down","Neuroscience shows prior causes","Abandoning desert would make justice more humane"],
  NS,"A conception of free will that survives the manipulation arguments.",
  "Pereboom (2001) *Living Without Free Will*; Sapolsky (2023) *Determined*; Caruso (2021) *Rejecting Retributivism*."),
 ],[R_FW,R_ASKP])
t("cat-classic","Personal Identity","What makes you the same person over time: psychological continuity, the living body, or nothing at all?",
 "Answers affect views on dementia, advance directives, uploading and self-interest.","repeat",[
 ("psych","Psychological continuity","You are the same person if memory, character and intentions are continuous.",
  ["Memory and personality are what we care about","Brain-transplant intuitions","The most popular philosophical view"],
  PP_ID,"Cases where psychological continuity is preserved but we judge the person gone.",
  "Locke (1694) *Essay*, II.xxvii; Parfit (1984) *Reasons and Persons*."),
 ("bio","The living organism","You are a human animal, and you persist as long as that organism lives.",
  ["You were once a fetus without psychology","Avoids duplication puzzles","Fits biology"],
  NS,"A case where the organism survives but the person does not.",
  "Olson (1997) *The Human Animal*; Snowdon (2014) *Persons, Animals, Ourselves*."),
 ("noself","There is no enduring self","The self is a construction; nothing deep persists, and that is liberating.",
  ["Introspection finds no self, only experiences","Buddhist anattā","Self-models in the brain"],
  NS,"A stable, introspectively accessible self.",
  "Hume (1739) *Treatise*, I.iv.6; Metzinger (2003) *Being No One*."),
 ],[R_ASKP,R_CON])
t("cat-minds","Could AI Be Conscious?","Could artificial systems be conscious: soon, in principle only, or never?",
 "Companies, regulators and users are already acting on answers to this question.","robot",[
 ("soon","Possibly soon","Systems meeting the computational indicators of consciousness could be built in years, not decades.",
  ["Leading theories are computational","Indicator-based assessments find no obvious technical barrier","Capabilities are advancing fast"],
  BUTLIN,"A theory-neutral reason why the indicators are insufficient in silicon.",
  "Chalmers (2023, arXiv 2303.07103; *Boston Review*) 'Could a large language model be conscious?'; Butlin, Long et al. (2023, arXiv 2308.08708)."),
 ("principle","Possible in principle, not current","Nothing rules out machine consciousness, but present models lack the architecture and evidence for it.",
  ["Current models lack recurrence, embodiment or a unified agent","Behavioural evidence is contaminated by training on human text","Experts and reports agree no current system is conscious"],
  NS,"A current system that meets the indicators under independent assessment.",
  "Butlin, Long et al. (2023, arXiv 2308.08708) 'Consciousness in Artificial Intelligence'; Shanahan, McDonell & Reynolds (2023, *Nature* 623, 493)."),
 ("never","Never: computation is not enough","Consciousness depends on biology, life or specific causal powers that digital computation lacks.",
  ["Simulation of a storm is not wet","Consciousness may require living, self-maintaining systems","IIT predicts digital computers have negligible Φ"],
  NS,"A demonstration that biological substrate makes no difference to any indicator of consciousness.",
  "Searle (1980, *Behav. Brain Sci.* 3, 417) 'Minds, brains, and programs'; Seth (2025, *Behav. Brain Sci.* 49, e315) 'Conscious artificial intelligence and biological naturalism'."),
 ],[R_SING,R_CON])
t("cat-minds","AI Welfare","Should AI developers take steps now to protect the possible welfare of AI systems?",
 "Some labs have begun to act on model welfare, which raises questions of priority, cost and public confusion.","shield",[
 ("act","Take precautions now","Given real uncertainty, low-cost steps to avoid possible suffering in AI are prudent.",
  ["Moral catastrophe if we wrongly deny sentience","Steps can be cheap","Better to prepare policies before they are needed"],
  AIWEL,"Strong evidence that no current or near-future architecture could be a welfare subject.",
  "Long, Sebo et al. (2024, arXiv 2411.00986) 'Taking AI welfare seriously'; Anthropic (2025) 'Exploring model welfare' (company statement)."),
 ("wait","Premature and distracting","Welfare talk for chatbots misleads the public, distracts from human harms and serves marketing.",
  ["No evidence of sentience","It fuels unhealthy attachment","Human and animal welfare are neglected"],
  NS,"Credible evidence that a system has states of the kind that matter morally.",
  "Suleyman (2025) 'We must build AI for people; not to be a person' (company executive essay, labelled); Bender et al. (2021, FAccT) 'On the dangers of stochastic parrots'."),
 ],[R_SING,R_BIOE])
t("cat-minds","Substrate Independence","Does consciousness depend only on functional organisation, whatever it is made of?",
 "This is the principle on which machine consciousness and uploading stand or fall.","chip",[
 ("func","Only organisation matters","Any system with the right functional organisation would be conscious, whatever its material.",
  ["The fading-qualia argument","Multiple realisability of mental states","No known special property of carbon"],
  NS,"A difference in experience between functionally identical systems.",
  "Putnam (1967) 'Psychological predicates'; Chalmers (1995) 'Absent qualia, fading qualia, dancing qualia'."),
 ("subst","The substrate matters","Consciousness may depend on biological properties such as metabolism, life or specific causal powers.",
  ["The brain is not a digital computer","Life and mind may be continuous","Causal structure, not just function, may matter"],
  NS,"A non-biological system shown to have experience.",
  "Searle (1992) *The Rediscovery of the Mind*; Thompson (2007) *Mind in Life*; Godfrey-Smith (2016, *J. Philos.* 113, 481) 'Mind, matter, and metabolism'."),
 ],[R_CON,R_ASKP])
t("cat-minds","Do Fish Feel Pain?","Do fish consciously feel pain, or only react to harmful stimuli without experience?",
 "Tens of billions of fish are caught or farmed each year, so the answer has huge welfare stakes.","drop",[
 ("pain","Fish feel pain","Fish show nociceptors, learned avoidance and trade-offs that, in mammals, would count as pain.",
  ["Nociceptors in trout","Analgesics reverse pain behaviour","Motivational trade-offs, not just reflexes"],
  NYD,"Evidence that all such behaviour persists without any brain processing.",
  "Sneddon, Braithwaite & Gentle (2003, *Proc. R. Soc. B* 270, 1115); Sneddon, Elwood, Adamo & Leach (2014, *Anim. Behav.* 97, 201) 'Defining and assessing animal pain'."),
 ("nopain","Not shown: no cortex, no felt pain","Fish lack the neocortical structures that support felt pain; behaviour can be non-conscious nociception.",
  ["No neocortex","Nociception is not pain","Behaviour can be explained without feelings"],
  NS,"Evidence of a fish brain structure doing what cortex does for pain.",
  "Key (2016, *Animal Sentience* 3(1)) 'Why fish do not feel pain'; Rose et al. (2014, *Fish Fish.* 15, 97) 'Can fish really feel pain?'."),
 ],[R_NEURO,R_BIOE])
t("cat-minds","Invertebrate Sentience","Should crabs, lobsters, octopuses and insects be treated as possibly sentient?",
 "Laws in several countries now protect some invertebrates, while insects are farmed in rising numbers.","star",[
 ("sent","Treat them as possibly sentient","Where there is a realistic possibility of sentience, precaution should apply.",
  ["Evidence reviews on cephalopods and decapods","Bees show play-like behaviour","Precaution costs little relative to the risk"],
  LSE,"Clear evidence that invertebrate behaviour is purely reflexive.",
  "Birch et al. (2021) *Review of the Evidence of Sentience in Cephalopod Molluscs and Decapod Crustaceans* (LSE); Birch (2024) *The Edge of Sentience*."),
 ("nosent","Evidence too weak to act on","Behavioural criteria are too permissive; acting on bare possibility would paralyse farming and research.",
  ["Simple nervous systems","Criteria are easy to satisfy","Costs to fisheries and food are large"],
  NS,"Strong evidence of felt states in insects.",
  KNONE),
 ],[R_BIOE,R_NEURO])
t("cat-minds","Which Animals Are Conscious?","How widely should we attribute consciousness: mammals and birds only, or all vertebrates and many invertebrates?",
 "Attributions of consciousness decide which animals law and research protect.","leaf",[
 ("wide","Widely: all vertebrates, many invertebrates","There is at least a realistic possibility of consciousness across vertebrates and in many invertebrates.",
  ["Shared brain structures and behaviour","Evolutionary continuity","Expert declarations"],
  NYD,"Evidence that markers in fish or insects have non-conscious explanations.",
  "New York Declaration on Animal Consciousness (2024); Low et al. (2012) *The Cambridge Declaration on Consciousness*."),
 ("narrow","Narrowly: confident only for mammals and birds","Strong evidence exists only for mammals and birds; elsewhere uncertainty is too great to assert.",
  ["Markers are weaker in fish and insects","Behavioural evidence can mislead","Declarations are not data"],
  NS,"Strong neural and behavioural evidence in a non-mammal, non-bird group.",
  KNONE),
 ],[R_BIOE,R_NEURO])
t("cat-minds","Brain Organoids","Could lab-grown brain organoids become conscious, and should research be limited now?",
 "Organoids are becoming more complex and are connected to animals and computers.","flask",[
 ("limit","Plan limits now","Organoids may one day develop morally relevant states; oversight should be built in advance.",
  ["Complexity is growing","Precaution is cheap now","Public trust"],
  NS,"Strong evidence that organoids cannot in principle become conscious.",
  "Lavazza & Massimini (2018, *J. Med. Ethics* 44, 606) 'Cerebral organoids: ethical issues and consciousness assessment'."),
 ("proceed","Proceed under current rules","Current organoids lack the structure for consciousness; extra rules would slow valuable research.",
  ["No evidence of consciousness","Medical benefits","Existing review is adequate"],
  NASEM,"An organoid with signs of consciousness.",
  "National Academies (2021) *The Emerging Field of Human Neural Organoids, Transplants, and Chimeras*; ISSCR (2021) *Guidelines for Stem Cell Research and Clinical Translation*."),
 ],[R_BIOE,R_NEURO])
t("cat-minds","Is Sentience What Matters Morally?","Is the capacity for conscious experience the basis of moral status?",
 "This links consciousness science to how we treat animals, patients and AI.","seal",[
 ("sent","Sentience is the key","What matters morally is whether a being can feel; that is why animals count.",
  ["Suffering matters wherever it occurs","Clear criterion","Grounds animal protection"],
  NS,"A being that clearly matters morally while lacking sentience.",
  "Singer (1975) *Animal Liberation*; Bentham (1789) *Introduction to the Principles of Morals and Legislation*, ch. 17."),
 ("other","Other grounds also matter","Moral status also rests on agency, life, relationships or rationality, not just feeling.",
  ["Agency without felt states may matter","Ecosystems and future people","Some views give special weight to persons"],
  NS,"A reduction of all these grounds to sentience.",
  "Korsgaard (2018) *Fellow Creatures*; Kagan (2019) *How to Count Animals, More or Less*."),
 ],[R_ASKP,R_BIOE])
