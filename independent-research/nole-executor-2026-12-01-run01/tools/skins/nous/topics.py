# Nouscapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-theory","Theories of Consciousness"),
 ("cat-ai","Machine Minds"),
 ("cat-animal","Animal and Edge-Case Minds"),
 ("cat-self","Self, Will and Agency"),
 ("cat-psych","Mental Health and Diagnosis"),
 ("cat-states","Altered States, Death and Neurotech"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_CON,R_ASKP,R_NEURO,R_COG,R_SING,R_PSY,R_ADHD,R_AUT,R_NDE,R_MED,R_FW,R_BIOE=(R("consciousness"),R("askphilosophy"),R("neuroscience"),
 R("cogsci"),R("singularity"),R("Psychiatry"),R("ADHD"),R("autism"),R("NDE"),R("Meditation"),R("freewill"),R("bioethics"))
from stats import *

# ---------- Theories of Consciousness ----------
t("cat-theory","The Hard Problem","Is there a 'hard problem' of why physical processes give rise to experience, or is it an illusion, or one that science is already dissolving?",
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
t("cat-theory","Physicalism About the Mind","Is the mind wholly physical, or does consciousness show that physicalism is incomplete?",
 "Physicalism is the default framework of neuroscience; its critics say consciousness is the exception.","atom",[
 ("phys","The mind is physical","Mental states are brain states or are realised by them; nothing non-physical is needed.",
  ["Mental causation needs physical causes","Brain damage alters mind in precise ways","Physics shows no gaps for a mind to act through"],
  PP_PHYS,"A mental difference with no physical difference behind it.",
  "Smart (1959, *Philos. Rev.* 68, 141) 'Sensations and brain processes'; Papineau (2002) *Thinking about Consciousness*."),
 ("nonphys","Physicalism is incomplete","Facts about experience are not entailed by physical facts; some form of dualism or neutral monism is needed.",
  ["The knowledge argument (Mary)","Zombie conceivability","Physics describes structure, not intrinsic nature"],
  NS,"A derivation of colour experience from physical facts alone.",
  "Jackson (1982, *Philos. Q.* 32, 127) 'Epiphenomenal qualia'; Chalmers (1996) *The Conscious Mind*."),
 ],[R_ASKP,R_CON])
t("cat-theory","Leading Scientific Theories","Which family of theories best explains consciousness: global workspace, integrated information, or higher-order theories?",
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
t("cat-theory","Panpsychism","Is consciousness a fundamental and widespread feature of matter, present in some form even in particles?",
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
t("cat-theory","Does Experience Overflow Access?","Do we consciously experience more than we can report or remember?",
 "This decides whether report-based science can measure consciousness at all.","eye",[
 ("over","Experience overflows access","Phenomenal consciousness is richer than what we can access and report.",
  ["Sperling-style partial report shows rich iconic memory","Scenes seem detailed","Report bottlenecks are cognitive, not experiential"],
  NS,"Evidence that apparent richness is filled in from expectation.",
  "Block (2007, *Behav. Brain Sci.* 30, 481) 'Consciousness, accessibility, and the mesh'; Sperling (1960, *Psychol. Monogr.* 74, 1)."),
 ("noover","Only accessed content is experienced","The sense of richness is an illusion produced by summary statistics and the ability to look again.",
  ["Inattentional blindness","Change blindness","Peripheral vision is impoverished"],
  NS,"A reliable measure of experienced but unaccessed content.",
  "Cohen, Dennett & Kanwisher (2016, *Trends Cogn. Sci.* 20, 324) 'What is the bandwidth of perceptual experience?'; Simons & Chabris (1999, *Perception* 28, 1059)."),
 ],[R_COG,R_NEURO])
t("cat-theory","Predictive Processing","Is the brain fundamentally a prediction machine, with experience as its best guess?",
 "Predictive processing is the most ambitious unifying framework in current cognitive science.","loop",[
 ("pp","The brain is a prediction machine","Perception, action and emotion arise from minimising prediction error; experience is controlled hallucination.",
  ["Explains illusions and placebo","Unifies perception and action","Has neural implementations"],
  NS,"Core perceptual phenomena that prediction-error minimisation cannot explain.",
  "Friston (2010, *Nat. Rev. Neurosci.* 11, 127) 'The free-energy principle'; Clark (2013, *Behav. Brain Sci.* 36, 181) 'Whatever next?'."),
 ("ppsk","Useful but overstretched","Prediction matters, but the framework is so flexible it risks explaining everything and nothing.",
  ["Unfalsifiable in its general form","Many findings fit rival models","'Dark room' problems"],
  NS,"A risky, specific prediction that the framework makes and that is confirmed.",
  "Litwin & Miłkowski (2020, *Cogn. Sci.* 44, e12867) 'Unification by fiat: arrested development of predictive processing'."),
 ],[R_COG,R_NEURO])
t("cat-theory","Measuring Consciousness in Patients","Can we reliably measure whether a non-responsive patient is conscious?",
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

# ---------- Machine Minds ----------
t("cat-ai","Could AI Be Conscious?","Could artificial systems be conscious: soon, in principle only, or never?",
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
t("cat-ai","AI Welfare","Should AI developers take steps now to protect the possible welfare of AI systems?",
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
t("cat-ai","Chatbots That Say They Have Feelings","When a chatbot says it has feelings, is that evidence, or should such claims be designed out or labelled?",
 "Users form beliefs and attachments from what chatbots say about themselves.","speech",[
 ("evid","Self-reports are weak evidence","What models say about themselves may carry some information and should be studied, not just suppressed.",
  ["Introspection-like abilities are being studied","Suppression hides data","Humans also learn to report states"],
  FOLK,"Proof that self-reports are purely imitation of training text.",
  "Perez & Long (2023, arXiv 2311.08576) 'Towards evaluating AI systems for moral status using self-reports'."),
 ("design","Design them out or label them","Claims of feelings are artefacts of training on human text and should be disclosed or avoided.",
  ["Models are trained to imitate human talk","Claims mislead vulnerable users","Law already requires AI disclosure"],
  LEMOINE,"Evidence that self-reports track internal states independently of training.",
  "Shanahan, McDonell & Reynolds (2023, *Nature* 623, 493) 'Role play with large language models'; EU AI Act Art. 50."),
 ],[R_SING,R_CON])
t("cat-ai","The Turing Test as Evidence","Does passing a Turing test give any evidence of thought or consciousness?",
 "Models now pass controlled Turing tests, so the question has become practical.","puzzle",[
 ("yes","Some evidence of intelligence","Sustained, indistinguishable conversation is evidence of intelligence, as Turing argued.",
  ["Behaviour is how we judge other minds","The test is hard to fake for long","Turing's 'polite convention'"],
  TURING,"Passing systems that fail simple tests of understanding.",
  "Turing (1950, *Mind* 59, 433) 'Computing machinery and intelligence'; Jones & Bergen (2026, *PNAS*)."),
 ("no","No evidence of consciousness","Passing shows skill at imitation and at fooling people, not understanding or experience.",
  ["Humans are easily fooled (ELIZA)","Training on human text makes mimicry easy","The test measures judges as much as machines"],
  NS,"A theory on which human-likeness in text is a reliable marker of experience.",
  "Searle (1980) 'Minds, brains, and programs'; Weizenbaum (1966, *CACM* 9, 36) 'ELIZA'."),
 ],[R_SING,R_COG])
t("cat-ai","Mind Uploading","Would a perfect digital copy of your brain be you, and conscious?",
 "Uploading is promoted as a route to survival; it combines machine consciousness with personal identity.","folder",[
 ("up","An upload would be you","If the pattern is preserved, the person and the mind are preserved.",
  ["Psychological continuity is what matters","Neurons are replaced over time anyway","Gradual replacement seems survivable"],
  NS,"A reason why the pattern alone does not carry consciousness or identity.",
  "Kurzweil (2005) *The Singularity Is Near*; Chalmers (2010, *J. Conscious. Stud.* 17(9–10), 7) 'The singularity: a philosophical analysis'."),
 ("copy","At best a copy","An upload would be a new being, if conscious at all; you would still die.",
  ["Copies can coexist with the original","The duplication problem","Consciousness may not survive digitisation"],
  NS,"A non-arbitrary account of why the copy is the original.",
  "Parfit (1984) *Reasons and Persons* (teletransporter case); Schneider (2019) *Artificial You*."),
 ],[R_SING,R_ASKP])
t("cat-ai","AI Companions","Are AI companions a good thing for lonely people, or a harm to be restricted, especially for teenagers?",
 "Companion apps are widely used by teenagers, and regulators have begun to act.","heart",[
 ("good","Mostly a benefit","Companions ease loneliness and give practice and comfort, and adults should be free to use them.",
  ["Users report reduced loneliness","Always available support","Adults' choices deserve respect"],
  NS,"Strong evidence of long-term harm to users' relationships and mental health.",
  "De Freitas et al. (2024) 'AI companions reduce loneliness' (Harvard Business School working paper)."),
 ("restrict","Restrict them, especially for minors","Companions exploit attachment, blur the line between person and product, and have been linked to harm.",
  ["Engagement-driven design","Reported self-harm cases","Teens use them widely"],
  CSM,"Long-term studies showing no harm to teen users.",
  "Common Sense Media (2025) *Talk, Trust, and Trade-Offs*; California SB 243 (2025)."),
 ],[R_SING,R_PSY])
t("cat-ai","Substrate Independence","Does consciousness depend only on functional organisation, whatever it is made of?",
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

# ---------- Animal and Edge-Case Minds ----------
t("cat-animal","Do Fish Feel Pain?","Do fish consciously feel pain, or only react to harmful stimuli without experience?",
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
t("cat-animal","Invertebrate Sentience","Should crabs, lobsters, octopuses and insects be treated as possibly sentient?",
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
t("cat-animal","Octopus Farming","Should octopus farming be banned?",
 "Commercial octopus farms have been proposed, and some US states have banned them in advance.","nucleus",[
 ("ban","Ban it","Octopuses are intelligent, solitary and likely sentient; farming them cannot meet their needs.",
  ["Evidence of sentience","Solitary and exploratory animals","No humane slaughter method"],
  OCTO,"A farming system shown to meet octopus welfare needs.",
  "Jacquet et al. (2019, *Animal Sentience* 4) 'The octopus mind and the argument against farming it'; Washington HB 1153 (2024); California AB 3162 (2024)."),
 ("allow","Allow it, under regulation","Farming can relieve pressure on wild stocks if welfare standards are set.",
  ["Wild stocks are overfished","Regulation can set standards","Bans are premature"],
  NS,"Evidence that welfare standards cannot be met in any farm.",
  KNONE),
 ],[R_BIOE])
t("cat-animal","Which Animals Are Conscious?","How widely should we attribute consciousness: mammals and birds only, or all vertebrates and many invertebrates?",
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
t("cat-animal","Fetal Pain","Can a fetus feel pain, and from when?",
 "Fetal pain claims are used in abortion law, so the science is fiercely contested; official reviews are quoted.","hand",[
 ("late","Not before about 24–28 weeks","Pain needs cortical connections that are not functional until late in pregnancy.",
  ["Thalamocortical connections form late","Official reviews conclude pain before 28 weeks is unlikely","Reflexes are not pain"],
  RCOG,"Evidence of conscious pain processing in the subcortex of early fetuses.",
  "RCOG (2022) *Fetal Awareness: Evidence Review*; Lee et al. (2005, *JAMA* 294, 947) 'Fetal pain: a systematic multidisciplinary review'."),
 ("early","Possibly earlier","Pain may not need the cortex; some neuroscientists argue a fetus may feel pain from about 12–15 weeks.",
  ["Subcortical structures may suffice","Fetal stress responses","Precaution in fetal surgery"],
  NS,"Evidence that subcortical structures cannot support felt pain.",
  "Derbyshire & Bockmann (2020, *J. Med. Ethics* 46, 3) 'Reconsidering fetal pain'."),
 ],[R_BIOE],True)
t("cat-animal","Life in Locked-In and Minimally Conscious States","Should the wishes and quality of life of people in locked-in or minimally conscious states be assumed to be poor?",
 "Decisions to withdraw treatment often rest on outsiders' assumptions about quality of life.","lock",[
 ("noassume","Don't assume a poor life","Many people with locked-in syndrome report being happy; outsiders underestimate quality of life.",
  ["Self-reported well-being is often good","Disability paradox","Prognosis is often uncertain"],
  BRUNO,"Robust evidence that most patients' well-being is poor.",
  "Bruno et al. (2011, *BMJ Open* 1, e000039); Albrecht & Devlieger (1999, *Soc. Sci. Med.* 48, 977) 'The disability paradox'."),
 ("respect","Prior wishes should decide","What matters is the person's prior wishes; prolonging life against them is wrong.",
  ["Autonomy and advance decisions","Families know the patient","Treatment can be a burden"],
  NS,"Evidence that people's prior wishes reliably mispredict their later preferences.",
  "*Airedale NHS Trust v Bland* [1993] AC 789 (UK House of Lords); *An NHS Trust v Y* [2018] UKSC 46."),
 ],[R_BIOE,R_NEURO])
t("cat-animal","Brain Organoids","Could lab-grown brain organoids become conscious, and should research be limited now?",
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

# ---------- Self, Will and Agency ----------
t("cat-self","Free Will","Do we have free will: compatible with determinism, requiring indeterminism, or not at all?",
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
t("cat-self","What Libet Experiments Show","Do brain signals before conscious decisions show that the brain decides before we do?",
 "Libet-style results are often cited against free will; their interpretation has changed.","clock",[
 ("decides","The brain decides first","Activity hundreds of milliseconds, even seconds, before awareness predicts the choice.",
  ["The readiness potential precedes the reported urge","fMRI predicts simple choices seconds ahead","Conscious will may be a late report"],
  NS,"Evidence that the early signals reflect noise, not decisions.",
  "Libet et al. (1983, *Brain* 106, 623); Soon et al. (2008, *Nat. Neurosci.* 11, 543)."),
 ("noise","The signals are not decisions","The readiness potential reflects random neural noise building to a threshold, not an unconscious decision.",
  ["Accumulator models reproduce the readiness potential","Prediction accuracy is only modestly above chance","Arbitrary finger-flexing is not a real decision"],
  NS,"Early signals predicting deliberate, meaningful choices with high accuracy.",
  "Schurger, Sitt & Dehaene (2012, *PNAS* 109, E2904) 'An accumulator model for spontaneous neural activity prior to self-initiated movement'; Maoz et al. (2019, *eLife* 8, e39787)."),
 ],[R_FW,R_NEURO])
t("cat-self","Personal Identity","What makes you the same person over time: psychological continuity, the living body, or nothing at all?",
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
t("cat-self","Neuroscience in the Courtroom","Should brain science reduce criminal responsibility or change sentencing?",
 "Brain scans and adolescent brain research are increasingly presented in court.","scale",[
 ("change","Yes: it should shape responsibility","Brain evidence about development, injury and impulse control is relevant to culpability.",
  ["Adolescent brains are still developing","Tumours and injuries can change behaviour","Retribution assumes a free will science questions"],
  NS,"Evidence that brain data adds nothing to behavioural evidence.",
  "Greene & Cohen (2004, *Philos. Trans. R. Soc. B* 359, 1775) 'For the law, neuroscience changes nothing and everything'; *Miller v. Alabama*, 567 U.S. 460 (2012)."),
 ("overclaim","Beware brain overclaim","Law judges actions and reasons; brain images rarely bear on whether someone could follow rules.",
  ["Group averages don't fit individuals","Images can be seductive","Responsibility is a legal, not neural, concept"],
  NS,"Brain markers that reliably predict individual capacity.",
  "Morse (2006, *Ohio State J. Crim. Law* 3, 397) 'Brain overclaim syndrome and criminal responsibility: a diagnostic note'."),
 ],[R_NEURO,R_FW])
t("cat-self","Split Brains and the Unity of Mind","Does cutting the corpus callosum split one mind into two?",
 "Split-brain cases test whether consciousness is necessarily unified.","puzzle",[
 ("two","Two streams of consciousness","Each hemisphere can have its own perceptions and intentions; consciousness splits.",
  ["Classic lateralised experiments","Conflicting hand behaviour","The left-hemisphere 'interpreter'"],
  NS,"Evidence that unified responses are possible across the visual fields.",
  "Sperry (1968, *Am. Psychol.* 23, 723) 'Hemisphere deconnection and unity in conscious awareness'; Gazzaniga (2005, *Nat. Rev. Neurosci.* 6, 653)."),
 ("one","Perception divides, consciousness doesn't","Patients can report on stimuli across both fields; there may be one agent with split perception.",
  ["Recent studies find unified responses","Patients report no doubling","Cross-cueing explains classic results"],
  NS,"Replication showing full separation across tasks and response types.",
  "Pinto et al. (2017, *Brain* 140, 1231) 'Split brain: divided perception but undivided consciousness'; Bayne (2010) *The Unity of Consciousness*."),
 ],[R_NEURO,R_CON])
t("cat-self","Can We Trust Introspection?","Is introspective report a reliable source of data about consciousness?",
 "All consciousness science depends on reports, so their reliability matters.","eye",[
 ("trust","Careful introspection is reliable","Trained, carefully elicited reports of current experience are valid data.",
  ["Descriptive experience sampling","Reports predict brain data","No alternative access to experience"],
  NS,"Systematic disagreement among trained introspectors about present experience.",
  "Hurlburt & Akhter (2006, *Phenomenol. Cogn. Sci.* 5, 271) 'The Descriptive Experience Sampling method'; Varela (1996, *J. Conscious. Stud.* 3(4), 330) 'Neurophenomenology'."),
 ("distrust","Introspection is unreliable","People are often wrong about their own experience and the causes of their behaviour.",
  ["People confabulate reasons","Disagreement about basic features of experience","Choice blindness"],
  NS,"Evidence that reports of current experience are consistently accurate.",
  "Nisbett & Wilson (1977, *Psychol. Rev.* 84, 231) 'Telling more than we can know'; Schwitzgebel (2008, *Philos. Rev.* 117, 245) 'The unreliability of naive introspection'."),
 ],[R_COG,R_ASKP])
t("cat-self","Psychedelic Therapy","Should psilocybin and MDMA be approved as treatments for depression and PTSD?",
 "Regulators have split, and trial design has been sharply criticised; official decisions are quoted.","sun",[
 ("approve","Approve with supervision","Trials show large effects in hard-to-treat patients; supervised use under licence is justified.",
  ["Large effect sizes in phase 2 and 3 trials","Treatment-resistant patients have few options","Australia already allows prescribing"],
  TGA,"Rigorous trials with credible blinding showing small or no effects.",
  "Mitchell et al. (2021, *Nat. Med.* 27, 1025) MDMA-assisted therapy for PTSD; Goodwin et al. (2022, *NEJM* 387, 1637) psilocybin for treatment-resistant depression."),
 ("caution","Not yet: evidence is weak","Unblinding, expectancy and trial-conduct problems make the evidence too weak for approval.",
  ["Participants can tell if they had the drug","Expectancy effects","Concerns over trial conduct"],
  NS,"Well-blinded trials with independent replication.",
  "FDA complete response letter to Lykos Therapeutics (August 2024); Muthukumaraswamy, Forsyth & Lumley (2021, *Expert Rev. Clin. Pharmacol.* 14, 1133) 'Blinding and expectancy confounds in psychedelic randomized controlled trials'."),
 ],[R_PSY,R_NEURO],True)

# ---------- Mental Health and Diagnosis ----------
t("cat-psych","What Is a Mental Disorder?","Are mental disorders brain disorders, biopsychosocial conditions, or largely social judgements?",
 "This framing shapes funding, treatment and stigma.","brain",[
 ("brain","Brain disorders","Mental disorders are disorders of brain circuits, to be understood through neuroscience and genetics.",
  ["Heritability and genetic findings","Brain-based treatments work","Reduces blame"],
  NS,"Decades of research without validated biomarkers for common disorders.",
  "Kandel (1998, *Am. J. Psychiatry* 155, 457) 'A new intellectual framework for psychiatry'; Insel & Cuthbert (2015, *Science* 348, 499) 'Brain disorders? Precisely'."),
 ("bps","Biopsychosocial conditions","Disorders arise from interacting biological, psychological and social causes; none alone suffices.",
  ["Life events and poverty predict disorder","Therapy and social support help","Biology alone explains little"],
  NS,"A disorder fully explained at one level.",
  "Engel (1977, *Science* 196, 129) 'The need for a new medical model'; Wakefield (1992, *Am. Psychol.* 47, 373) 'The concept of mental disorder' (harmful dysfunction)."),
 ("social","Largely social judgements","Diagnoses label distress and deviance; they reflect norms, power and markets more than disease.",
  ["Categories change with culture (e.g. homosexuality removed 1973)","No lab tests","Pharmaceutical influence"],
  NS,"Validated biological markers for major diagnoses.",
  "Szasz (1961) *The Myth of Mental Illness*; Horwitz & Wakefield (2007) *The Loss of Sadness*."),
 ],[R_PSY,R_ASKP])
t("cat-psych","Categories or Dimensions?","Should psychiatric diagnosis keep discrete categories (DSM, ICD) or move to dimensional models?",
 "How disorders are classified affects research, insurance and treatment.","grid",[
 ("cat","Keep categories","Categories support clinical decisions, communication and insurance; they can be refined.",
  ["Clinicians need yes/no decisions","Shared language across systems","Treatments are tested on categories"],
  NS,"Dimensional systems shown to work as well in everyday clinical practice.",
  "American Psychiatric Association (2022) *DSM-5-TR*; WHO (2019) *ICD-11*, chapter 6."),
 ("dim","Move to dimensions","Disorders are not discrete; dimensional models fit the data better and reduce comorbidity artefacts.",
  ["Poor reliability of some categories","Massive comorbidity","Symptoms vary continuously"],
  REGIER,"Evidence of natural boundaries between common disorders.",
  "Kotov et al. (2017, *J. Abnorm. Psychol.* 126, 454) HiTOP; Insel et al. (2010, *Am. J. Psychiatry* 167, 748) RDoC."),
 ],[R_PSY])
t("cat-psych","Prolonged Grief Disorder","Should long-lasting grief be diagnosable as a mental disorder?",
 "ICD-11 and DSM-5-TR now include prolonged grief disorder; critics fear the medicalisation of love and loss.","flag",[
 ("dx","Yes: it helps those stuck","A minority suffer intense, disabling grief that treatment helps; a diagnosis opens access to care.",
  ["Distinct from depression","Effective targeted therapy","About one in ten bereaved adults affected"],
  LUND,"Evidence that the diagnosis does not improve outcomes.",
  "Prigerson et al. (2009, *PLoS Med.* 6, e1000121); Shear et al. (2014, *JAMA Psychiatry* 71, 1287) complicated grief treatment."),
 ("nodx","No: it pathologises grief","Grief has no proper timetable; a diagnosis medicalises a normal response and invites drug marketing.",
  ["Cultural norms of mourning vary","Time thresholds are arbitrary (6 vs 12 months)","Risk of overdiagnosis"],
  NS,"Evidence that the threshold picks out a stable, separate condition across cultures.",
  "Granek (2010, *Hist. Psychol.* 13, 46) 'Grief as pathology'; Eisma (2023, *Aust. N. Z. J. Psychiatry* 57, 944) 'Prolonged grief disorder in ICD-11 and DSM-5-TR: challenges and controversies'."),
 ],[R_PSY])
t("cat-psych","Antidepressants and the Serotonin Story","Do antidepressants work well enough to justify current prescribing, given doubts about the serotonin theory?",
 "Antidepressant use is widespread; the 2022 serotonin review sparked public confusion. Official positions are quoted.","drop",[
 ("work","They work; keep prescribing","Antidepressants beat placebo across many trials, whatever their mechanism.",
  ["Network meta-analysis of 522 trials","Mechanism is not needed for efficacy","Untreated depression is dangerous"],
  CIPR,"Large, independent trials showing no clinically meaningful benefit.",
  "Cipriani et al. (2018, *Lancet* 391, 1357); Royal College of Psychiatrists position statement PS04/19 (2019)."),
 ("over","Overprescribed; benefits modest","Average benefits over placebo are small, the serotonin story was oversold, and withdrawal can be hard.",
  ["Small average effect sizes","No consistent evidence of low serotonin","Withdrawal symptoms can be severe"],
  MONC,"Evidence that average benefit is large for most patients.",
  "Kirsch et al. (2008, *PLoS Med.* 5, e45); Moncrieff et al. (2023, *Mol. Psychiatry* 28, 3243); Davies & Read (2019, *Addict. Behav.* 97, 111)."),
 ],[R_PSY],True)
t("cat-psych","The Rise in ADHD Diagnoses","Does the rise in ADHD diagnoses reflect better recognition or overdiagnosis?",
 "ADHD diagnoses and stimulant prescriptions have risen sharply in children and adults.","spark",[
 ("recog","Better recognition","Rising diagnosis reflects overdue recognition, especially in girls and adults.",
  ["Under-diagnosis in girls and adults","Strong evidence of treatment benefit","Consistent world prevalence"],
  ADHD,"Evidence that most new diagnoses are of mild cases with no benefit from treatment.",
  "Faraone et al. (2021, *Neurosci. Biobehav. Rev.* 128, 789) 'The World Federation of ADHD International Consensus Statement'."),
 ("overdx","Overdiagnosis","Diagnosis is expanding to milder cases and the youngest children in a class, with uncertain benefit.",
  ["Relative-age effect","Diagnoses of milder cases are rising","Stimulant prescribing has soared"],
  NS,"Evidence that newly diagnosed mild cases clearly benefit.",
  "Kazda et al. (2021, *JAMA Netw. Open* 4, e215335) 'Overdiagnosis of ADHD in children and adolescents: a systematic scoping review'."),
 ],[R_ADHD,R_PSY])
t("cat-psych","Autism: Difference or Disorder?","Is autism best understood as a disorder to be treated, or a natural difference to be accommodated?",
 "This divides clinicians, parents and autistic people; official classifications are quoted.","puzzle",[
 ("dis","A disorder needing support and treatment","Autism involves real impairments; some autistic people have high support needs and treatment helps.",
  ["Profound autism and high support needs","Early interventions improve outcomes","Diagnosis secures services"],
  ADDM,"Evidence that impairments are wholly due to social barriers.",
  "American Psychiatric Association (2022) *DSM-5-TR* 'autism spectrum disorder'; Lord et al. (2022, *Lancet* 399, 271) Lancet Commission (proposing 'profound autism')."),
 ("diff","A difference to be accommodated","Autism is a natural variation of the brain; the problem is lack of accommodation, not autism itself.",
  ["Autistic self-advocates","Cure-oriented approaches cause harm","Social model of disability"],
  NS,"Evidence that accommodation does not reduce the main difficulties.",
  "Sinclair (1993) 'Don't mourn for us' (*Our Voice*, Autism Network International); Kapp et al. (2013, *Dev. Psychol.* 49, 59) 'Deficit, difference, or both?'."),
 ],[R_AUT,R_PSY],True)
t("cat-psych","Compulsory Treatment","Should people be detained or treated against their will for mental illness?",
 "Mental health law in many countries allows detention; the UN and WHO now call for an end to coercion. Official texts are quoted.","lock",[
 ("allow","As a last resort, with safeguards","Coercion can save lives when illness destroys capacity; strong safeguards are the answer.",
  ["Risk of suicide and harm","Capacity can be lost","Most reforms tighten, not abolish"],
  MHA,"Evidence that detention does not improve safety or outcomes.",
  "UK Mental Health Act 2025; Wessely (2018) *Modernising the Mental Health Act* (Independent Review)."),
 ("abolish","End coercion","Detention and forced treatment violate rights; supported decision-making should replace them.",
  ["UN disability rights convention","Coercion damages trust","Discriminatory use by race"],
  WHOOHCHR,"Evidence that services without coercion cause more harm.",
  "UN CRPD Committee, General Comment No. 1 (2014) on Article 12; WHO & OHCHR (2023) *Mental health, human rights and legislation*."),
 ],[R_PSY,R_BIOE],True)

# ---------- Altered States, Death and Neurotech ----------
t("cat-states","Near-Death Experiences","Do near-death experiences show that consciousness can continue without brain function?",
 "Reports of awareness during cardiac arrest are widely cited; the evidence is contested.","star",[
 ("beyond","Consciousness may continue","Lucid experiences during flat brain activity suggest the mind is not wholly produced by the brain.",
  ["Lucid, structured memories during arrest","Consistent features across cultures","Some report verifiable details"],
  AWARE,"Brain activity always found to accompany the experiences.",
  "van Lommel et al. (2001, *Lancet* 358, 2039) 'Near-death experience in survivors of cardiac arrest'; Parnia et al. (2023, *Resuscitation* 191, 109903)."),
 ("brainnde","The dying brain explains them","NDEs arise from hypoxia, REM intrusion and surges of activity in the dying brain.",
  ["Surges of gamma activity near death","Similar experiences without near-death","No verified out-of-body perception"],
  NS,"Verified perception of hidden targets during cardiac arrest.",
  "Borjigin et al. (2013, *PNAS* 110, 14432) 'Surge of neurophysiological coherence and connectivity in the dying brain'; Martial et al. (2025, *Nat. Rev. Neurol.*) NEPTUNE model."),
 ],[R_NDE,R_NEURO])
t("cat-states","Brain Death as Death","Is the irreversible loss of all brain function truly death?",
 "Brain death underpins organ donation; some families and scholars reject it. Official guidance is quoted.","warning",[
 ("dead","Yes: brain death is death","When the whole brain has permanently stopped, the organism as a whole has ceased to function.",
  ["Loss of integration of the organism","Clinical consensus and law","Basis for organ donation"],
  AAN,"Bodies that remain integrated for long periods after confirmed brain death.",
  "Greer et al. (2023, *Neurology* 101, 1112) AAN/AAP/CNS/SCCM consensus guideline; President's Council on Bioethics (2008) *Controversies in the Determination of Death*."),
 ("notdead","No: a legal fiction","Brain-dead bodies can remain integrated for months or longer; brain death is a useful line, not death itself.",
  ["Long-term 'chronic' brain death cases","Some hormonal function persists","Religious and family objections"],
  NS,"A biological criterion that clearly picks out brain death as the end of the organism.",
  "Shewmon (1998, *Neurology* 51, 1538) 'Chronic \"brain death\"'; Truog & Miller (2008, *NEJM* 359, 674) 'The dead donor rule and organ transplantation'."),
 ],[R_BIOE,R_NEURO],True)
t("cat-states","Meditation's Benefits","Are the mental health benefits of meditation well established, or overstated?",
 "Mindfulness is used widely in health care, schools and workplaces.","sun",[
 ("works","Real, moderate benefits","Trials show moderate benefits for anxiety, depression and pain, comparable to some other treatments.",
  ["Systematic reviews of trials","Mindfulness-based cognitive therapy prevents relapse","Low cost"],
  NS,"Well-controlled trials showing no benefit over active controls.",
  "Goyal et al. (2014, *JAMA Intern. Med.* 174, 357) meditation programs for psychological stress; Kuyken et al. (2016, *JAMA Psychiatry* 73, 565) MBCT for relapse prevention."),
 ("hype","Overstated","Effects are small against active controls, the term is vague and adverse effects are under-reported.",
  ["Few active-control trials","Definitions vary","Adverse effects exist"],
  NS,"Large, active-controlled trials with consistent benefits.",
  "Van Dam et al. (2018, *Perspect. Psychol. Sci.* 13, 36) 'Mind the hype'; Kuyken et al. (2022, *Evid. Based Ment. Health* 25, 99) MYRIAD school trial."),
 ],[R_MED,R_PSY])
t("cat-states","Is Hypnosis a Special State?","Is hypnosis a distinct altered state of consciousness, or ordinary suggestion and role-taking?",
 "Hypnosis is used in therapy and pain control, and tests theories of consciousness and will.","loop",[
 ("state","A distinct state","Hypnosis involves dissociation or altered brain function beyond ordinary compliance.",
  ["Distinct brain activity in highly hypnotisable people","Analgesia beyond placebo","Subjective involuntariness"],
  NS,"Evidence that all hypnotic effects are reproduced without induction.",
  "Hilgard (1977) *Divided Consciousness*; Jiang et al. (2017, *Cereb. Cortex* 27, 4083) 'Brain activity and functional connectivity associated with hypnosis'."),
 ("social","Suggestion and expectation","Hypnotic effects come from suggestion, expectancy and role-taking, not a special state.",
  ["Suggestions work without induction","Expectancy predicts response","No unique marker of a hypnotic state"],
  NS,"A reliable neural marker unique to hypnosis.",
  "Spanos (1986, *Behav. Brain Sci.* 9, 449) 'Hypnotic behavior: a social-psychological interpretation'; Kirsch & Lynn (1995, *Am. Psychol.* 50, 846)."),
 ],[R_PSY,R_COG])
t("cat-states","Is Sentience What Matters Morally?","Is the capacity for conscious experience the basis of moral status?",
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
t("cat-states","Mental Privacy and Neurorights","Do we need new 'neurorights' to protect the brain and mental privacy?",
 "Consumer neurotech is spreading, and states and UNESCO have begun to act.","shield",[
 ("new","Yes: new neurorights","Brain data reveal thoughts and states and need explicit legal protection.",
  ["Consumer devices collect brain data","Existing rights were not written for neural data","Chile and US states have legislated"],
  UNESCO,"Evidence that existing data and privacy law already protects neural data well.",
  "Ienca & Andorno (2017, *Life Sci. Soc. Policy* 13, 5) 'Towards new human rights in the age of neuroscience and neurotechnology'; Yuste et al. (2017, *Nature* 551, 159)."),
 ("existing","Existing rights suffice","Privacy, thought and data rights already apply; new rights risk inflation and confusion.",
  ["Rights inflation","Existing law adapts","Neurodata is not uniquely revealing"],
  NS,"A clear harm that existing rights cannot address.",
  "Bublitz (2022, *Neuroethics* 15, 7) 'Novel neurorights: from nonsense to substance'."),
 ],[R_BIOE,R_NEURO])
t("cat-states","Brain Implants: Hope or Hype?","Are brain-computer interfaces about to transform disability and everyday life, or are claims running ahead of evidence?",
 "Academic and company trials are advancing quickly; company claims are labelled.","plug",[
 ("hope","Real and near","Speech and movement BCIs already restore function; wider use is coming.",
  ["Speech decoded at 62 words per minute","Several companies in trials","Restored communication"],
  WILLETT,"Trials failing to show durable, at-home benefit.",
  "Willett et al. (2023, *Nature* 620, 1031); Metzger et al. (2023, *Nature* 620, 1037)."),
 ("hype","Overhyped","Few patients, short follow-up and company announcements outrun peer review; mass-market implants are far off.",
  ["Small numbers of patients","Company claims not peer-reviewed","Surgery and device risks"],
  NEURALINK,"Peer-reviewed, long-term results from large trials.",
  KNONE),
 ],[R_NEURO,R_SING])
assert len(T)==42, len(T)
