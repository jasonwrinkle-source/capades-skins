# Lingua archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["gen","use","typ","psy","nlp","phi","soc","aca","pol","dic","pre","tra","rev","dea","tea","loc","int"]
ID={k:"lin-"+v for k,v in dict(gen="generative",use="usage-based",typ="field-typologist",psy="psycholinguist",nlp="nlp-researcher",
    phi="philosopher",soc="sociolinguist",aca="academy",pol="language-policy",dic="dictionary-editor",pre="usage-columnist",
    tra="translator",rev="revitaliser",dea="deaf-advocate",tea="language-teacher",loc="localisation",int="integration").items()}
DEF={2:((30,25),60),3:((25,25,25),60)}
M=[
 {"gen":((85,-20),40),"use":((-30,75),45)},                                                  #1 innate grammar
 {"psy":((10,80,40),50),"rev":((70,40,-20),50),"gen":((-40,20,70),45)},                      #2 relativity
 {"use":((80,-30),45),"gen":((-20,75),45)},                                                  #3 origins
 {"psy":((80,-10),50),"tea":((10,70),55)},                                                   #4 critical period
 {"gen":((-40,85),40),"use":((70,-10),50)},                                                  #5 animal language
 {"typ":((-30,85),40),"gen":((75,-40),40)},                                                  #6 recursion
 {"psy":((-10,80),50),"tea":((70,0),55),"rev":((60,10),55)},                                 #7 bilingual advantage
 {"nlp":((80,40,-40),45),"use":((20,70,0),55),"phi":((-30,30,70),45)},                       #8 LLM understanding
 {"phi":((80,20),50),"soc":((-10,70),50),"use":((10,65),55)},                                #9 meaning
 {"gen":((85,-30),40),"use":((-20,75),45),"typ":((0,65),55)},                                #10 formal/functional
 {"typ":((-20,80),45),"gen":((70,-20),45)},                                                  #11 universals
 {"use":((-20,80),45),"gen":((75,-10),45)},                                                  #12 thought/communication
 {"nlp":((80,-30),45),"gen":((-50,75),40)},                                                  #13 LLMs and theory
 {"use":((80,-10),50),"phi":((0,70),55)},                                                    #14 metaphor
 {"pre":((85,-30,30),40),"soc":((-40,75,20),45),"dic":((10,50,70),55),"tea":((20,30,65),55)}, #15 prescribe/describe
 {"soc":((-40,80),45),"pre":((70,-10),45)},                                                  #16 decline
 {"dic":((85,-20),45),"pre":((-10,65),50),"aca":((0,60),50)},                                #17 singular they
 {"aca":((85,-20),40),"dic":((-10,75),45)},                                                  #18 academies
 {"aca":((-40,0,80),40),"soc":((70,40,-30),45),"dic":((30,70,0),55)},                        #19 inclusive language
 {"tea":((80,-10),50),"aca":((0,70),50),"pre":((-10,65),50)},                                #20 spelling reform
 {"soc":((85,0),45),"pre":((-30,70),45),"int":((10,60),55)},                                 #21 dialect in class
 {"int":((80,-20),45),"soc":((-30,70),45),"rev":((-20,65),50),"pol":((65,10),50)},           #22 official language
 {"rev":((85,40,-40),40),"typ":((50,75,-10),50),"int":((0,20,60),55)},                       #23 endangered languages
 {"rev":((80,-20),45),"int":((10,65),55),"loc":((20,60),55)},                                #24 mother tongue
 {"loc":((80,-20),45),"rev":((-10,70),45),"soc":((10,65),55)},                               #25 English global
 {"pol":((85,-20),40),"loc":((-10,70),50)},                                                  #26 minority-language law
 {"dea":((85,-20),40),"psy":((40,60),55)},                                                   #27 sign language
 {"int":((85,-30),40),"soc":((-20,70),45),"tea":((10,60),55)},                               #28 language tests
 {"loc":((80,50,-30),45),"nlp":((50,70,0),55),"tra":((-40,10,75),45)},                       #29 machine translation
 {"tra":((80,20),50),"nlp":((-20,70),50),"phi":((20,60),55)},                                #30 untranslatability
 {"tra":((85,-20),45),"loc":((-20,75),50),"pre":((0,60),55)},                                #31 foreignise/domesticate
 {"rev":((-30,80),45),"nlp":((75,20),50)},                                                   #32 small-language tech
 {"soc":((80,-30),45),"pre":((-20,70),45)},                                                  #33 texting and emoji
 {"nlp":((20,80),50),"dea":((70,-10),50),"soc":((70,0),50)},                                 #34 accent bias in ASR
 {"tea":((80,-10),50),"psy":((30,70),55)},                                                   #35 screens
 {"tea":((80,-10),50),"int":((-20,60),55),"pre":((10,60),55)},                               #36 accent discrimination
 {"phi":((80,-10),50),"pre":((0,65),50)},                                                    #37 slurs
 {"dea":((85,-30),40),"pol":((20,65),55),"int":((10,60),55)},                                #38 person/identity-first
 {"aca":((80,-20),45),"dic":((-20,75),45),"pol":((70,0),50),"loc":((-10,65),55)},            #39 loanwords
 {"pol":((80,0),50),"tra":((20,60),55)},                                                     #40 plain language
 {"pre":((80,-10),45),"tea":((20,75),55),"soc":((-10,65),55)},                               #41 grammar teaching
 {"typ":((80,-30),45),"pre":((-10,70),45),"int":((10,60),55)},                               #42 who owns English
]
assert len(M)==len(T)==42
def val(i,k):
    v=M[i].get(k,DEF[len(T[i]["poles"])]); assert len(v[0])==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k)[0]))+f"|{val(i,k)[1]}" for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)[0]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("gen","The Generative Linguist","A syntactician in the Chomskyan tradition who studies the language faculty through formal grammar.",
 "Language is a biological capacity, and grammar is its formal signature.",
 "Holds that grammar is innate, that language is uniquely human and that grammar is an autonomous formal system.",
 "Receptive to recursion as universal, to sudden emergence, to language as a tool for thought, and to the view that language models tell us little about humans.",
 "Closed to claims that language models refute innateness and to treating animal call combinations as language.")
a("use","The Usage-Based Cognitive Linguist","A cognitive linguist who studies how grammar emerges from use, learning and communication.",
 "Grammar is what happens when people talk, again and again.",
 "Holds that language evolved gradually, that it is primarily for communication and that metaphor structures thought.",
 "Receptive to usage-based learning, functional explanation, meaning as use, partial understanding in language models and continuity with animal communication.",
 "Closed to innate universal grammar and to sudden-emergence stories.")
a("typ","The Field Linguist and Typologist","A field linguist who documents little-described languages and compares grammars across the world.",
 "Every language I record breaks someone's universal.",
 "Holds that recursion is not universal, that diversity is the main fact about language and that World Englishes are standards in their own right.",
 "Receptive to documentation of endangered languages, to functional explanation and to community partnership.",
 "Closed to universals inferred from a handful of European languages.")
a("psy","The Psycholinguist","An experimental psycholinguist who studies language learning, processing and bilingualism in the lab.",
 "Show me the effect size.",
 "Holds that linguistic relativity is real but modest, that there is a critical period, and that the bilingual cognitive advantage is not reliable.",
 "Receptive to evidence that screen-time effects depend on content and co-viewing, and to observational data on spoken-language outcomes after cochlear implants.",
 "Closed to strong relativity claims and to effects that do not survive bias correction.")
a("nlp","The NLP Researcher","A computational linguist who builds and evaluates large language models and speech systems.",
 "The models are the most interesting thing to happen to linguistics in decades.",
 "Holds that language models understand language in a meaningful sense, that they challenge innateness arguments and that more varied data will close accent gaps in speech recognition.",
 "Receptive to human-machine post-editing, to building small-language technology at scale and to the view that everything is translatable.",
 "Closed to the 'stochastic parrot' view that models capture only form.")
a("phi","The Philosopher of Language","A philosopher of language working on meaning, reference and slurs.",
 "Meaning is about how words hook onto the world.",
 "Holds that meaning is best explained by truth conditions and reference, and that targeted groups can legitimately reclaim slurs.",
 "Receptive to doubts that text-only models grasp meaning and to treating metaphor as a matter of language.",
 "Closed to the view that meaning is use and nothing more.")
a("soc","The Sociolinguist","A sociolinguist who studies variation, change and language attitudes in communities.",
 "There is no such thing as bad grammar, only grammar people look down on.",
 "Holds that language change is not decay, that home dialects belong in the classroom and that texting is a new register rather than a threat.",
 "Receptive to description over prescription, inclusive forms, opposition to official-language laws and language tests, and auditing of speech-technology bias.",
 "Closed to decline narratives and to the standard variety as uniquely correct.")
a("aca","The Language Academy Member","An elected member of a national language academy that issues rulings on grammar, spelling and vocabulary. Institutional archetype.",
 "A language is a shared inheritance, and someone must keep the deeds.",
 "Holds that an academy should regulate the language, that special inclusive typographic forms should be resisted, and that borrowing should be limited.",
 "Receptive to keeping historical spelling and to formal caution about singular they.",
 "Closed to the view that usage alone decides.")
a("pol","The National Language-Policy Officer","A senior official at a national or provincial language-policy office that oversees an official language. Institutional archetype.",
 "A language with no public space is a language with no future.",
 "Holds that a threatened official language should be protected by law, and that government must write in plain language.",
 "Receptive to limiting loanwords in public life, to official-language status and to person-first defaults in official style.",
 "Closed to leaving a minority language to the market.")
a("dic","The Dictionary Editor","A senior editor at a major national dictionary. Institutional archetype.",
 "We record the language; we don't own it.",
 "Holds that singular they should be accepted as standard.",
 "Receptive to style advice grounded in usage evidence, to usage over academies, to borrowing as enrichment and to leaving inclusive forms optional.",
 "Closed to rulings that ignore how people actually speak and write.")
a("pre","The Usage Columnist","A newspaper usage columnist and style-guide editor who defends standard English.",
 "Clarity is a courtesy to the reader.",
 "Holds that grammars and style guides should prescribe correct usage, and that grammar should be taught explicitly.",
 "Receptive to decline concerns, to a native-speaker standard, to keeping historical spelling and to caution about texting and slurs.",
 "Closed to the view that 'anything goes' and to treating correctness as only a social judgement.")
a("tra","The Literary Translator","A literary translator who works between three languages.",
 "Translation is the art of losing well.",
 "Holds that some things are untranslatable and that translations should keep the foreignness of the original.",
 "Receptive to the view that translation stays human, and to the value of settled terms of art in legal and technical texts.",
 "Closed to the claim that machines will replace translators of literature.")
a("rev","The Indigenous Language Revitaliser","A community language activist who runs immersion classes and a language nest.",
 "Our language is how our grandparents speak to us.",
 "Holds that endangered languages should be revitalised, that children should start school in their mother tongue and that communities should control their language data.",
 "Receptive to a strong reading of linguistic relativity, to the bilingual advantage and to the linguistic-imperialism critique of English.",
 "Closed to the idea that language loss is simply speakers' free choice.")
a("dea","The Deaf Community Advocate","A Deaf advocate and sign-language teacher working with a national Deaf association.",
 "Language deprivation is preventable, and sign language prevents it.",
 "Holds that deaf children should have a sign language from birth and that communities' identity-first terms should be respected.",
 "Receptive to auditing speech technology for accent and dialect bias, because captions and access depend on it.",
 "Closed to spoken-only approaches that withhold sign language.")
a("tea","The Language Teacher","An experienced teacher of English and modern languages in state schools.",
 "Every child can learn another language, and every accent deserves respect.",
 "Holds that spelling should be reformed, that screens harm young children's language and that accent bias should be treated as discrimination.",
 "Receptive to gradual age effects rather than a fixed window, to the bilingual advantage, to grammar taught in context and to standards grounded in usage.",
 "Closed to mocking pupils' accents and to grammar drills that do not improve writing.")
a("loc","The Localisation Industry Manager","A manager at a large translation and localisation company.",
 "Clients want it good, fast and in forty languages by Friday.",
 "Holds that English as a lingua franca is a benefit and that machines will do most commercial translation.",
 "Receptive to natural-reading, domesticated translation, to free language choice for business and to borrowing.",
 "Closed to the view that every translation must be fully human.")
a("int","The Integration Policy Adviser","A senior adviser on migration and integration at an interior ministry. Institutional archetype.",
 "A shared language is the first step to a shared life.",
 "Holds that a country should have an official language and that settlement and citizenship should require a language test.",
 "Receptive to teaching the standard variety, to early schooling in the national language, to person-first official style and to intelligibility requirements in some jobs.",
 "Closed to dropping language requirements for residence.")
assert list(A)==[ID[k] for k in ORDER]
