# Theoricapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
NS = "No reliable statistic found."
CATS = [
 ("cat-nature","What Mathematics Is"),
 ("cat-foundations","Foundations and Axioms"),
 ("cat-proof","Proof and Knowledge"),
 ("cat-practice","How Mathematics Is Done"),
 ("cat-machines","Machines and Mathematics"),
 ("cat-profession","The Mathematical Profession"),
 ("cat-learning","Learning Mathematics"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or []))
R_MATH={"network":"Reddit","name":"r/math","url":"https://www.reddit.com/r/math/"}
R_LEARN={"network":"Reddit","name":"r/learnmath","url":"https://www.reddit.com/r/learnmath/"}

# ---------- What Mathematics Is ----------
t("cat-nature","Existence of Mathematical Objects","Do numbers, sets and functions exist, and if so, what are they?",
 "The central question of the philosophy of mathematics; every other stance on proof and practice leans on an answer to it.",
 "venn",[
 ("platonism","Platonism (abstract objects really exist)","Mathematical objects exist independently of us, outside space and time.",
  ["Mathematical statements are true, and truth needs something to be true of","Mathematicians experience their work as discovering fixed facts","Indispensability: our best science quantifies over numbers (Quine–Putnam)"],
  "In the 2020 PhilPapers Survey of philosophers, 38.4% accepted or leaned toward Platonism about abstract objects (N = 1,639).",
  "A convincing account of how we could know about causally inert objects, or a full nominalist rewrite of science."),
 ("nominalism","Nominalism (there are no abstract objects)","Talk of numbers is useful fiction or shorthand; nothing abstract exists.",
  ["We cannot causally interact with abstract objects, so cannot know them (Benacerraf 1973)","Science can in principle be done without numbers (Field, Science Without Numbers, 1980)","Ontological economy: posit only what is needed"],
  "In the same 2020 PhilPapers Survey, 41.9% accepted or leaned toward nominalism.",
  "Proof that physics cannot be nominalised, or a workable epistemology of abstracta."),
 ("structuralism","Structuralism (mathematics is about structures)","Mathematics studies patterns and positions in structures, not individual objects.",
  ["'The number 2' is just a position in the natural-number structure","Explains why mathematicians care only about isomorphism","Unifies how algebra, geometry and category theory work (Shapiro, Resnik)"],NS,
  "A clear case where an object's identity matters beyond its structural role."),
],[R_MATH])
t("cat-nature","Discovered or Invented","Is mathematics discovered or invented?",
 "The everyday version of the existence question, asked by students and the public, often answered differently by working mathematicians.",
 "compass",[
 ("discovered","Discovered (we find what is already there)","Theorems are found, not made; primes were infinite before anyone proved it.",
  ["Results surprise their discoverers and resist their wishes","Independent discoverers reach the same results (e.g. calculus)","Truths hold regardless of culture"],NS,
  "Evidence that alternative, equally fruitful mathematics would be built by other cultures."),
 ("invented","Invented (we build it)","Mathematics is a human creation: we choose definitions and axioms, then explore them.",
  ["Axioms and definitions are choices (non-Euclidean geometries)","Concepts like complex numbers were invented to solve problems","Mathematics evolves with human interests"],NS,
  "A demonstration that chosen axioms are forced on us by something external."),
])
t("cat-nature","Truth beyond Proof","Can a mathematical statement be true even if it can never be proved?",
 "Gödel's incompleteness theorems (1931) made this a precise question rather than a vague one.",
 "question",[
 ("truth-outruns-proof","Truth outruns proof (some truths are unprovable)","There are true statements no fixed system can prove; truth is more than provability.",
  ["Gödel sentences are true in the standard natural numbers yet unprovable","Mathematicians believe statements before and independently of proofs","Truth must be prior to proof for proof to aim at it"],NS,
  "An account showing 'true in the standard model' is itself relative to a chosen system."),
 ("truth-is-proof","Truth is proof (true means provable)","To call a statement true just is to have, or be able to have, a proof of it.",
  ["Mathematical meaning comes from use in proofs (Dummett)","Unprovable 'truths' are idle and unverifiable","Gödel's results only show relativity to systems"],NS,
  "Practice that relies essentially on statements known true but unprovable in any accepted system."),
])
t("cat-nature","Actual Infinity","Are completed infinite totalities legitimate mathematical objects?",
 "Cantor's set theory made actual infinity central; critics from Aristotle to modern finitists resist it.",
 "infinity",[
 ("actual-infinity","Actual infinity (completed infinities are fine)","The set of all natural numbers exists as a whole, and infinities come in sizes.",
  ["Cantor's theory of infinite sets is consistent and fruitful","Analysis and modern mathematics depend on it","Hilbert: 'No one shall expel us from the paradise Cantor created'"],NS,
  "A contradiction derived from standard set-theoretic infinity."),
 ("potential-only","Potential infinity only (endless but never complete)","Infinity is a process that never ends, not a finished object.",
  ["Nothing infinite is ever constructed or observed","Paradoxes of set theory came from completed infinities","Most useful mathematics can be done with potential infinity"],NS,
  "A natural, needed theorem that cannot be proved without completed infinities."),
])
t("cat-nature","Effectiveness in Science","Is mathematics' success in describing nature a deep mystery?",
 "Wigner's 1960 essay on 'the unreasonable effectiveness of mathematics' framed a question mathematicians and physicists still dispute.",
 "atom",[
 ("deep-mystery","Deep mystery (it is unreasonably effective)","Mathematics developed for its own sake keeps fitting the physical world; that needs explaining.",
  ["Abstract theories (complex numbers, group theory) later became physics","Predictions from pure mathematics are confirmed to many decimal places","No simple story explains the fit (Wigner 1960)"],NS,
  "A convincing selection or evolutionary account of why mathematics fits."),
 ("explicable","Explicable (we build mathematics to fit)","Mathematics is effective because we select the parts that work and build them from experience.",
  ["Much mathematics never finds an application","Mathematics grew out of counting and measuring the world","Physicists pick the mathematics that fits (Hamming 1980)"],NS,
  "A striking application of mathematics with no plausible route from experience."),
])
t("cat-nature","Universality of Mathematics","Would any intelligent beings arrive at the same mathematics?",
 "A test of whether mathematics is human-specific, asked in discussions of alien contact and AI.",
 "star",[
 ("universal","Universal (any mind would find it)","Arithmetic and geometry would be shared by any intelligence; that is why we send primes into space.",
  ["Mathematical truths do not depend on biology","Independent human cultures converged on similar results","Mathematics is the proposed lingua franca for alien contact (e.g. Lincos, 1960)"],NS,
  "Evidence of a rich mathematics built on very different concepts."),
 ("human-contingent","Human-contingent (shaped by our minds)","Our mathematics reflects human perception, language and needs; others could do it differently.",
  ["Cognitive science links number to embodied experience (Lakoff & Núñez 2000)","Emphases differed across historical cultures","Choice of axioms and interests is contingent"],NS,
  "Demonstration that cognitively different systems converge on the same concepts."),
])
t("cat-nature","What Mathematics Most Resembles","Is mathematics closest to a science, an art, or a language?",
 "How mathematicians see their subject shapes how they justify it, teach it and fund it.",
 "book",[
 ("science","A science (it finds truths)","Mathematics is a science of necessary truths, with its own evidence and discoveries.",
  ["Mathematics makes and tests conjectures","It is the foundation of the natural sciences","Results are cumulative and objective"],NS,
  "A clear case where mathematical progress depends on taste rather than truth."),
 ("art","An art (it creates beauty)","Mathematics is a creative art; its value lies in beauty and depth.",
  ["Mathematicians prize elegance (Hardy 1940)","Choices of problems and methods are aesthetic","It is pursued for its own sake like music"],NS,
  "Evidence that aesthetic judgments in mathematics do not track anything."),
 ("language","A language (it is a way to express)","Mathematics is a precise language for describing structure and reasoning.",
  ["Science expresses its theories in mathematics","Notation shapes what can be thought","Mathematics translates between fields"],NS,
  "Mathematical facts that cannot be reduced to rules of expression."),
])
# ---------- Foundations and Axioms ----------
t("cat-foundations","Foundational Framework","Which framework should be the foundation of mathematics?",
 "Set theory has been the standard foundation, but type theory and category theory now compete, driven partly by computer proof.",
 "lambda",[
 ("set-theory","Set theory (ZFC)","Everything can be built from sets; ZFC is the established, well-understood foundation.",
  ["Nearly all mathematics is known to be expressible in ZFC","Over a century of study of its strength","Simple, uniform ontology"],NS,
  "Evidence that set-theoretic encodings mislead or obstruct practice."),
 ("type-theory","Type theory (including univalent foundations)","Types and constructions should be primitive; they suit computers and mathematical meaning.",
  ["Proof assistants such as Lean and Coq are built on type theory","Univalent foundations make isomorphic structures equal (HoTT book, 2013)","Types match how mathematicians actually use objects"],NS,
  "Large areas of mathematics that resist formalisation in type theory."),
 ("category-theory","Category theory (structures and maps)","Mathematics is best founded on objects and the maps between them.",
  ["Category theory unifies algebra, geometry and topology","Lawvere's ETCS gives a categorical set theory","It captures structure without arbitrary encodings"],NS,
  "A demonstration that categorical foundations cannot stand on their own."),
])
t("cat-foundations","Law of Excluded Middle","Should mathematics accept that every statement is either true or false?",
 "The dividing line between classical and constructive mathematics.",
 "split",[
 ("classical","Classical (excluded middle holds)","Every statement is true or false; proof by contradiction of existence is valid.",
  ["Most of modern mathematics uses it freely","It simplifies proofs enormously","Truth is bivalent whether or not we know it"],NS,
  "A natural classical theorem that is false under a reasonable interpretation."),
 ("constructive","Constructive (existence needs a construction)","To prove something exists you must show how to find it.",
  ["Constructive proofs carry algorithms (Bishop 1967)","Avoids claims about undecidable infinities","Proofs become programs (Curry–Howard)"],NS,
  "Important results impossible to recover constructively."),
])
t("cat-foundations","Axiom of Choice","Should the axiom of choice be accepted without restriction?",
 "Choice is independent of the other axioms and has famous strange consequences.",
 "hand",[
 ("accept-choice","Accept (it is true and needed)","Choice is intuitively true and indispensable for analysis and algebra.",
  ["Every vector space having a basis needs it","Gödel (1938) showed it is consistent with ZF","Rejecting it breaks standard results"],NS,
  "A contradiction or seriously harmful consequence from choice."),
 ("restrict-choice","Restrict (use with caution or avoid)","Choice should be avoided or weakened; its consequences show it is not obvious.",
  ["Banach–Tarski paradox (1924) duplicates a ball","Non-constructive and non-measurable sets","Dependent choice suffices for most practice"],NS,
  "Evidence that choice-free mathematics is crippled."),
])
t("cat-foundations","Continuum Hypothesis","Does the continuum hypothesis have a determinate answer?",
 "Gödel (1940) and Cohen (1963) showed CH is independent of ZFC; whether it is still true or false is open.",
 "infinity",[
 ("determinate-answer","Determinate (there is a fact)","CH is true or false; new well-justified axioms will settle it.",
  ["There is one universe of sets","Large cardinal and forcing axioms settle other questions","Woodin's programme seeks a resolution"],NS,
  "Equally attractive axiom systems that settle CH opposite ways."),
 ("multiverse-no-fact","Multiverse (no single answer)","There are many universes of sets; CH holds in some and fails in others.",
  ["Forcing produces models of both","Set theorists move freely between models (Hamkins 2012)","No axiom has universal acceptance"],NS,
  "A new axiom gaining near-universal acceptance and settling CH."),
])
t("cat-foundations","Large Cardinals","Are large cardinal axioms justified?",
 "Large cardinals extend set theory upward; their justification is a key debate in foundations.",
 "tower",[
 ("justified","Justified (they extend the truth)","Large cardinals are natural, form a well-ordered hierarchy and have fruitful consequences.",
  ["Consistency strength is linearly ordered by them","They settle questions in descriptive set theory","Intrinsic and extrinsic justifications agree (Maddy)"],NS,
  "An inconsistency found in a standard large cardinal."),
 ("unjustified","Unjustified (speculative extras)","Large cardinals go beyond any intuition and risk inconsistency.",
  ["Their existence cannot be proved in ZFC","Reinhardt cardinals were shown inconsistent with choice (Kunen 1971)","Ordinary mathematics never needs them"],NS,
  "Concrete mathematics that requires large cardinals."),
])
t("cat-foundations","Do Foundations Matter?","Does the choice of foundations matter to everyday mathematics?",
 "Many mathematicians never think about foundations; others say this is a mistake.",
 "layers",[
 ("foundations-essential","Essential (foundations guarantee rigour)","Foundations are what make mathematics rigorous and coherent.",
  ["Paradoxes (Russell 1901) show informal mathematics can fail","Foundations tell us what proofs mean","Computer formalisation needs explicit foundations"],NS,
  "Evidence that foundational choices never change real practice."),
 ("practice-autonomous","Autonomous (practice stands on its own)","Working mathematics does not depend on which foundation sits beneath it.",
  ["Theorems survive changes of foundation","Most mathematicians never use axioms directly","Confidence comes from proofs and examples"],NS,
  "Practice derailed by a foundational problem."),
])
t("cat-foundations","Consistency of Foundations","Should mathematicians be confident that their foundations are consistent?",
 "Gödel's second incompleteness theorem means ZFC cannot prove its own consistency.",
 "shield",[
 ("confident-consistent","Confident (no real doubt)","Decades of use without contradiction give strong evidence of consistency.",
  ["No contradiction in a century of intensive use","Models built from strong intuitions","Relative consistency results interlock"],NS,
  "Discovery of an inconsistency in a widely used system."),
 ("genuinely-open","Open (a real possibility of contradiction)","Consistency is unproven and should be treated as an open question.",
  ["Gödel's second theorem rules out an internal proof","Frege's system was inconsistent despite care","Voevodsky (2010) publicly raised the possibility"],NS,
  "A convincing proof of consistency from more secure principles."),
])
# ---------- Proof and Knowledge ----------
t("cat-proof","Purpose of Proof","Is the main point of a proof certainty or understanding?",
 "Mathematicians disagree whether proofs are for checking or for explaining.",
 "qed",[
 ("certainty","Certainty (proof settles truth)","A proof's job is to establish beyond doubt that a statement is true.",
  ["Proof is what separates mathematics from other sciences","Certainty lets results be built upon safely","Explanation is a bonus"],NS,
  "Cases where certainty without understanding gave no progress."),
 ("understanding","Understanding (proof explains why)","Proofs matter mainly because they explain and give insight.",
  ["Mathematicians seek new proofs of known theorems","Thurston (1994): mathematics is about human understanding","Explanatory proofs generalise"],NS,
  "Important results whose only proofs give no insight yet are prized."),
])
t("cat-proof","Computer-Assisted Proofs","Are proofs that depend on computer calculation fully legitimate?",
 "Since the four-colour theorem (Appel and Haken, 1976), some proofs have rested on calculations no human can check.",
 "chip",[
 ("fully-legitimate","Fully legitimate (a proof is a proof)","Computer-checked steps are as reliable as human ones, often more.",
  ["Humans make arithmetic errors too","The four-colour proof was fully formalised in Coq (Gonthier 2005)","Kepler's conjecture proof was formally verified (Flyspeck, 2014)"],NS,
  "A significant computer-assisted result later found wrong."),
 ("second-class","Second-class (not surveyable)","A proof no human can survey lacks something essential.",
  ["Proofs should be surveyable and convincing (Tymoczko 1979)","Software can contain bugs","Computation gives little understanding"],NS,
  "A surveyable proof replacing a computer proof adds nothing."),
])
t("cat-proof","Formal Verification","Should formal, machine-checked proof become the standard?",
 "Proof assistants have grown from niche tools to large shared libraries.",
 "check",[
 ("future-standard","Future standard (every proof checked)","Formally verified proofs should become normal, especially for complex results.",
  ["Removes doubt about long or intricate proofs","The Liquid Tensor Experiment verified Clausen–Scholze work in Lean (completed 14 July 2022)","Libraries make knowledge reusable"],"Lean's Mathlib library listed 297,651 theorems and 142,740 definitions from 772 contributors (mathlib statistics page, read 2026-12-01).",
  "Evidence that formalisation costs vastly exceed its benefits."),
 ("niche-tool","Niche tool (useful, not required)","Formal proof is valuable for special cases, but human proof remains the norm.",
  ["Formalisation is still slow and labour-intensive","Most results are not in doubt","Human refereeing works well"],NS,
  "Errors found in accepted human proofs at scale."),
])
t("cat-proof","Experimental Evidence","Can numerical and computational evidence give mathematical knowledge without proof?",
 "Experimental mathematics checks conjectures to enormous heights; whether that is knowledge is disputed.",
 "dots",[
 ("counts-as-evidence","Counts (evidence is evidence)","Massive verification gives rational confidence, even knowledge, short of proof.",
  ["Mathematicians act on well-tested conjectures","Experiments guide what is worth proving","Probability and evidence are rational grounds"],
  "Goldbach's conjecture has been verified for all even numbers up to 4×10^18 (Oliveira e Silva, Herzog & Pardi 2014); the Riemann hypothesis up to height 3×10^12 (Platt & Trudgian 2021).",
  "Famous conjectures failing far beyond checked ranges."),
 ("proof-only","Proof only (evidence is not knowledge)","Without proof we know nothing; patterns can fail at huge numbers.",
  ["Skewes-type examples show patterns can fail astronomically late","Proof is the defining standard","Evidence-based claims would erode rigour"],NS,
  "Cases where unproven, well-tested results are treated as known with no harm."),
])
t("cat-proof","Rigor and Speculation","Should speculative, unproven mathematics be welcomed?",
 "Jaffe and Quinn (1993) warned against 'theoretical mathematics'; Thurston and others replied.",
 "scale",[
 ("rigor-first","Rigor first (prove before claiming)","Unproven claims damage the field; rigour must come first.",
  ["Unproven claims block credit for later provers","Errors propagate","Mathematics' authority rests on rigour"],NS,
  "Fields where speculation drove progress and errors were quickly fixed."),
 ("speculation-welcome","Speculation welcome (ideas lead)","Heuristic and physics-inspired ideas push mathematics forward.",
  ["Physics-inspired conjectures (mirror symmetry) proved enormously fruitful","Rigour often follows insight","Thurston (1994): understanding matters more than formality"],NS,
  "A field damaged by unchecked speculation."),
])
t("cat-proof","When Is a Proof Accepted","What makes the community accept a claimed proof?",
 "The disputed claimed proof of the abc conjecture (Mochizuki, 2012) shows acceptance can fail to converge.",
 "people",[
 ("expert-understanding","Expert understanding (others grasp it)","A proof is accepted when competent experts understand and agree with it.",
  ["Mathematics is a social practice of understanding","Scholze and Stix (2018) rejected the abc argument after study","Understanding transmits knowledge"],NS,
  "Cases where experts agreed on a proof later shown wrong."),
 ("formal-check","Formal check (a machine confirms it)","A proof should be accepted when it is formally verified.",
  ["Removes dependence on authority","Resolves stand-offs like abc","Machines are impartial"],NS,
  "A formalised proof later found to formalise the wrong statement."),
 ("journal-refereeing","Refereed publication (the journal process)","Peer-reviewed publication is the community's acceptance mechanism.",
  ["Refereeing is the established institution","Journals record responsibility","It scales to the whole literature"],NS,
  "Publication of a disputed proof (the abc papers appeared in PRIMS in 2021) without wider acceptance."),
])
t("cat-proof","Reliability of the Literature","Is the published mathematical literature reliable?",
 "Whether published proofs are trustworthy determines how much checking and formalisation is needed.",
 "repeat",[
 ("broadly-reliable","Broadly reliable (errors are rare and fixable)","Serious errors in important results are rare and get caught.",
  ["Important results are checked by many readers","Errors are usually local and repairable","Mathematics is the most reliable discipline"],NS,
  "Systematic audits finding significant error rates."),
 ("error-prone","Error-prone (more errors than admitted)","Many published proofs contain gaps or errors that go unnoticed.",
  ["Few papers are read closely","Voevodsky found an error in his own published work","Formalisation keeps finding gaps"],NS,
  "Formalisation projects finding almost no substantive errors."),
])
# ---------- How Mathematics Is Done ----------
t("cat-practice","Pure versus Applied Worth","Is pure mathematics valuable in itself, or through its uses?",
 "The justification of pure mathematics shapes funding and self-image.",
 "coin",[
 ("intrinsic-worth","Intrinsic worth (valuable in itself)","Pure mathematics is worth pursuing for its own sake, like art or philosophy.",
  ["Understanding is a human good","Applications are unpredictable and come later","Hardy's defence of 'useless' mathematics (1940)"],NS,
  "Evidence that pure mathematics without later applications has little value to anyone."),
 ("worth-through-use","Worth through use (justified by applications)","Pure mathematics earns its support by what it eventually enables.",
  ["Number theory became cryptography","Public funding should serve the public","Applications motivate good problems"],NS,
  "Examples of valued mathematics with no conceivable use."),
])
t("cat-practice","Beauty as a Guide","Is mathematical beauty a guide to truth and importance?",
 "Mathematicians often say beauty matters; whether it is a guide or just taste is disputed.",
 "star",[
 ("beauty-guides","Beauty guides (it tracks depth)","Beautiful results and proofs are usually the deep and important ones.",
  ["Erdős's 'Book' of perfect proofs","Elegant proofs generalise","Aesthetic sense is trained judgment"],NS,
  "Important results that are irreducibly ugly."),
 ("taste-only","Taste only (subjective preference)","Beauty is a matter of taste and fashion, not a guide to truth.",
  ["Aesthetic judgments vary between mathematicians","Some deep results have ugly proofs","Beauty can bias choices"],NS,
  "Evidence that aesthetic ratings predict importance."),
])
t("cat-practice","Problem Solvers or Theory Builders","Is mathematics advanced mainly by solving problems or building theories?",
 "Gowers' essay 'The two cultures of mathematics' (2000) named this divide.",
 "puzzle",[
 ("problem-solving","Problem solving (hard problems drive progress)","Solving difficult problems is the heart of mathematics.",
  ["Problems like Fermat's Last Theorem generated whole fields","Combinatorics advanced through problems (Erdős)","Concrete problems test ideas"],NS,
  "Major problems solved only by large theory-building."),
 ("theory-building","Theory building (frameworks drive progress)","Building general theories is what moves mathematics.",
  ["Grothendieck's algebraic geometry transformed the field","Theories make hard problems easy","Unifying frameworks last longer"],NS,
  "Theories that produced little beyond themselves."),
])
t("cat-practice","Abstraction","Should mathematics favour high abstraction or concrete examples?",
 "Grothendieck's 'rising sea' approach and the example-driven tradition pull different ways.",
 "layers",[
 ("rising-sea-abstraction","Abstraction (let the sea rise)","General frameworks make problems dissolve.",
  ["Abstraction reveals what really matters","General results apply widely","Category theory unifies fields"],NS,
  "Abstraction that obscured rather than solved."),
 ("concrete-examples","Concrete (examples first)","Mathematics should stay grounded in examples and calculation.",
  ["Examples are where intuition comes from","Abstraction can become empty","Many breakthroughs came from computation"],NS,
  "Concrete approaches failing where abstraction succeeded."),
])
t("cat-practice","Lone or Collaborative","Is mathematics best done by individuals or by collaborations?",
 "Mathematics prizes the lone genius, but co-authorship and online collaboration are rising.",
 "people",[
 ("individual-insight","Individual (deep insight is personal)","Breakthroughs come from individuals thinking deeply for long periods.",
  ["Wiles worked largely alone for years on Fermat","Perelman proved the Poincaré conjecture alone","Deep ideas need sustained concentration"],NS,
  "Collaborations producing breakthroughs individuals could not."),
 ("collaboration","Collaborative (mathematics is social)","Collaboration spreads ideas and speeds progress.",
  ["Erdős worked with hundreds of co-authors","Polymath projects solved problems openly online","Formal libraries are built collaboratively"],"Erdős published about 1,500 papers with 511 co-authors (Erdős Number Project); Polymath1 (2009) had 39 distinct contributors (Cranshaw & Kittur 2011).",
  "Collaboration diluting credit and depth."),
])
t("cat-practice","Peak Age","Is mathematics a young person's game?",
 "Hardy wrote that mathematics is 'a young man's game'; the Fields Medal age limit reflects this view.",
 "clock",[
 ("young-peak","Young peak (creativity peaks early)","Mathematical creativity peaks young.",
  ["Many famous results came from young mathematicians","Hardy (1940): 'a young man's game'","Fresh minds take risks"],NS,
  "Data showing major results spread evenly across ages."),
 ("lifelong","Lifelong (depth grows with age)","Mathematicians can do major work throughout life.",
  ["Many landmark results came late (Yitang Zhang's 2013 bounded prime gaps, in his late fifties)","Experience brings breadth","Collaboration extends careers"],NS,
  "Clear evidence that output quality drops sharply with age."),
])
# ---------- Machines and Mathematics ----------
t("cat-machines","AI Proving Theorems","Will AI soon transform research mathematics?",
 "AI systems have reached olympiad gold level; their effect on research is disputed.",
 "robot",[
 ("transformative-soon","Transformative (a new era is close)","AI will soon prove significant new theorems and change research.",
  ["Rapid progress from silver to gold at the IMO in one year","Combination with formal verification checks AI output","Search can explore far more than humans"],
  "AlphaProof and AlphaGeometry 2 scored 28/42 at IMO 2024 (silver standard); Gemini Deep Think scored 35/42 at IMO 2025, certified as gold-medal standard by IMO coordinators (Google DeepMind).",
  "Persistent failure of AI on open research problems."),
 ("tool-only","Tool only (a helper, not a mathematician)","AI is a useful assistant, but research needs human ideas.",
  ["Olympiad problems differ from research","The 2024 IMO system needed manual formalisation and up to three days per problem (DeepMind 2024)","Models still produce confident errors"],NS,
  "AI producing a major original theorem."),
])
t("cat-machines","Proof without Understanding","Is a verified machine proof enough if no human understands it?",
 "If machines prove theorems humans cannot follow, the purpose of proof is tested.",
 "eye",[
 ("verified-is-enough","Verified is enough (truth is established)","If a proof is verified, the result is known, understood or not.",
  ["Verification guarantees correctness","Understanding can come later","We already rely on computer proofs"],NS,
  "Cases where unexplained machine proofs stalled a field."),
 ("understanding-required","Understanding required (knowing why matters)","Mathematics is human understanding; an opaque proof is not the goal.",
  ["The aim of mathematics is insight","Unexplained results cannot be built on","Thurston (1994): mathematics is human understanding"],NS,
  "Opaque results proving fruitful anyway."),
])
t("cat-machines","Training for the AI Era","What should mathematics training emphasise as machines improve?",
 "Training decisions made now will shape the next generation.",
 "school",[
 ("conceptual-core","Conceptual core (deep ideas)","Train deep conceptual understanding that machines cannot replace.",
  ["Concepts guide which questions to ask","Machines handle routine steps","Understanding is lasting"],NS,
  "Evidence that conceptual training leaves students unemployable."),
 ("formal-tools-skills","Formal and tool skills (work with machines)","Teach proof assistants and computational tools as core skills.",
  ["Future research will be machine-assisted","Formal skills improve rigour","Employers value tool fluency"],NS,
  "Tools changing too fast for training to keep up."),
])
t("cat-machines","Credit for Machine Contributions","How should AI's role in a result be credited?",
 "As AI contributes to results, credit norms are unsettled.",
 "seal",[
 ("tools-not-credited","Tools, not authors (credit humans)","AI is a tool like a computer algebra system; humans get credit.",
  ["Authorship implies responsibility","We do not credit calculators","Humans choose and check"],NS,
  "AI contributions that go well beyond tool use."),
 ("acknowledge-contribution","Acknowledge contribution (be transparent)","Significant AI contributions should be clearly disclosed and acknowledged.",
  ["Transparency is part of rigour","Readers should know how results were found","Credit should match contribution"],NS,
  "Disclosure norms causing confusion."),
])
# ---------- The Mathematical Profession ----------
t("cat-profession","Publishing","Should mathematics move to free, community-run (diamond) open access?",
 "Mathematicians led the Elsevier boycott; arXiv and overlay journals offer alternatives.",
 "book",[
 ("diamond-open","Diamond open access (free to read and publish)","Journals should be free to read and publish, run by the community.",
  ["Mathematicians do the writing, refereeing and editing for free","arXiv already makes papers free","Commercial prices drain library budgets"],"The Cost of Knowledge boycott of Elsevier had 20,908 signatories as of August 2025.",
  "Diamond journals failing to sustain quality."),
 ("traditional-journals","Traditional journals (keep the system)","Established journals provide quality, prestige and stability.",
  ["Prestige journals matter for careers","Publishers provide services","Change is risky"],"A 2016 study found 38% of publishing boycott signatories had published in an Elsevier outlet (Heyman, Moors & Storms 2016).",
  "Evidence that traditional journals add little."),
])
t("cat-profession","Fields Medal Age Limit","Should the Fields Medal keep its under-40 age limit?",
 "The Fields Medal, mathematics' most famous prize, goes only to those under 40.",
 "medal",[
 ("keep-limit","Keep (encourage the young)","The age limit honours early promise, as Fields intended.",
  ["Encourages young mathematicians","Other prizes (Abel) honour lifetime work","Tradition"],NS,
  "Evidence that the limit excludes major work."),
 ("drop-limit","Drop (honour work at any age)","The limit excludes late bloomers and those with interrupted careers.",
  ["Penalises career breaks","Wiles received only a special tribute (1998) for being over 40","Achievement should be the criterion"],NS,
  "Evidence that dropping limits would crowd out young winners."),
])
t("cat-profession","Funding Basis","Should pure mathematics be funded for curiosity or for impact?",
 "Funding agencies increasingly ask for impact statements.",
 "coin",[
 ("curiosity","Curiosity (fund the best ideas)","Fund the best mathematics regardless of applications.",
  ["Applications are unpredictable","Impact statements distort research","Basic research has high long-run returns"],NS,
  "Evidence that impact-led funding produces better mathematics."),
 ("impact","Impact (fund what helps)","Public funds should favour work with likely benefits.",
  ["Accountability to taxpayers","Societal problems need mathematics","Impact focus builds public support"],NS,
  "Unexpected applications of unfunded pure work."),
])
t("cat-profession","Military and Intelligence Work","Should mathematicians work for military and intelligence agencies?",
 "Intelligence agencies are major employers of mathematicians.",
 "lock",[
 ("acceptable-service","Acceptable (public service)","Working for national security is legitimate public service.",
  ["Defence and codebreaking protect societies","Turing's work shortened a war","Democracies need security"],"The NSA describes itself as the largest employer of mathematicians in the United States (NSA).",
  "Evidence of agency misuse that mathematicians enabled."),
 ("refuse","Refuse (keep distance)","Mathematicians should refuse to aid surveillance and weapons.",
  ["Mass surveillance revelations (2013)","Knowledge can be weaponised","Professional integrity"],NS,
  "Evidence that refusal changes nothing."),
])
t("cat-profession","Gender Gap","Why are women underrepresented in mathematics?",
 "Women remain a minority among mathematicians, especially at the top.",
 "venn",[
 ("structural-barriers","Structural barriers (culture and bias)","Bias, culture and expectations of 'brilliance' keep women out.",
  ["Fields emphasising innate brilliance have fewer women (Leslie et al., Science 2015)","Only two women have received the Fields Medal (2014, 2022)","Culture can be changed"],"Women received 29% of US mathematical-sciences doctorates in 2017–18 (AMS Annual Survey).",
  "Evidence that gaps persist after barriers are removed."),
 ("preferences-and-choices","Preferences and choices (differing interests)","Differences reflect different preferences and life choices more than barriers.",
  ["Gaps vary by subfield","Preferences differ on average","Choice should be respected"],NS,
  "Evidence that preferences themselves are shaped by barriers."),
])
t("cat-profession","Ethical Responsibility","Do mathematicians have special ethical responsibilities?",
 "Algorithms, finance and surveillance have raised calls for ethics in mathematics.",
 "hand",[
 ("duties-of-mathematicians","Duties (mathematicians are responsible)","Mathematicians should consider and teach the ethics of their work.",
  ["Mathematical models shape lives","Ethics in Mathematics initiatives (Cambridge)","Professional responsibility"],NS,
  "Evidence that ethics training changes nothing."),
 ("neutral-knowledge","Neutral (mathematics is neutral)","Mathematics is neutral; ethics belongs to applications.",
  ["Theorems have no moral content","Pure mathematics is far from use","Ethics is everyone's job"],NS,
  "Cases where pure results directly caused harm."),
])
# ---------- Learning Mathematics ----------
t("cat-learning","Mathematical Talent","Is mathematical ability mainly innate or developed?",
 "Beliefs about talent shape teaching and who continues.",
 "brain",[
 ("innate-ability","Innate (talent matters most)","Some people are born with much greater mathematical ability.",
  ["Prodigies show early, striking ability","Individual differences are large","Training cannot make everyone a research mathematician"],
  "Growth-mindset interventions raised achievement by only d = 0.08 on average (Sisk et al. 2018 meta-analysis; indirect evidence only).",
  "Evidence that sustained practice closes large gaps."),
 ("developed-skill","Developed (effort and teaching matter most)","Mathematical ability is mainly built through practice and good teaching.",
  ["Expertise grows with deliberate practice","Teaching quality strongly affects outcomes","Talent myths discourage learners"],NS,
  "Evidence that ability differences are stable regardless of teaching."),
])
t("cat-learning","Proof in School","Should school mathematics centre on proof and reasoning?",
 "School mathematics balances procedures against reasoning.",
 "qed",[
 ("proof-early","Proof early (reasoning is mathematics)","Proof and reasoning should be at the core from early on.",
  ["Proof is what mathematics is","Reasoning skills transfer","Procedures without meaning are forgotten"],NS,
  "Evidence that early proof teaching harms fluency."),
 ("fluency-first","Fluency first (skills then proof)","Students need fluent procedures before abstract proof.",
  ["Fluency frees working memory","Most students need practical skills","Proof suits later stages"],NS,
  "Evidence that fluency-first leaves students unable to reason."),
])
t("cat-learning","Calculators and Technology","Should calculators and software be embraced in learning mathematics?",
 "Technology in classrooms is a long-running dispute.",
 "chip",[
 ("embrace-tools","Embrace (tools help learning)","Calculators and software free students for deeper thinking.",
  ["Professionals use tools","Tools allow exploration","Routine computation is not the point"],"A meta-analysis of 54 studies found calculator use in instruction and testing improved operational and problem-solving skills, and improved attitudes (g = 0.32) (Ellington 2003).",
  "Evidence that tools erode basic skills."),
 ("restrict-tools","Restrict (build skills by hand)","Students should master computation by hand first.",
  ["Mental arithmetic builds number sense","Tools can hide understanding","Exams need fairness"],NS,
  "Evidence that hand skills do not predict later success."),
],[R_LEARN])
t("cat-learning","Competitions","Are mathematics competitions good preparation for mathematics?",
 "Olympiads shape many future mathematicians; critics say they reward speed and tricks.",
 "medal",[
 ("valuable-training","Valuable (they build talent)","Competitions identify and develop talent.",
  ["Many leading mathematicians were olympians","They teach problem-solving","They build communities"],NS,
  "Evidence that competition success does not predict research."),
 ("distorting","Distorting (speed and tricks)","Competitions reward speed and tricks unlike research.",
  ["Research is slow and open-ended","Pressure discourages some","Narrow selection"],NS,
  "Evidence that competitions broaden rather than narrow participation."),
])
t("cat-learning","Mathematics Anxiety","Is widespread fear of mathematics mainly caused by how it is taught?",
 "Mathematics anxiety is widespread and affects careers and public understanding.",
 "warning",[
 ("teaching-and-culture","Teaching and culture (it is made)","Anxiety comes mainly from teaching methods and cultural attitudes.",
  ["Timed tests and shame breed anxiety","Cultural acceptance of being 'bad at maths'","Better teaching reduces it"],"In PISA 2012, 59% of 15-year-olds across OECD countries said they often worry that mathematics classes will be difficult for them (OECD 2015).",
  "Evidence that anxiety persists under excellent teaching."),
 ("inherent-difficulty","Inherent difficulty (it is hard)","Mathematics is genuinely hard; some anxiety is natural.",
  ["Abstraction is demanding","Cumulative structure punishes gaps","Difficulty is part of value"],NS,
  "Evidence that changed teaching sharply reduces anxiety."),
],[R_LEARN])
