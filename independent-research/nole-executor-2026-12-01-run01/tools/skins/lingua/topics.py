# Linguacapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-mind","Language, Mind and Origins"),
 ("cat-theory","Meaning, Grammar and Theory"),
 ("cat-norm","Correctness and Change"),
 ("cat-policy","Language Policy and Rights"),
 ("cat-tech","Translation and Technology"),
 ("cat-society","Identity, Power and Speech"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_LING,R_ASKL,R_LL,R_TRANS,R_GRAM,R_DEAF,R_LT,R_ETYM,R_PHIL,R_TEACH=(R("linguistics"),R("asklinguistics"),R("languagelearning"),
 R("TranslationStudies"),R("grammar"),R("deaf"),R("LanguageTechnology"),R("etymology"),R("askphilosophy"),R("Teachers"))
from stats import *

# ---------- Language, Mind and Origins ----------
t("cat-mind","Innate Grammar","Do children come equipped with an innate, language-specific grammar, or do they build grammar from general learning and the speech they hear?",
 "This is the founding dispute of modern linguistics and shapes how language, learning and the mind are studied.","hand",[
 ("innate","Innate universal grammar","Humans have a genetically specified language faculty; input is too thin to learn grammar from scratch.",
  ["Children converge on complex rules from limited, messy input","Some errors never occur, as if ruled out in advance","All languages share deep structural properties"],
  NS,"A learner using only general-purpose statistics that acquires the constraints said to be unlearnable from child-sized input.",
  "Chomsky (1965) *Aspects of the Theory of Syntax*; Chomsky (1980) *Rules and Representations* (poverty of the stimulus)."),
 ("usage","Usage-based learning","Grammar is learned from patterns in use, through general cognitive skills such as intention-reading and pattern-finding.",
  ["Children's early grammar is item-specific, not rule-general","Input is richer than claimed","Statistical learning is powerful even in infants"],
  NS,"Clear evidence of abstract grammatical knowledge in children before the relevant patterns appear in their input.",
  "Tomasello (2003) *Constructing a Language*; Saffran, Aslin & Newport (1996, *Science* 274, 1926)."),
 ],[R_LING,R_ASKL])
t("cat-mind","Linguistic Relativity","Does the language you speak shape how you think and perceive?",
 "The Sapir–Whorf question affects how translation, bilingual education and cross-cultural research are understood.","eye",[
 ("strong","Language shapes thought deeply","Languages carve up the world differently, and speakers think in the categories their language gives them.",
  ["Colour, space and time terms differ widely","Speakers of different languages remember and reason differently","Grammar forces attention to some distinctions"],
  NS,"Large cross-linguistic studies showing no difference in non-verbal reasoning between speakers of very different languages.",
  "Whorf (1956) *Language, Thought, and Reality*; Boroditsky (2001, *Cogn. Psychol.* 43, 1); Levinson (2003) *Space in Language and Cognition*."),
 ("weak","Modest, measurable effects","Language nudges perception and memory in specific tasks, especially when words are available, without fixing thought.",
  ["Effects appear and vanish with verbal interference","Effects are real but small","Bilinguals shift with the language in use"],
  WIN,"Replication failures of the best-known effects under preregistered conditions.",
  "Winawer et al. (2007, *PNAS* 104, 7780); Gleitman & Papafragou (2005) 'Language and thought', in *Cambridge Handbook of Thinking and Reasoning*."),
 ("universal","Thought is largely independent","Human concepts are largely shared and language mainly expresses thoughts we would have anyway.",
  ["Pre-linguistic infants have rich concepts","Translation is almost always possible","Effects shrink when tasks are non-verbal"],
  NS,"Robust non-verbal differences that track language and survive controls for culture.",
  "Pinker (1994) *The Language Instinct*, ch. 3 ('Mentalese'); McWhorter (2014) *The Language Hoax*."),
 ],[R_LING,R_ASKL])
t("cat-mind","Origins of Language","Did the capacity for language evolve gradually through natural selection, or appear suddenly with a single key innovation?",
 "How language began frames what makes humans distinctive and what can be learned from other animals.","tree",[
 ("gradual","Gradual evolution","Language evolved in stages, each one useful, under selection for communication.",
  ["Complex adaptations usually build up stepwise","Pieces of the capacity appear in other species","Proto-languages could have been useful"],
  NS,"Evidence that the key syntactic operation arose in a single step with no functional intermediates.",
  "Pinker & Bloom (1990, *Behav. Brain Sci.* 13, 707); Jackendoff (2002) *Foundations of Language*."),
 ("sudden","Sudden emergence","A single recent change, the combinatorial operation 'Merge', gave rise to the language faculty, first as a tool for thought.",
  ["Recursion is all-or-nothing","Language appears late and quickly in the record","No animal shows the core operation"],
  NS,"Discovery of animal communication with genuine hierarchical, recursive structure.",
  "Berwick & Chomsky (2016) *Why Only Us*; Hauser, Chomsky & Fitch (2002, *Science* 298, 1569)."),
 ],[R_LING,R_ASKL])
t("cat-mind","Critical Period for Language","Is there a biologically limited window for learning language to native level?",
 "The answer shapes when schools teach languages, how immigrants are supported and how deaf children get access to language.","clock",[
 ("critical","A real critical period","Language-learning ability declines with maturation, so native-like grammar is rarely reached by late starters.",
  ["Late starters rarely reach native-like grammar","Deprived children struggle to acquire language later","Large datasets show a sharp age effect"],
  HTP,"Large numbers of adult beginners reaching native-like attainment across grammar, sound and vocabulary.",
  "Lenneberg (1967) *Biological Foundations of Language*; Johnson & Newport (1989, *Cogn. Psychol.* 21, 60); Hartshorne, Tenenbaum & Pinker (2018, *Cognition* 177, 263)."),
 ("noperiod","Gradual decline, not a window","Age effects reflect input, motivation and use, and adults can learn languages very well.",
  ["Adults learn faster at first","Decline is gradual, not a cliff","Immersion and motivation explain much of the gap"],
  NS,"A sharp, maturation-timed drop that remains after controlling for input and experience.",
  "Birdsong (1999) *Second Language Acquisition and the Critical Period Hypothesis*; Hakuta, Bialystok & Wiley (2003, *Psychol. Sci.* 14, 31)."),
 ],[R_LL,R_ASKL])
t("cat-mind","Animal Language","Do any animals have language, or is it uniquely human?",
 "Claims about apes, birds and whales test what counts as language and what makes it special.","speaker",[
 ("continuum","A continuum with other species","Animal communication shares key features with language, including meaningful call combinations.",
  ["Many species combine calls with meaning","Apes learn hundreds of symbols","Language traits evolved, so precursors should exist"],
  BONOBO,"Reanalyses showing that reported animal compositionality is a statistical artefact.",
  "Berthet, Surbeck & Townsend (2025, *Science* 388, 104); Savage-Rumbaugh et al. (1993) *Language Comprehension in Ape and Child*."),
 ("unique","Language is uniquely human","No animal system has open-ended, hierarchical syntax, so language is unique to humans.",
  ["No animal shows recursive structure","Ape signing did not show syntax","Claims of animal compositionality are fragile"],
  NS,"A replicated animal system with productive, hierarchical, meaningful combination.",
  "Terrace et al. (1979, *Science* 206, 891) 'Can an ape create a sentence?'; Hauser, Chomsky & Fitch (2002)."),
 ],[R_LING])
t("cat-mind","Recursion as the Core of Language","Is recursion, embedding phrases within phrases, present in every human language?",
 "If one language lacks recursion, the claim that recursion is the core of the language faculty is challenged.","loop",[
 ("universal","Recursion is universal","Every human language has, or can have, recursive embedding, because recursion is the core of the faculty.",
  ["Children of any community learn embedding languages","Apparent gaps reflect analysis, not capacity","Recursion is needed for unbounded expression"],
  NS,"Well-documented languages with no embedding of any kind under independent analysis.",
  "Hauser, Chomsky & Fitch (2002, *Science* 298, 1569); Nevins, Pesetsky & Rodrigues (2009, *Language* 85, 355)."),
 ("notuniversal","Recursion is optional","Some languages, such as Pirahã, appear to lack syntactic embedding, so recursion is a cultural option, not a universal.",
  ["Field data from Pirahã show no embedding","Languages differ more than theory predicts","Recursion can live in discourse rather than syntax"],
  NS,"Independent corpus analysis demonstrating embedding in Pirahã.",
  "Everett (2005, *Curr. Anthropol.* 46, 621); Evans & Levinson (2009, *Behav. Brain Sci.* 32, 429)."),
 ],[R_LING,R_ASKL])
t("cat-mind","The Bilingual Advantage","Does speaking two languages sharpen general thinking skills such as attention and self-control?",
 "Parents, schools and governments often cite a cognitive bonus when promoting bilingualism.","puzzle",[
 ("advantage","A real cognitive advantage","Managing two languages trains executive control and may delay dementia symptoms.",
  ["Early studies found faster conflict resolution","Clinic studies suggest later dementia onset","The mechanism is plausible"],
  NS,"Large preregistered studies showing no advantage on any executive measure.",
  "Bialystok, Craik & Freedman (2007, *Neuropsychologia* 45, 459); Bialystok, Craik & Luk (2012, *Trends Cogn. Sci.* 16, 240)."),
 ("noadvantage","No reliable advantage","After correcting for publication bias the bilingual advantage disappears; bilingualism is valuable for other reasons.",
  ["Meta-analyses find bias-driven effects","Large samples find nothing","Confounds with immigration and status are hard to remove"],
  LEHT,"A well-powered, preregistered replication finding a consistent advantage.",
  "Paap & Greenberg (2013, *Cogn. Psychol.* 66, 232); Lehtonen et al. (2018, *Psychol. Bull.* 144, 394)."),
 ],[R_LL,R_ASKL])

# ---------- Meaning, Grammar and Theory ----------
t("cat-theory","Do Language Models Understand","Do large language models understand language, understand it in part, or only reproduce its statistical form?",
 "Chatbots now produce fluent text, and what they understand bears on trust, teaching and theories of meaning.","robot",[
 ("understand","They understand","Models that use language competently across contexts understand it in the sense that matters.",
  ["Behaviour is the test we apply to people","Models generalise to new tasks","Internal representations track meaning"],
  NLPS,"Systematic failures on simple meaning tests that any competent speaker passes.",
  "Piantadosi & Hill (2022) 'Meaning without reference in large language models' (arXiv); Michael et al. (2023, ACL) NLP Community Metasurvey."),
 ("partial","Partial, functional understanding","Models capture much of linguistic form and some meaning, but lack grounding in perception and action.",
  ["They are strong on form, weaker on world knowledge","Multimodal training adds grounding","Understanding comes in degrees"],
  NS,"A clear account showing either full grounding or none.",
  "Mahowald et al. (2024, *Trends Cogn. Sci.* 28, 517) 'Dissociating language and thought in large language models'."),
 ("parrot","They only model form","Text-only training gives access to form, not meaning, so models are 'stochastic parrots'.",
  ["Meaning links words to the world and to intentions","Models hallucinate fluently","Form alone cannot fix reference"],
  NS,"A text-only model that reliably learns reference and communicative intent.",
  "Bender & Koller (2020, ACL) 'Climbing towards NLU'; Bender et al. (2021, FAccT) 'On the dangers of stochastic parrots'."),
 ],[R_LT,R_LING],)
t("cat-theory","Meaning: Use or Truth","Is meaning best explained by truth conditions and reference, or by how words are used in social practice?",
 "The two traditions give different accounts of what dictionaries, translators and language models are capturing.","book",[
 ("truth","Truth conditions and reference","To know a sentence's meaning is to know what the world must be like for it to be true.",
  ["Explains entailment and contradiction","Compositional rules predict new sentences","Names and kinds pick out things"],
  NS,"A use-based theory that matches formal semantics on entailment and composition.",
  "Davidson (1967, *Synthese* 17, 304) 'Truth and meaning'; Kripke (1980) *Naming and Necessity*; Montague (1970) 'Universal grammar'."),
 ("use","Meaning is use","Meaning lies in how words are used in shared activities, and truth conditions are one use among many.",
  ["Most talk is not stating facts","Meanings shift with context and community","Usage data predict meaning well"],
  NS,"A use theory unable to explain systematic entailment.",
  "Wittgenstein (1953) *Philosophical Investigations*; Austin (1962) *How to Do Things with Words*; Brandom (1994) *Making It Explicit*."),
 ],[R_PHIL,R_LING])
t("cat-theory","Formal or Functional Linguistics","Should linguistics explain grammar as an autonomous formal system, or through the communicative functions it serves?",
 "The choice shapes training, theory and what counts as evidence across the field.","grid",[
 ("formal","Autonomous formal grammar","Grammar is a formal system that can and should be studied apart from use.",
  ["Grammatical judgements are independent of meaning","Formal models make precise predictions","Function cannot explain arbitrary structure"],
  NS,"Functional explanations that predict the full range of formal constraints.",
  "Chomsky (1957) *Syntactic Structures*; Newmeyer (1998) *Language Form and Language Function*."),
 ("functional","Grammar shaped by use","Grammar is shaped by communication, processing and history, and must be explained through them.",
  ["Frequency shapes structure","Cross-linguistic patterns reflect processing pressures","Grammaticalisation shows function becoming form"],
  NS,"Formal constraints with no plausible functional or historical source.",
  "Halliday (1985) *An Introduction to Functional Grammar*; Givón (1979) *On Understanding Grammar*; Goldberg (2006) *Constructions at Work*."),
 ],[R_LING,R_ASKL])
t("cat-theory","Language Universals","Do languages share deep universals, or is diversity the main fact about human language?",
 "Whether universals exist decides what typologists look for and what theories must explain.","grid",[
 ("universals","Deep universals","Beneath surface variety, all languages obey shared principles that reflect the human language faculty.",
  ["Implicational universals recur worldwide","Children everywhere acquire language on a similar schedule","Many logically possible grammars never occur"],
  GRAM,"Well-described languages that violate each proposed universal.",
  "Greenberg (1963) 'Some universals of grammar'; Baker (2001) *The Atoms of Language*."),
 ("diversity","Diversity is the rule","Most proposed universals have exceptions, and the patterns that remain reflect history and function.",
  ["Counter-examples keep emerging from fieldwork","Patterns track language families","Universal grammar has not survived contact with data"],
  NS,"A universal that holds across all well-documented languages and resists historical explanation.",
  "Evans & Levinson (2009, *Behav. Brain Sci.* 32, 429) 'The myth of language universals'; Dunn et al. (2011, *Nature* 473, 79)."),
 ],[R_LING])
t("cat-theory","Language: For Thought or Communication","Is language primarily a tool for communication, or primarily a system for thinking?",
 "The answer shapes theories of the language faculty and of what language models can and cannot do.","speech",[
 ("thought","Primarily for thought","Language evolved and functions first as a system for structuring thought; communication is secondary.",
  ["Inner speech structures reasoning","Syntax suits thought better than signalling","Language enables combining concepts across domains"],
  NS,"Evidence that people without language reason normally across domains.",
  "Chomsky (2016) *What Kind of Creatures Are We?*; Carruthers (2002, *Behav. Brain Sci.* 25, 657)."),
 ("communication","Primarily for communication","Language is mainly a tool for communication; people with severe aphasia can still reason, and brain language areas are separate from reasoning areas.",
  ["Aphasia leaves reasoning intact","Language regions disengage during maths and logic","Languages are shaped for efficient transmission"],
  NS,"Evidence that reasoning depends on the language network.",
  "Fedorenko, Piantadosi & Gibson (2024, *Nature* 630, 575) 'Language is primarily a tool for communication rather than thought'; Gibson et al. (2019, *Trends Cogn. Sci.* 23, 1087) 'How efficiency shapes human language'."),
 ],[R_LING,R_PHIL])
t("cat-theory","Language Models and Linguistic Theory","Do large language models undermine the theory of innate universal grammar, or tell us little about human language?",
 "Models now learn grammar from text alone, which some take as evidence against innateness.","chip",[
 ("refute","Models challenge innateness","Models learn rich grammar from data without built-in universal grammar, weakening poverty-of-stimulus arguments.",
  ["Models acquire hierarchical syntax from text","They make human-like grammaticality judgements","They are testable theories of learning"],
  NS,"Evidence that models need far more data than children and fail on core constructions.",
  "Piantadosi (2023) 'Modern language models refute Chomsky's approach to language' (LingBuzz); Warstadt & Bowman (2022) 'What artificial neural networks can tell us about human language acquisition'."),
 ("irrelevant","Models tell us little about humans","Models are trained on vastly more data than children hear and learn impossible languages as easily as possible ones.",
  ["Children learn from millions, not trillions, of words","Models do not distinguish possible from impossible languages","Prediction is not explanation"],
  NS,"Models trained on child-scale input reaching child-like grammar and rejecting impossible languages.",
  "Chomsky, Roberts & Watumull (2023) 'The false promise of ChatGPT', *The New York Times*, 8 March; Kallini et al. (2024, ACL) 'Mission: impossible language models'."),
 ],[R_LT,R_LING])
t("cat-theory","Metaphor and Cognition","Is metaphor a basic structure of thought, or a matter of language and rhetoric?",
 "If metaphor is conceptual, everyday talk about time, argument and morality reveals how people think.","spark",[
 ("conceptual","Metaphor structures thought","We think about abstract domains through mappings from concrete ones: argument is war, time is money.",
  ["Metaphor patterns are systematic across expressions","They appear in gesture and reasoning","Priming studies show metaphorical framing effects"],
  NS,"Evidence that metaphorical expressions are processed as dead idioms without any conceptual mapping.",
  "Lakoff & Johnson (1980) *Metaphors We Live By*; Thibodeau & Boroditsky (2011, *PLoS ONE* 6, e16782)."),
 ("linguistic","Metaphor is a matter of language","Metaphors are a feature of language use and interpretation; most conventional ones are processed like literal word senses.",
  ["Conventional metaphors are understood as quickly as literal phrases","Conceptual mappings are posited after the fact","Framing effects are small and fragile"],
  NS,"Robust, replicated evidence that conceptual mappings are activated in online comprehension.",
  "Davidson (1978, *Crit. Inquiry* 5, 31) 'What metaphors mean'; Glucksberg (2001) *Understanding Figurative Language*."),
 ],[R_LING,R_PHIL])

# ---------- Correctness and Change ----------
t("cat-norm","Prescribe or Describe","Should grammars, dictionaries and style guides lay down correct usage, describe how people actually speak, or do both for different purposes?",
 "The answer governs how dictionaries are edited, how teachers mark and how 'errors' are treated in public life.","scale",[
 ("prescribe","Prescribe correct usage","Clear rules of correct usage protect clarity and give learners a reliable standard.",
  ["Rules aid clarity and precision","Learners and writers want guidance","Standards hold a community of readers together"],
  NS,"Evidence that prescriptive rules fail to improve clarity for readers.",
  "Fowler (1926) *A Dictionary of Modern English Usage*; Strunk & White (1959) *The Elements of Style*."),
 ("describe","Describe actual usage","Linguistics and dictionaries should record how language is used; 'correctness' is a social judgement, not a linguistic fact.",
  ["Many 'rules' were invented by grammarians","All varieties are rule-governed","Usage changes regardless of rules"],
  NS,"A prescriptive rule that tracks a real gain in comprehension across readers.",
  "Milroy & Milroy (1985) *Authority in Language*; Huddleston & Pullum (2002) *The Cambridge Grammar of the English Language*."),
 ("both","Standards with descriptive grounding","Style guides can give advice for formal writing while grounding it in evidence of usage and admitting it is convention.",
  ["Formal registers need conventions","Advice should rest on usage evidence","Different purposes need different norms"],
  NS,"Evidence that evidence-based style advice is ignored or makes no difference.",
  "Pinker (2014) *The Sense of Style*; Curzan (2014) *Fixing English*; Cameron (1995) *Verbal Hygiene*."),
 ],[R_GRAM,R_LING])
t("cat-norm","Is Language Declining","Is the language getting worse through sloppy usage, texting and lost distinctions, or simply changing as it always has?",
 "Complaints about decline are centuries old and shape education policy and public debate.","arrow",[
 ("decline","Standards are declining","Lost distinctions, careless grammar and shrinking vocabulary are degrading the language's precision.",
  ["Useful distinctions disappear (fewer/less, imply/infer)","Formal writing skills appear weaker","Constant informality erodes registers"],
  NS,"Evidence that expressive precision is unchanged by the changes complained of.",
  "Truss (2003) *Eats, Shoots & Leaves*; Humphrys (2007) 'I h8 txt msgs: how texting is wrecking our language', *Daily Mail*, 24 September."),
 ("change","Change, not decay","All living languages change; each era's complaints mistake change for decay and the language stays as expressive as ever.",
  ["Every generation has complained","Lost forms are replaced by new ones","No language is more or less logical"],
  NS,"A measurable loss of expressive capacity that is not offset by innovation.",
  "Aitchison (1991) *Language Change: Progress or Decay?*; Crystal (2006) *The Fight for English*."),
 ],[R_GRAM,R_LING])
t("cat-norm","Singular They","Should singular *they*, including for a known person who is non-binary, be accepted as standard English?",
 "Style guides, dictionaries and workplaces have had to decide, and the answer affects how people are referred to.","speech",[
 ("accept","Accept singular they","Singular they has centuries of use and is the clearest way to refer to people without assuming gender.",
  ["Chaucer and Austen used it","Major style guides now accept it","It respects people's identities"],
  MW,"Evidence that singular they causes significant comprehension difficulty for readers.",
  "Baron (2020) *What's Your Pronoun?*; American Psychological Association (2019) *Publication Manual*, 7th ed., §4.18; Merriam-Webster (2019) Word of the Year."),
 ("reject","Keep they plural in formal writing","Singular they, especially for a specific known person, can confuse readers, and formal prose should rephrase.",
  ["Number agreement aids clarity","Rewriting avoids ambiguity","Change should come slowly in formal registers"],
  NS,"Experimental evidence that readers process specific singular they as easily as he or she.",
  KNONE),
 ],[R_GRAM,R_LING])
t("cat-norm","Language Academies","Should an official academy regulate a language's grammar, spelling and vocabulary?",
 "French, Spanish and other languages have academies; English has none, and their authority is disputed.","seal",[
 ("academy","An academy should regulate","An academy gives a language a stable, shared standard and defends it against chaotic change.",
  ["Shared standards help learners and law","Academies coordinate across countries","Somebody must decide spelling and terminology"],
  ACAD,"Evidence that academy rulings make no difference to usage.",
  "Académie française statutes (1635); Real Academia Española and ASALE (2010) *Ortografía de la lengua española*."),
 ("usage","Usage should decide","Speakers, not committees, make a language; academies are slow, and their rulings are widely ignored.",
  ["Usage moves faster than committees","English thrives without an academy","Rulings often encode one elite's taste"],
  NS,"A language whose academy decisions reliably shape everyday usage.",
  "Milroy & Milroy (1985) *Authority in Language*; Johnson (1755), preface to *A Dictionary of the English Language*."),
 ],[R_LING,R_ETYM])
t("cat-norm","Gender-Inclusive Language","Should writers and institutions adopt gender-inclusive forms (such as the French *point médian* or German *Gendersternchen*), leave them optional, or resist them?",
 "Governments, schools and academies in several countries have issued rulings, and the forms are politically charged.","scale",[
 ("adopt","Adopt inclusive forms","Generic masculine forms make women and non-binary people less visible, and inclusive forms correct this.",
  ["Generic masculines bias mental images towards men","Language should reflect equality","Readers adapt quickly"],
  NS,"Evidence that generic masculine forms are read as gender-neutral.",
  "Gygax et al. (2008, *Lang. Cogn. Process.* 23, 464); Sczesny, Formanowicz & Moser (2016, *Front. Psychol.* 7, 25)."),
 ("optional","Leave them optional","Writers should be free to choose; neither bans nor mandates fit a living language.",
  ["Mandates and bans both politicise language","Practice is still settling","Different genres need different solutions"],
  NS,"Evidence that an optional regime leads to confusion that harms readers.",
  KNONE),
 ("resist","Resist special forms","Typographic forms such as the *point médian* and gender star damage readability and the unity of the written language.",
  ["They are hard to read aloud and for learners","They break grammatical agreement","Official orthography bodies have rejected them"],
  RAT,"Readability studies showing no cost from the special forms.",
  "Académie française (26 October 2017) 'Déclaration sur l'écriture dite inclusive'; Rat für deutsche Rechtschreibung (15 December 2023) explanation of criteria."),
 ],[R_LING],True)
t("cat-norm","Spelling Reform","Should irregular spelling systems such as English be reformed to match pronunciation more closely?",
 "Spelling affects how quickly children learn to read, and reforms have been carried out in German, Portuguese and Dutch.","book",[
 ("reform","Reform spelling","Irregular spelling slows literacy and wastes school time; regular systems are learned faster.",
  ["Children learn regular orthographies faster","Reforms have been carried out elsewhere","Spelling has changed before"],
  NS,"Evidence that reading acquisition is no faster in regular orthographies.",
  "Seymour, Aro & Erskine (2003, *Br. J. Psychol.* 94, 143); Portuguese Language Orthographic Agreement (1990)."),
 ("keep","Keep historical spelling","Spelling preserves etymology and links related words, and a reform would cut readers off from the existing written record.",
  ["Spelling shows word families (sign, signature)","Accents differ, so no phonetic spelling fits all","The cost of transition is huge"],
  NS,"A reform that preserved access to older texts at low cost.",
  "Chomsky & Halle (1968) *The Sound Pattern of English* (spelling as near-optimal); Cook (2004) *The English Writing System*."),
 ],[R_LING,R_TEACH])
t("cat-norm","Dialect in the Classroom","Should schools treat students' home dialects as legitimate in class and assessment, or prioritise the standard variety?",
 "How teachers treat dialect affects students' confidence, grades and access to opportunity.","school",[
 ("dialect","Value home dialects","Every dialect is rule-governed, and students learn best when their language is respected, including in assessed work.",
  ["Correcting home speech shames students","Dialects are systematic","Code-meshing builds on students' strengths"],
  NS,"Evidence that valuing dialects in assessment harms students' later outcomes.",
  "Labov (1969) 'The logic of nonstandard English'; Conference on College Composition and Communication (1974) 'Students' Right to Their Own Language'; Young (2010, *Iowa J. Cult. Stud.* 12, 110)."),
 ("standard","Prioritise the standard","Schools should teach the standard variety thoroughly because it is the language of exams, work and public life.",
  ["Employers and exams expect the standard","Withholding it disadvantages poorer students","Home dialects need no school support"],
  NS,"Evidence that dialect-affirming teaching improves standard-language attainment as much as direct teaching.",
  "Delpit (1988, *Harvard Educ. Rev.* 58, 280) 'The silenced dialogue'; Department for Education (2013) *English Programmes of Study* (Standard English)."),
 ],[R_TEACH,R_LING])

# ---------- Language Policy and Rights ----------
t("cat-policy","An Official National Language","Should a country such as the United States designate an official language?",
 "Official-language status affects government services, citizenship, courts and immigrant inclusion.","flag",[
 ("official","Designate an official language","A single official language unites citizens, aids integration and makes government simpler and cheaper.",
  ["A shared language binds a nation","It motivates newcomers to learn","Multilingual services are costly"],
  EO,"Evidence that official-language laws slow, rather than speed, immigrants' acquisition of the language.",
  "Executive Order 14224 (2025) 'Designating English as the Official Language of the United States'; Huntington (2004) *Who Are We?*."),
 ("noofficial","No official language","Official-language laws mainly cut services to people still learning, without speeding learning.",
  ["Immigrants already shift to English within generations","Language access protects health and justice","Diversity is a national strength"],
  NS,"Evidence that language-access services delay integration.",
  "Crawford (2000) *At War with Diversity*; Executive Order 13166 (2000) 'Improving Access to Services for Persons with Limited English Proficiency'."),
 ],[R_LING],True)
t("cat-policy","Endangered Languages","Should endangered languages be actively revitalised, documented for the record, or left to the choices of their speakers' communities?",
 "Nearly half the world's languages are endangered, and resources for saving them are scarce.","leaf",[
 ("revitalise","Revitalise them","Communities have a right to their languages, and revitalisation programmes such as immersion schools can reverse shift.",
  ["Hebrew, Hawaiian and Māori show revival is possible","Language is tied to identity and wellbeing","Loss is often the result of past coercion"],
  ETH,"Evidence that revitalisation programmes rarely produce new first-language speakers.",
  "Fishman (1991) *Reversing Language Shift*; Hinton & Hale (eds., 2001) *The Green Book of Language Revitalization in Practice*; UNESCO International Decade of Indigenous Languages (2022–2032)."),
 ("document","Document them","With limited resources, the priority is to record grammars, dictionaries and texts before the last speakers are gone.",
  ["Each lost language is lost data for science","Documentation also supports later revival","It can be done at scale"],
  GRAM,"Evidence that documentation without community use has no value to communities.",
  "Krauss (1992, *Language* 68, 4) 'The world's languages in crisis'; Himmelmann (1998, *Linguistics* 36, 161)."),
 ("natural","Respect speakers' choices","Language shift is often a rational choice by speakers, and outsiders should not impose preservation.",
  ["Speakers may want economic opportunity","Preservation can be paternalistic","Languages have always come and gone"],
  NS,"Evidence that speakers who shifted would have chosen otherwise with full information.",
  "Ladefoged (1992, *Language* 68, 809) 'Another view of endangered languages'."),
 ],[R_LING])
t("cat-policy","Mother-Tongue Education","Should children begin school in their home language, or in a national or global language from the start?",
 "Hundreds of millions of children are taught in a language they do not speak at home.","school",[
 ("mother","Start in the mother tongue","Children learn to read and learn content best in a language they understand, then add other languages.",
  ["Reading transfers across languages","Early comprehension drives later achievement","Home languages gain status"],
  GEM,"Large trials showing no learning advantage from mother-tongue-first schooling.",
  "UNESCO (1953) *The Use of Vernacular Languages in Education*; World Bank (2021) *Loud and Clear: Effective Language of Instruction Policies for Learning*."),
 ("early","Start in the national or global language","Early immersion in the language of opportunity gives children the best start and avoids an extra transition.",
  ["Parents often demand English-medium schools","Materials and teachers are scarce in many languages","Early exposure helps acquisition"],
  NS,"Evidence that early-exit immersion produces better long-run outcomes than mother-tongue-first schooling.",
  KNONE),
 ],[R_TEACH,R_LING])
t("cat-policy","English as a Global Language","Is the spread of English as the world's lingua franca a benefit, or a form of linguistic imperialism?",
 "English dominates science, business and the internet, affecting who gets heard.","globe",[
 ("benefit","A shared benefit","A common lingua franca lowers barriers and opens science, trade and culture to everyone.",
  ["Shared language aids cooperation","Most speakers chose to learn it","It belongs to its non-native speakers too"],
  ENG,"Evidence that English spread harms the economic prospects of non-native speakers overall.",
  "Crystal (1997) *English as a Global Language*; Van Parijs (2011) *Linguistic Justice for Europe and for the World*."),
 ("imperialism","Linguistic imperialism","English dominance entrenches inequality and displaces local languages, knowledge and voices.",
  ["Native speakers gain unearned advantages","Local languages lose domains","Research in other languages is overlooked"],
  NS,"Evidence that English spread has not displaced other languages from key domains.",
  "Phillipson (1992) *Linguistic Imperialism*; Skutnabb-Kangas (2000) *Linguistic Genocide in Education — or Worldwide Diversity and Human Rights?*."),
 ],[R_LING,R_LL])
t("cat-policy","Protecting a Minority Language by Law","Should governments legally require the use of a threatened official language, as Quebec does for French, or leave language choice to individuals and businesses?",
 "Language laws affect signs, workplaces, schooling and services, and can provoke court challenges.","shield",[
 ("protect","Protect it by law","A minority language surrounded by a dominant one needs legal protection in work, schools and public life to survive.",
  ["Market forces favour the dominant language","Language laws have stabilised French in Quebec","Equality requires a secure public space for the language"],
  QC,"Evidence that legal protection does not slow shift towards the dominant language.",
  "Charter of the French Language (1977); Bill 96, S.Q. 2022, c. 14; Patten (2014) *Equal Recognition*."),
 ("choice","Leave it to choice","Language laws restrict freedom of expression and burden minorities and businesses; support beats compulsion.",
  ["Compulsion breeds resentment","Laws can infringe minority rights","Incentives and quality schooling work better"],
  NS,"Evidence that voluntary measures alone prevent shift in a minority language.",
  "*Ford v. Quebec (Attorney General)*, [1988] 2 S.C.R. 712; Kymlicka (1995) *Multicultural Citizenship*."),
 ],[R_LING])
t("cat-policy","Sign Language and Deaf Children","Should deaf children be given a sign language from birth, or be raised mainly through spoken language with hearing technology?",
 "Most deaf children are born to hearing parents, who must decide quickly with conflicting advice.","hand",[
 ("sign","Sign language from birth","Every deaf child should get full access to a natural sign language early, alongside spoken language if wished, to avoid language deprivation.",
  ["Sign gives full, immediate access to language","Language deprivation harms cognition","Sign does not block speech"],
  WFD,"Evidence that early signing reduces spoken-language outcomes when access to sign is fluent.",
  "Humphries et al. (2012, *Harm Reduct. J.* 9, 16); Stokoe (1960) *Sign Language Structure*; UN CRPD (2006) Arts. 21 and 24."),
 ("spoken","Spoken language first","With early cochlear implants, focusing on spoken language gives the best spoken outcomes and access to the hearing world.",
  ["Most parents are hearing","Implant outcomes are strong","Observational data favour spoken-only input"],
  GEERS,"Randomised or well-controlled evidence that fluent sign plus implants beats spoken-only input.",
  "Geers et al. (2017, *Pediatrics* 140, e20163489); Niparko et al. (2010, *JAMA* 303, 1498) 'Spoken language development in children following cochlear implantation'."),
 ],[R_DEAF],True)
t("cat-policy","Language Tests for Residence and Citizenship","Should countries require migrants to pass a language test for settlement or citizenship?",
 "Many countries are raising language requirements, which affects who can stay and become a citizen.","lock",[
 ("require","Require a language test","A shared language is essential for work, integration and civic life, so residence should require it.",
  ["Language predicts employment and earnings","Tests give a clear standard","Citizens should be able to take part in public life"],
  UKENG,"Evidence that language tests do not improve integration outcomes.",
  "Home Office (2026) 'Higher standard of English now required to settle in the UK'; Rocca, Carlsen & Deygers (2020) *Linguistic Integration of Adult Migrants: Requirements and Learning Opportunities* (Council of Europe and ALTE)."),
 ("oppose","Oppose test requirements","Tests exclude older, poorer and less-schooled migrants without improving integration; support for learning works better.",
  ["Tests filter by class and education","Integration happens through work and community","Free classes help more than tests"],
  NS,"Evidence that tests raise language learning more than equally funded free classes.",
  "Shohamy (2009) 'Language tests for immigrants: why language? why tests? why citizenship?', in Hogan-Brun et al. (eds.) *Discourses on Language and Integration*."),
 ],[R_LL],True)

# ---------- Translation and Technology ----------
t("cat-tech","Machines and Translators","Will machine translation replace human translators, change their work into post-editing, or leave the core of translation to humans?",
 "Translation is among the professions most exposed to language technology.","robot",[
 ("replace","Machines will replace most translators","For most commercial and informational text, machine output is good enough and far cheaper.",
  ["Quality has risen sharply","Most text is informational, not literary","Cost and speed decide the market"],
  POPEL,"Evidence that demand for human translators rises as machine use grows.",
  "Popel et al. (2020, *Nat. Commun.* 11, 4381); Vaswani et al. (2017, NeurIPS) 'Attention is all you need'."),
 ("postedit","Humans and machines together","The future is human post-editing and review of machine output, with humans responsible for quality.",
  ["Post-editing is faster than translating from scratch","Machines still make serious errors","Clients need someone accountable"],
  NS,"Evidence that post-editing yields no productivity gain or poorer quality.",
  "Green, Heer & Manning (2013, CHI) 'The efficacy of human post-editing for language translation'; ISO 18587:2017 (post-editing of machine translation output)."),
 ("human","Translation stays human","Translation is interpretation and rewriting for readers, which machines imitate without understanding.",
  ["Literary and legal texts need judgement","Machine errors can be dangerous","Cultural knowledge cannot be scraped"],
  SOA,"Blind evaluations in which readers prefer machine literary translations.",
  "Hofstadter (2018) 'The shallowness of Google Translate', *The Atlantic*, 30 January; Toral & Way (2018) 'What level of quality can neural machine translation attain on literary text?'."),
 ],[R_TRANS,R_LT])
t("cat-tech","Untranslatability","Are some words and texts untranslatable, or can anything said in one language be said in another?",
 "The question matters for literature, law, philosophy and multilingual institutions.","book",[
 ("untranslatable","Some things are untranslatable","Words such as *saudade* or *Dasein* carry networks of meaning that no equivalent captures, and translation always loses something.",
  ["Concepts are bound to their language","Puns and poetry resist transfer","Philosophical terms carry their histories"],
  NS,"Systematic evidence that readers of good translations grasp the same meanings as original readers.",
  "Cassin (ed., 2004; English ed. 2014) *Dictionary of Untranslatables*; Apter (2013) *Against World Literature*."),
 ("translatable","Everything can be translated","Anything that can be said can be translated, perhaps with paraphrase or a note; untranslatability is overstated.",
  ["Languages can always coin or paraphrase","Translators routinely solve 'impossible' cases","Thought is shared across languages"],
  NS,"A meaning shown to be inexpressible in another language even with paraphrase.",
  "Jakobson (1959) 'On linguistic aspects of translation'; Katz (1978) 'Effability and translation'."),
 ],[R_TRANS,R_PHIL])
t("cat-tech","Foreignising or Domesticating","Should a translation read as if written in the target language, or keep the foreignness of the original?",
 "The choice shapes how literatures and cultures meet, and whose norms prevail.","globe",[
 ("foreignise","Keep the foreignness","Translations should let readers feel the source culture rather than assimilating it to their own norms.",
  ["Smooth translation erases difference","Readers can learn from strangeness","It makes the translator visible"],
  NS,"Reader studies showing foreignising translations reduce understanding without increasing appreciation.",
  "Schleiermacher (1813) 'On the different methods of translating'; Venuti (1995) *The Translator's Invisibility*."),
 ("domesticate","Make it read naturally","A translation should have the effect on its readers that the original had on its own, so it must read naturally.",
  ["Readers deserve fluent prose","Equivalent effect is the goal","Foreignising can feel stilted"],
  NS,"Evidence that natural-reading translations systematically mislead readers about the source.",
  "Nida (1964) *Toward a Science of Translating* (dynamic equivalence); Nida & Taber (1969) *The Theory and Practice of Translation*."),
 ],[R_TRANS])
t("cat-tech","Technology for Small Languages","Should language technology for low-resource languages be built at scale by large firms, or under the control of the language communities themselves?",
 "Speech and translation tools can support or exploit languages with few speakers.","chip",[
 ("scale","Build at scale","Large multilingual models can bring translation and speech tools to hundreds of languages quickly and cheaply.",
  ["Scale makes coverage possible","Open models can be reused","Speakers benefit from tools now"],
  NLLB,"Evidence that large-scale models perform poorly for low-resource languages or harm their communities.",
  "NLLB Team (2024, *Nature* 630, 841) 'Scaling neural machine translation to 200 languages'; Pratap et al. (2024, *J. Mach. Learn. Res.* 25, 97) Massively Multilingual Speech."),
 ("community","Community control","Communities should own their language data and decide how tools are built and used.",
  ["Data taken without consent repeats colonial extraction","Community-built tools are better tuned","Data sovereignty is a right"],
  NS,"Evidence that community-controlled projects cannot match quality or reach.",
  "Carroll et al. (2020, *Data Sci. J.* 19, 43) CARE Principles for Indigenous Data Governance; Nekoto et al. (2020, *Findings of EMNLP*) Masakhane participatory research."),
 ],[R_LT,R_LING],True)
t("cat-tech","Texting and Emoji","Do texting, abbreviations and emoji enrich written language or degrade literacy?",
 "Most everyday writing now happens on phones, and parents and teachers worry about the effects.","speech",[
 ("enrich","A new, rich register","Digital writing is a new informal register with its own conventions; emoji and abbreviations add tone and nuance.",
  ["Texting is writing practice","Emoji work like gesture","Users switch registers easily"],
  NS,"Evidence that heavy texting harms formal writing and spelling.",
  "Crystal (2008) *Txtng: The Gr8 Db8*; McCulloch (2019) *Because Internet*; Plester, Wood & Joshi (2009, *Br. J. Dev. Psychol.* 27, 145)."),
 ("degrade","It erodes literacy","Constant abbreviation and informality spill into formal writing and erode spelling, punctuation and sustained reading.",
  ["Teachers report textisms in essays","Short forms crowd out long reading","Attention spans suffer"],
  NS,"Large studies showing no relationship between texting and literacy.",
  "Humphrys (2007) 'I h8 txt msgs', *Daily Mail*; Baron (2008) *Always On*."),
 ],[R_LING,R_TEACH])
t("cat-tech","Accent Bias in Speech Technology","Is accent and dialect bias in speech recognition a problem requiring audits and rules, or one that more data will fix?",
 "Voice assistants, captions and automated phone lines treat speakers of some accents worse.","speaker",[
 ("audit","Audit and regulate","Error-rate gaps by race and accent are a fairness problem and should be measured and reported before deployment.",
  ["Gaps are large and documented","Captions and services matter for access","Companies have little incentive to fix gaps unaided"],
  KOEN,"Evidence that gaps close quickly without outside pressure.",
  "Koenecke et al. (2020, *PNAS* 117, 7684); Tatman (2017, EACL Workshop on Ethics in NLP) 'Gender and dialect bias in YouTube's automatic captions'."),
 ("data","More data will fix it","The gaps reflect training data, and larger, more varied datasets are already narrowing them.",
  ["Error rates have fallen fast","Weakly supervised models are more robust","Rules could slow improvement"],
  NS,"Evidence that larger models keep the same relative gaps.",
  "Radford et al. (2023, ICML) 'Robust speech recognition via large-scale weak supervision'."),
 ],[R_LT])
t("cat-tech","Screens and Children's Language","Does screen time harm young children's language development?",
 "Parents and paediatricians face strong advice in both directions.","clock",[
 ("harm","Screens harm language","Screen time displaces the conversation young children need, and limits are justified.",
  ["Talk with adults drives language","Background TV cuts interaction","Associations are consistent across studies"],
  BRUSHE,"Randomised evidence that screen limits do not improve language.",
  "Madigan et al. (2020, *JAMA Pediatr.* 174, 665); American Academy of Pediatrics (2016, *Pediatrics* 138, e20162591) 'Media and young minds'."),
 ("overstated","Content and context matter more","Effects are small and depend on content and co-viewing; good programmes watched together can help.",
  ["Effect sizes are small","Educational programmes and co-viewing help","Studies are correlational"],
  MADIGAN,"Experimental evidence of large harms regardless of content.",
  "Linebarger & Walker (2005, *Am. Behav. Sci.* 48, 624); Madigan et al. (2020) on educational programming and co-viewing."),
 ],[R_TEACH])

# ---------- Identity, Power and Speech ----------
t("cat-society","Accent Discrimination","Should accent bias be treated like other discrimination, with legal protection, or is accent a legitimate signal in some jobs?",
 "Accent is a strong marker of class, region and ethnicity, and bias affects hiring and education.","speaker",[
 ("protect","Treat it as discrimination","Accent bias is a proxy for class and ethnicity and should be tackled like other discrimination, including in law.",
  ["Accent bias tracks class and race","It affects hiring and promotion","Most accent judgements are unrelated to competence"],
  SUTTON,"Evidence that accent-based judgements predict job performance.",
  "Lippi-Green (1997; 2nd ed. 2012) *English with an Accent*; Levon, Sharma & Ilbury (2022) *Speaking Up* (Sutton Trust)."),
 ("signal","Intelligibility can matter","In some roles, clear intelligibility to the public is a genuine requirement, and protecting accent outright goes too far.",
  ["Safety-critical communication must be understood","Intelligibility differs from accent","Employers need some discretion"],
  NS,"Evidence that intelligibility requirements are mostly used as cover for bias.",
  KNONE),
 ],[R_LING])
t("cat-society","Slurs and Reclamation","Can groups legitimately reclaim slurs aimed at them, or should such words be retired altogether?",
 "Reclaimed words such as *queer* show that meanings can change, but use by outsiders remains contested.","mask",[
 ("reclaim","Reclamation is legitimate","Targeted groups can take back slurs, defusing them and turning them into marks of pride.",
  ["*Queer* has been reclaimed in scholarship and everyday use","In-group use changes what words do","Banning words cedes power to the original users"],
  NS,"Evidence that in-group reclamation increases out-group harmful use.",
  "Brontsema (2004, *Colorado Res. Linguist.* 17) 'A queer revolution'; Anderson & Lepore (2013, *Noûs* 47, 25) 'Slurring words'; Galinsky et al. (2013, *Psychol. Sci.* 24, 2020)."),
 ("retire","Retire the words","Slurs carry histories of violence that reclamation cannot erase, and they are best taken out of circulation.",
  ["Reclaimed words still wound","Outsiders exploit reclaimed use","Not all group members agree"],
  NS,"Evidence that reclaimed slurs lose their capacity to harm.",
  "Hom (2008, *J. Philos.* 105, 416) 'The semantics of racial epithets'."),
 ],[R_LING,R_PHIL],True)
t("cat-society","Person-First or Identity-First","Should we say 'person with autism' or 'autistic person', 'deaf person' or 'Deaf'?",
 "Style guides, charities and health services have had to choose, and communities disagree.","hand",[
 ("identity","Identity-first","Many autistic and Deaf people regard the characteristic as part of who they are and prefer identity-first terms.",
  ["Communities' own preferences should lead","Person-first can imply something shameful","Deaf culture treats deafness as identity"],
  KENNY,"Surveys showing community members mostly prefer person-first terms.",
  "Kenny et al. (2016, *Autism* 20, 442); Padden & Humphries (1988) *Deaf in America*; Bottema-Beutel et al. (2021, *Autism Adulthood* 3, 18)."),
 ("person","Person-first","Putting the person first emphasises that a condition does not define someone, and is the default in many official guides.",
  ["It avoids defining people by a condition","It is widely used in health and law","Individuals can be asked their preference"],
  NS,"Evidence that person-first terms increase stigma.",
  "Blaska (1993) 'The power of language: speak and write using person first'; American Psychological Association (2019) *Publication Manual*, 7th ed., §5.4."),
 ],[R_DEAF,R_LING])
t("cat-society","Loanwords and Purism","Should languages resist borrowed words, as France's Toubon law does, or welcome borrowing as enrichment?",
 "Borrowing from English is a live issue for many languages, and some states regulate it.","shield",[
 ("purism","Limit borrowing","Official terms in the national language should replace unnecessary borrowings, especially in public life and commerce.",
  ["Unchecked borrowing erodes a language's domains","Native terms are clearer to all citizens","Terminology commissions work"],
  NS,"Evidence that official replacement terms are rarely adopted.",
  "Loi n° 94-665 du 4 août 1994 relative à l'emploi de la langue française (loi Toubon); Conseil constitutionnel, décision n° 94-345 DC (29 July 1994)."),
 ("borrow","Borrowing enriches","All languages borrow and gain from it; resisting loanwords is futile and the public decides.",
  ["English itself is heavily borrowed","Loanwords fill real gaps","Purist coinages often fail"],
  WOLD,"Evidence that heavy borrowing leads to language loss.",
  "Haspelmath & Tadmor (eds., 2009) *Loanwords in the World's Languages*; Thomason & Kaufman (1988) *Language Contact, Creolization, and Genetic Linguistics*."),
 ],[R_ETYM,R_LING])
t("cat-society","Plain Language in Law and Government","Should governments and courts be required to write in plain language, or do legal and technical texts need specialist registers?",
 "Plain-language laws exist in several countries, and readability affects access to rights.","seal",[
 ("plain","Require plain language","Citizens have a right to understand the rules that govern them, and plain language saves money and errors.",
  ["Plain documents reduce mistakes and calls","Readers of all abilities benefit","Standards now exist"],
  NS,"Evidence that plain-language rewrites cause legal uncertainty.",
  "US Plain Writing Act of 2010 (Pub. L. 111-274); ISO 24495-1:2023 *Plain language — Part 1: Governing principles and guidelines*; Kimble (2012) *Writing for Dollars, Writing to Please*."),
 ("specialist","Specialist registers are needed","Legal and technical language is precise because it is specialised; simplifying it risks ambiguity.",
  ["Terms of art have settled meanings","Precision can require complexity","Courts rely on established wording"],
  NS,"Evidence that plain drafting produces more litigation.",
  KNONE),
 ],[R_LING])
t("cat-society","Teaching Grammar in Schools","Should children be taught formal grammar explicitly, or learn it through reading and writing in context?",
 "England tests grammar at age 11, and the evidence on whether it improves writing is disputed.","school",[
 ("explicit","Teach explicit grammar","Knowing grammatical terms and rules gives pupils a shared language for improving writing and learning other languages.",
  ["Metalanguage helps feedback","It supports foreign-language learning","Tests give a clear standard"],
  KS2,"Evidence that explicit grammar teaching does not improve writing.",
  "Department for Education (2013) *English Programmes of Study*, Appendix 2; Myhill et al. (2012, *Res. Pap. Educ.* 27, 139)."),
 ("context","Teach grammar in context","Formal grammar drills do not improve writing; grammar should be taught through pupils' own writing and reading.",
  ["Reviews find no writing benefit from drills","Sentence combining works better","Tests narrow the curriculum"],
  GP,"Evidence that decontextualised grammar teaching improves writing quality.",
  "Andrews et al. (2006, *Br. Educ. Res. J.* 32, 39); Graham & Perin (2007, *J. Educ. Psychol.* 99, 445)."),
 ],[R_TEACH,R_GRAM])
t("cat-society","Who Owns English","Are Indian, Nigerian and Singaporean Englishes standards in their own right, or should learners aim at a native-speaker norm?",
 "Most English speakers are not native speakers, which raises the question of whose English is correct.","globe",[
 ("world","World Englishes are standards","Established varieties used by millions are legitimate standards, and native-speaker norms should not be imposed.",
  ["Most English speakers are non-native","New varieties are rule-governed and stable","Intelligibility, not nativeness, matters"],
  ENG,"Evidence that non-native varieties impede international intelligibility.",
  "Kachru (1985) 'Standards, codification and sociolinguistic realism'; Jenkins (2000) *The Phonology of English as an International Language*."),
 ("native","Teach a native-speaker standard","Learners and employers want a stable reference norm, and native standards offer one.",
  ["A single model is easier to teach","Exams and employers use native norms","Varieties lack codification"],
  NS,"Evidence that learners taught local norms do as well internationally.",
  "Quirk (1990, *English Today* 6(1), 3) 'Language varieties and standard language'."),
 ],[R_LL,R_LING])
assert len(T)==42, len(T)
