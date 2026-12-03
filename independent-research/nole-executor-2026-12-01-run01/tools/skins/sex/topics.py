# Sexcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind. Non-explicit, adult-framed.
# Scope (guide registry, authoritative, relayed 2026-12-02 04:52 CST): "Intimacy, eroticism, BDSM, and power exchange".
# Stance skin: each pole is a position people hold about intimacy, desire, consent, kink, power exchange, relationship
# structures and sexual health as a practice. MEDICAL RULE: health topics are mapped, never advised on; no pole is an
# instruction, technique, dose or treatment recommendation. Abortion and gender medicine are out of scope (Polis/Tech).
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results).
NS = "No reliable statistic found."
KNONE = "No published key text found that states this position in its own words; it is stated here from public argument."
CATS = [
 ("cat-desire","Intimacy and Desire"),
 ("cat-consent","Consent and Negotiation"),
 ("cat-kink","Kink and BDSM"),
 ("cat-power","Power Exchange"),
 ("cat-struct","Relationship Structures"),
 ("cat-health","Sexual Health as Practice"),
 ("cat-culture","Sex in Culture"),
 ("cat-pos","Positions and Preferences"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_LGB=R("lgbt")
R_SEX,R_HIV,R_REL,R_SW,R_BDSM,R_POLY,R_ACE,R_SXL=(R("sexualhealth"),R("hivaids"),R("relationships"),R("SexWorkers"),R("BDSMcommunity"),R("polyamory"),R("asexuality"),R("sex"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."
def P(k,l,h,r,s,m,kr): return (k,l,h,r,s,m,kr)

# ---------- Intimacy and Desire ----------
t("cat-desire","Spontaneous or Responsive Desire","Is sexual desire mainly spontaneous, or often a response to closeness and context?",
 "Older models put desire first; later models describe desire that often follows intimacy and arousal, especially in long relationships.","spark",[
 P("spon","Mostly spontaneous","Desire usually comes first and unprompted; its absence signals a problem.",["Many people report it","It is the cultural script","Low spontaneous desire can distress"],NS,"Evidence that responsive desire is as common and as satisfying.",KNONE),
 P("resp","Often responsive","Desire often follows closeness, context and arousal.",["Clinical models describe it","It reframes 'low desire'","It fits long relationships"],NS,"Evidence that responsive models misdescribe most people.",K("basson2000","nagoski2015")),
 ],[R_REL])
t("cat-desire","Mismatched Desire","When partners want different amounts of sex, is closing the gap a shared task or should the lower-desire partner's limit simply stand?",
 "Desire discrepancy is a common reason couples seek sex therapy.","bond",[
 P("share","A shared task","Both partners work on it together, through talk and therapy.",["It is a relationship issue, not one person's fault","Unaddressed gaps erode trust","Therapists report it can shift"],NS,"Evidence that shared work pressures the lower-desire partner.",KNONE),
 P("stand","The no stands","No one is obliged to want more; the gap may simply be accepted or end things.",["Consent cannot be negotiated upward","Pressure harms","Compatibility matters"],NS,"Evidence that accepting the gap harms both partners.",KNONE),
 ],[R_REL])
t("cat-desire","Does More Sex Make Couples Happier?","Does more frequent sex keep making couples happier, or do the gains level off?",
 "Survey research links frequency to well-being but finds the link flattens.","table",[
 P("more","More is better","Frequency is a fair measure of a healthy sex life.",["Frequency tracks closeness","It is measurable","Drops can signal trouble"],NS,"Evidence that gains plateau.",KNONE),
 P("plat","Gains level off","Beyond a moderate level, quality and connection matter more than count.",["Survey data flatten","Pressure to hit a number backfires","Couples differ"],NS,"Evidence that gains keep rising with frequency.",K("muise2016")),
 ],[R_REL])
t("cat-desire","Sexual Fantasies","Are unusual sexual fantasies a common, normal variation, or a sign of something worth worrying about?",
 "Large surveys find that many fantasies thought unusual are widely held.","star",[
 P("norm","Common variation","Fantasy is not action; most 'unusual' fantasies are common.",["Survey evidence","Shame does harm","Fantasy is private"],NS,"Evidence that fantasy predicts harmful acts.",K("joyal2015","lehmiller2018")),
 P("conc","Worth concern","Some fantasies signal risk or need attention.",["Some fantasies rehearse harm","Content can escalate","Clinicians assess risk"],NS,"Evidence that fantasy rarely predicts behaviour.",KNONE),
 ],[R_SXL])
t("cat-desire","Is Pornography Harmful?","Does pornography harm its users and society?",
 SENS+" Researchers and campaigners disagree about harm, addiction and attitudes.","warning",[
 P("harm","Yes, it harms","Shapes expectations and relationships badly.",["Normalises aggression","Early exposure","Damages intimacy"],NS,"Evidence of no harm in well-designed studies.",K("perry2022")),
 P("dep","It depends","Harms vary with use, content and beliefs.",["Distress often tracks moral conflict","Most adults use it without harm","Literacy beats bans"],NS,"Evidence of consistent harm.",K("grubbs2019")),
 ],[R_SEX],risk=True)
t("cat-desire","Compulsive Sexual Behaviour","Is compulsive sexual behaviour a mental disorder?",
 "ICD-11 lists compulsive sexual behaviour disorder; some researchers think 'sex addiction' is a moral label.","puzzle",[
 P("dis","A real disorder","Recognise and treat it.",["People suffer and seek help","ICD-11 recognises it","Diagnosis unlocks care"],NS,"Evidence that it is moral distress rather than a disorder.",K("kraus2018")),
 P("moral","Mostly moral conflict","Distress often comes from values conflict.",["Religiosity predicts self-labelling","Pathologising sex has a history","Avoid moral diagnoses"],NS,"Evidence of disorder independent of moral beliefs.",K("grubbs2019")),
 ],[R_SEX])
# ---------- Consent and Negotiation ----------
t("cat-consent","Consent-Based Rape Law","Should rape law turn on the absence of affirmative consent rather than force?",
 "Spain ('only yes means yes', 2022) and Sweden define rape by lack of consent; other laws still require force or threat.","seal",[
 P("yes","Affirmative consent","Sex without freely expressed consent is rape.",["Freezing is common","Force rules fail victims","Clear standard"],NS,"Evidence that it reverses the burden of proof unfairly.",W["spainlo"]),
 P("force","Force or coercion standard","Require force, threat or exploitation.",["Clear proof standards","Due process","Consent is hard to evidence"],NS,"Evidence that force rules leave many rapes unpunished.",KNONE),
 ],[R_SEX],risk=True)
t("cat-consent","Enthusiastic Consent as the Standard","Should 'enthusiastic' consent be the ethical standard, or is freely willing consent enough?",
 "Campus and education campaigns promote enthusiastic consent; researchers note that people consent for many reasons.","seal",[
 P("enth","Enthusiastic consent","Only an eager yes is a good yes.",["It sets a clear bar","It protects people who freeze","It changes culture"],NS,"Evidence that it misdescribes ordinary willing sex.",KNONE),
 P("will","Willing consent is enough","Free, informed agreement suffices even without enthusiasm.",["People consent for many good reasons","Enthusiasm is hard to read","Law asks for choice, not zeal"],NS,"Evidence that 'willing' standards excuse pressure.",J(K("muehlenhard2016"),W["cpsdef"])),
 ],[R_REL])
t("cat-consent","Advance Consent and Consensual Non-Consent","Can adults validly agree in advance to a scene in which refusal is part of the play?",
 "Some kink practice negotiates scenes beforehand with a safeword; others hold that consent must be live throughout.","lock",[
 P("adv","Valid with negotiation","Prior negotiation and a safeword can make it consensual.",["Adults can set terms","The safeword keeps a live exit","Communities set norms"],NS,"Evidence that advance terms are often breached.",K("newmahr2011")),
 P("live","Consent must stay live","Consent is ongoing and cannot be signed away in advance.",["Consent can be withdrawn at any time","Advance terms blur abuse","The law looks at the moment"],NS,"Evidence that negotiated scenes keep live consent.",W["cpsbdsm"]),
 ],[R_BDSM],risk=True)
t("cat-consent","Consent as a Defence to Injury","Should adults' consent be a defence when injury is caused during consensual BDSM?",
 SENS+" English law has long refused consent as a defence to actual bodily harm or worse; in 2021 Parliament put that into statute.","scale",[
 P("def","Consent should be a defence","Adults may consent to risk in private.",["Autonomy over one's body","Sports and surgery are allowed","The law singles out kink"],NS,"Evidence that the defence shields abusers.",KNONE),
 P("nodef","No defence for serious harm","Consent does not excuse serious harm.",["'Rough sex' claims have been used in killings","The state protects life and health","Consent is hard to prove after harm"],NS,"Evidence that the rule chills consensual practice without protecting anyone.",J(W["da71"],W["cpsbrown"])),
 ],[R_BDSM],risk=True)
t("cat-consent","Removing a Condom Without Consent","Should removing a condom without agreement be named as its own crime, or is it covered by existing consent law?",
 "Some jurisdictions have legislated on 'stealthing'; in England and Wales prosecutors treat conditions on consent as part of the existing test.","shield",[
 P("name","Name it as its own crime","A specific offence makes the wrong visible.",["Victims are unsure it counts","It sends a clear signal","It eases prosecution"],NS,"Evidence that existing law already convicts.",KNONE),
 P("cover","Existing consent law covers it","Consent with conditions is already the test.",["Avoids piecemeal offences","Courts can apply it now","New offences may set lower penalties"],NS,"Evidence that existing law fails to reach it.",W["cpsbdsm"]),
 ],[R_SEX])
t("cat-consent","Intimacy Coordinators","Should film and television productions have to use an intimacy coordinator for intimate scenes?",
 "The role spread across the screen industry after 2017; some actors and directors object to its use as a requirement.","eye",[
 P("req","Require them","A coordinator for every intimate scene.",["Protects performers","Sets clear agreements","Power gaps on set"],NS,"Evidence that coordinators add little.",KNONE),
 P("opt","Leave it to the cast","Use them when the actors want one.",["Experienced actors manage","Rigid rules can hinder work","Cost for small productions"],NS,"Evidence that optional use leaves performers exposed.",KNONE),
 ],[R_REL])
# ---------- Kink and BDSM ----------
t("cat-kink","Is Kink a Disorder?","Is an interest in BDSM or fetish a mental disorder, or only a concern when it causes distress or harm to non-consenting people?",
 "ICD-11 revised the paraphilia categories on evidence and human-rights grounds; studies compare BDSM practitioners with controls.","puzzle",[
 P("not","Not a disorder in itself","Only distress, compulsion or harm to non-consenting people is clinical.",["Studies find practitioners well-adjusted","Diagnosis fed stigma","Classification has changed"],NS,"Evidence of higher harm among practitioners.",K("reed2016","wismeijer2013")),
 P("dis","A clinical concern","Such interests merit clinical attention.",["Some cases involve harm","Clinicians see distress","Escalation worries"],NS,"Evidence that practitioners are as well as controls.",KNONE),
 ],[R_BDSM])
t("cat-kink","Safety Frameworks: SSC or RACK","Should kink safety be framed as 'safe, sane, consensual' or as 'risk-aware consensual kink'?",
 "Both phrases are used in kink communities as ethical frameworks.","shield",[
 P("ssc","Safe, sane, consensual","Keep a clear safety bar.",["Simple and public","Draws a line from abuse","Easy to teach"],NS,"Evidence that 'safe' is misleading for risky play.",KNONE),
 P("rack","Risk-aware consensual kink","Name risk honestly and consent to it informed.",["No activity is risk-free","'Sane' judges others","Informed consent is the core"],NS,"Evidence that it normalises danger.",KNONE),
 ],[R_BDSM])
t("cat-kink","Choking During Sex","Should strangulation during sex be a crime even when the partner agreed?",
 SENS+" In England and Wales non-fatal strangulation became an offence in 2022, with consent a defence unless serious harm is intended or risked; from November 2026 pornography depicting strangulation is also an offence there.","warning",[
 P("ban","A crime, consent or not","No consent defence: the risk is too high.",["Brain injury can be unseen","Consent is often assumed","It is a marker of abuse"],NS,"Evidence that most choking is consensual and harmless.",W["cpa104"]),
 P("uk","Consent defence unless serious harm","Allow consent but not where serious harm is intended or risked.",["Balances autonomy and harm","Courts can judge","Matches the law on injury"],NS,"Evidence that the defence is misused.",W["da70"]),
 P("priv","A private matter for adults","Leave it to adults with ordinary assault law as backstop.",["Autonomy","Criminal law is blunt","Education works better"],NS,"Evidence of hidden injury.",KNONE),
 ],[R_SEX],risk=True)
t("cat-kink","Kink at Pride","Do kink groups belong in Pride marches?",
 "Recurring debate in LGBTQ communities over visibility and family audiences.","star",[
 P("belong","They belong","Kink communities helped build Pride.",["History of the movement","Exclusion repeats stigma","Adults can choose what to see"],NS,"Evidence that kink displays drive away supporters.",KNONE),
 P("family","Keep it family-friendly","Hold kink events separately.",["Children attend","Public consent to see it","Broad support matters"],NS,"Evidence that separation harms kink communities.",KNONE),
 ],[R_BDSM])
t("cat-kink","Where Kink Comes From","Is an interest in kink a normal variation, or often a response to past trauma?",
 "Popular culture often ties kink to trauma; survey studies find no such pattern overall.","leaf",[
 P("var","Normal variation","Most people with kink interests are not traumatised.",["Studies find practitioners well-adjusted","The trauma story stigmatises","Interests have many origins"],NS,"Evidence of higher trauma rates.",K("wismeijer2013")),
 P("trau","Often a trauma response","For many, kink grows from past harm.",["Some practitioners say so","Clinicians see cases","Re-enactment is studied"],NS,"Evidence of no link.",KNONE),
 ],[R_BDSM])
t("cat-kink","Protecting Kink from Discrimination","Should kink practice be protected against discrimination in jobs and child-custody decisions?",
 "Practitioners report losing jobs or custody when their kink is disclosed.","hand",[
 P("prot","Protect it","Private consensual practice should not count against people.",["Private lives","Stigma not evidence","Consistency with other protections"],NS,"Evidence that it bears on parenting or work.",KNONE),
 P("weigh","Let courts and employers weigh it","Context may be relevant.",["Children's welfare first","Some roles need discretion","Case by case"],NS,"Evidence that weighing it is mere prejudice.",KNONE),
 ],[R_BDSM])
# ---------- Power Exchange ----------
t("cat-power","Is Erotic Power Exchange Healthy?","Can consensual erotic dominance and submission be good for the people and couples who practise it?",
 "Small studies of consensual scenes report increased closeness; critics see power play as rehearsing harm.","loop",[
 P("good","It can be healthy","Negotiated power exchange can build trust and closeness.",["Partners report closeness","Consent and aftercare","Play is not life"],NS,"Evidence of harm in practising couples.",K("sagarin2009")),
 P("harm","It rehearses harm","Eroticised power risks normalising domination.",["Power differences are real","Abusers use it as cover","Culture shapes desire"],NS,"Evidence that practising couples do well.",KNONE),
 ],[R_BDSM])
t("cat-power","Full-Time Power Exchange and Coercive Control","Can a consensual full-time power-exchange relationship be told apart from coercive control?",
 SENS+" England and Wales made controlling or coercive behaviour in an intimate relationship a crime in 2015.","eye",[
 P("dist","Yes: consent and exit mark the line","Freely chosen, revisable terms differ from control.",["Exit stays open","Terms are negotiated","Adults choose"],NS,"Evidence that consent erodes over time.",KNONE),
 P("risk","It can mask coercive control","Total power exchange is hard to tell from abuse.",["Control can be gradual","Victims may call it consent","The law looks at effect"],NS,"Evidence that such relationships are rarely abusive.",W["sca76"]),
 ],[R_BDSM],risk=True)
t("cat-power","Can Feminists Submit?","Is erotic submission by women compatible with feminism?",
 "Feminist debate since the 1980s has split over sadomasochism.","scale",[
 P("yes","Yes, it is a choice","Desire is not politics; consent makes it hers.",["Women's own accounts","Policing desire is not feminist","Many women dominate too"],NS,"Evidence that submission reflects social pressure.",KNONE),
 P("no","It reflects inequality","Eroticised submission mirrors male dominance.",["Desire is shaped by culture","Pornography scripts it","Choice is not proof"],NS,"Evidence that desire is independent of culture.",KNONE),
 ],[R_SXL])
t("cat-power","Gendered Dominance Scripts","Should men lead and women follow in sex and relationships?",
 "Some traditionalist and online voices promote male leadership; others call for equal roles.","arrow",[
 P("lead","Men should lead","Complementary roles suit most couples.",["Tradition and faith","Clarity of roles","Many women say they prefer it"],NS,"Evidence that egalitarian couples are happier.",KNONE),
 P("eq","No set roles by sex","Roles, if any, are chosen, not assigned by sex.",["Equality","Desires vary","Scripts can pressure"],NS,"Evidence that set roles serve couples better.",KNONE),
 ],[R_REL])
t("cat-power","Is Professional Domination Sex Work?","Should paid domination be treated in law as sex work?",
 "Professional dominatrices often offer no sexual contact; laws on prostitution may or may not reach them.","star",[
 P("sw","It is sex work","It belongs with other erotic labour, and under the same rights.",["Erotic service","Shared stigma","Solidarity"],NS,"Evidence that it is a distinct trade.",KNONE),
 P("sep","A separate service","Without sexual contact it is not prostitution.",["No sexual contact","Different risks","Legal clarity"],NS,"Evidence that the line is blurred in practice.",KNONE),
 ],[R_SW])
t("cat-power","Age Gaps Between Adult Partners","Should a large age gap between adult partners be treated as a concern in itself?",
 "Online debate over age-gap relationships has grown; the law sets only an age of consent.","scale",[
 P("conc","A concern in itself","Large gaps often carry power imbalances.",["Differences in money and experience","Younger partners can be groomed","Social norms flag it"],NS,"Evidence that age-gap couples fare as well.",KNONE),
 P("adult","Adults' own business","Between adults, age difference is not a problem by itself.",["Autonomy","Many such couples thrive","Judging them is paternalistic"],NS,"Evidence of harm tied to the gap itself.",KNONE),
 ],[R_REL])
# ---------- Relationship Structures ----------
t("cat-struct","Monogamy as the Norm","Is monogamy the best norm, or is consensual non-monogamy as valid?",
 "Consensual non-monogamy is more visible; critics defend monogamy for stability.","bond",[
 P("mono","Monogamy is best","Lifelong partnership is the ideal.",["Stability for children","Commitment","Jealousy is real"],NS,"Evidence that non-monogamous people fare as well.",K("perry2022")),
 P("cnm","Non-monogamy is valid","Consensual non-monogamy is a legitimate choice.",["Stigma is unwarranted","Honesty over cheating","Humans vary"],NS,"Evidence of worse outcomes in open relationships.",K("conley2013","ryan2010")),
 ],[R_REL])
t("cat-struct","Recognising Multi-Partner Relationships","Should law recognise relationships of more than two adults?",
 "A few US cities allow multi-partner domestic partnerships; most law recognises couples only.","grid",[
 P("rec","Recognise them","Partnership rights for more than two.",["Real families exist","Hospital and parental rights","Equality"],NS,"Evidence of exploitation in plural unions.",KNONE),
 P("two","Couples only","Keep law to two people.",["Legal complexity","Risk of coercive polygamy","Marriage's meaning"],NS,"Evidence that recognition works well.",KNONE),
 ],[R_REL])
t("cat-struct","Relationship Hierarchy or Anarchy","Should multiple relationships be ranked, with a primary partner, or held without hierarchy?",
 "Polyamorous practice includes hierarchical models and 'relationship anarchy'.","grid",[
 P("hier","Keep a hierarchy","A primary partnership gives stability.",["Shared homes and children","Clear priorities","Less jealousy"],NS,"Evidence that hierarchy harms secondary partners.",KNONE),
 P("anar","No hierarchy","Each relationship is shaped on its own terms.",["Fairness to every partner","No rules imposed","Autonomy"],NS,"Evidence that anarchy is unstable.",K("easton1997")),
 ],[R_POLY])
t("cat-struct","Opening a Relationship","Can opening a monogamous relationship strengthen it, or does it usually break it?",
 "Advice literature and couples therapists disagree.","arrow",[
 P("str","It can strengthen it","Honest opening can work.",["Honesty","Needs met openly","Many couples report it"],NS,"Evidence that most opened couples split.",K("easton1997")),
 P("frac","It usually breaks it","Opening tends to fracture couples.",["Jealousy","Often a symptom of trouble","Unequal interest"],NS,"Evidence that opened couples do as well.",KNONE),
 ],[R_POLY])
t("cat-struct","Asexuality","Is asexuality a sexual orientation rather than a health problem?",
 "Survey research finds a small share of adults report no sexual attraction; asexual communities ask for recognition.","puzzle",[
 P("ori","An orientation","Recognise asexuality as an orientation.",["Many asexual people are content","Not a disorder","Recognition reduces stigma"],NS,"Evidence of underlying treatable conditions.",K("bogaert2004","chen2020")),
 P("med","Check for health causes","Low desire may signal a treatable condition.",["Desire can change with health","Distress should be assessed","Avoid missing illness"],NS,"Evidence that most asexual people are not distressed.",KNONE),
 ],[R_LGB])
t("cat-struct","Adultery as a Crime","Should adultery be a crime?",
 "South Korea and Taiwan struck down adultery laws (2015, 2020); some countries still punish it.","scale",[
 P("dec","Decriminalise","A private matter, not a crime.",["Privacy","Laws fall harder on women","Civil remedies suffice"],NS,"Evidence that criminal laws protect marriages.",KNONE),
 P("crime","Keep it a crime","Law should protect marriage.",["Marriage is a public commitment","Deterrence","Moral order"],NS,"Evidence that such laws are enforced unequally.",KNONE),
 ],[R_REL],risk=True)
# ---------- Sexual Health as Practice ----------
t("cat-health","HPV Vaccination","Should HPV vaccination be routine for all young adolescents?",
 "WHO recommends vaccinating girls 9–14; the NHS offers it to all children aged 12 to 13.","shield",[
 P("all","Routine for all","Offer it to all children through school.",["It prevents cancers","Boys carry and suffer HPV too","School delivery reaches everyone"],NS,"Evidence of serious harm or no fall in cancer.",J(W["whohpv"],W["nhshpv"],K("lei2020"))),
 P("opt","Parents opt in","Parents choose; no school default.",["Parental authority","Some object on values grounds","Trust needs consent"],NS,"Evidence that opt-in leaves many unprotected.",KNONE),
 ],[R_SEX])
t("cat-health","Access to PrEP","Should HIV PrEP be free and easy to get for anyone at higher risk?",
 "WHO lists PrEP as a prevention option; the NHS provides it through sexual-health clinics.","shield",[
 P("free","Free and easy access","Publicly funded, low-barrier PrEP.",["Trials show large risk reductions","It saves treatment costs","Stigma blocks uptake"],NS,"Evidence of offsetting rises in other infections.",J(W["whoprep"],W["nhsprep"],K("mccormack2016"))),
 P("lim","Prioritise and limit","Target spending and pair with condoms.",["Budgets are finite","Other infections matter","Adherence is hard"],NS,"Evidence that limits raise HIV incidence.",KNONE),
 ],[R_HIV])
t("cat-health","HIV and the Criminal Law","Should non-disclosure of HIV be a crime?",
 "Many countries still criminalise non-disclosure or exposure; UN agencies urge reform.","scale",[
 P("rep","Repeal HIV-specific crimes","Use ordinary law only for intentional harm.",["Effective treatment prevents transmission","Laws deter testing","They stigmatise"],NS,"Evidence that laws protect partners.",K("rodger2019")),
 P("keep","Keep disclosure duties","Partners have a right to know.",["Consent must be informed","Some still transmit knowingly","Law expresses respect"],NS,"Evidence that laws deter testing.",KNONE),
 ],[R_HIV],risk=True)
t("cat-health","Doxycycline After Sex","Should doxycycline after sex be offered to prevent bacterial STIs?",
 "A trial found large reductions; experts worry about antibiotic resistance.","drop",[
 P("offer","Offer it to those at higher risk","Add it to prevention for groups at high risk.",["Trials show large reductions","Rising STI rates","Clinicians can monitor"],NS,"Evidence of resistance spreading.",K("luetkemeyer2023")),
 P("caut","Hold back for resistance","Limit use until resistance data are in.",["Antibiotic stewardship","Effects on gut and other bacteria","Condoms and testing first"],NS,"Evidence of no resistance after wide use.",KNONE),
 ],[R_SEX])
t("cat-health","STI Status Talk Before Sex","Should sharing recent STI test status before sex with a new partner be the norm?",
 "Sexual-health services promote testing and talking; others see test status as private.","speaker",[
 P("norm","Make it the norm","Talk about testing before sex.",["Informed choice","Normalises testing","Reduces stigma"],NS,"Evidence that it deters testing.",KNONE),
 P("priv","A private matter","Leave it to individuals.",["Medical privacy","Stigma","Protection works without talk"],NS,"Evidence that talk reduces infection.",KNONE),
 ],[R_SEX])
# ---------- Sex in Culture ----------
t("cat-culture","Comprehensive Sex Education","Should schools teach comprehensive sexuality education or abstinence until marriage?",
 SENS+" UNESCO backs comprehensive programmes; some US programmes teach abstinence.","school",[
 P("cse","Comprehensive","Teach consent, contraception, relationships and diversity.",["It delays first sex and raises protection","Young people need accurate facts","It prevents abuse"],NS,"Evidence that it hastens sexual activity.",K("santelli2017")),
 P("abst","Abstinence-focused","Teach abstinence as the expected standard.",["Values belong with families","Delaying sex is safest","Some content is age-inappropriate"],NS,"Evidence that abstinence programmes fail.",KNONE),
 ],[R_SEX],risk=True)
t("cat-culture","Sex Work Law","Should selling and buying sex be decriminalised, should buying be criminalised (Nordic model), or both banned?",
 SENS+" New Zealand decriminalised; Sweden, France and others criminalise buying; many countries ban both.","scale",[
 P("dec","Decriminalise","Treat sex work as work under labour and health law.",["Criminal laws make workers less safe","Workers can report violence","Rights for workers"],NS,"Evidence that decriminalisation grows exploitation.",J(W["amnsw"],K("platt2018","smith2018"))),
 P("nord","Criminalise buying only","Treat sellers as victims; penalise buyers.",["Prostitution is exploitation","Cut demand","Support exit"],NS,"Evidence that it pushes the trade underground and harms sellers.",K("bindel2017")),
 P("ban","Ban both","Criminalise selling and buying.",["Moral order","Public nuisance","Deterrence"],NS,"Evidence that bans harm health without reducing the trade.",KNONE),
 ],[R_SW],risk=True)
t("cat-culture","Dating Apps","Have dating apps made dating better or worse?",
 "Apps are now the most common way couples meet in some countries; users report burnout.","loop",[
 P("good","Better","More choice and access.",["Widen the pool","Help minorities find partners","Efficient"],NS,"Evidence of worse wellbeing among users.",KNONE),
 P("worse","Worse","Gamified, superficial, unsafe.",["Burnout","Safety risks","Commodification"],NS,"Evidence of better matches.",KNONE),
 ],[R_REL])
t("cat-culture","The Sex Recession","Are young adults having less sex, and does it matter?",
 "US surveys show declines in sexual frequency and partnering.","warning",[
 P("real","Real and worrying","Fewer relationships and more loneliness.",["Survey declines","Loneliness","Birth rates"],NS,"Evidence of no decline or no harm.",K("twenge2017","ueda2020")),
 P("fine","Not a problem","Less sex reflects choice and safety.",["Fewer teen pregnancies","More choice","Quality over quantity"],NS,"Evidence of rising loneliness from less partnering.",KNONE),
 ],[R_REL])
t("cat-culture","Is Anyone Owed Sex?","How should society answer sexual loneliness and grievance?",
 "Online 'incel' communities express grievance; philosophers and feminists answer.","puzzle",[
 P("none","No one is owed sex","Address loneliness without entitlement.",["Consent is absolute","Grievance fuels misogyny","Desire is political but not owed"],NS,"Evidence that loneliness policies fail.",K("srinivasan2021")),
 P("pol","Treat loneliness as public policy","Invest in social connection and mental health.",["Loneliness harms health","Young men are struggling","Ignoring it radicalises"],NS,"Evidence that policies cannot change it.",KNONE),
 ],[R_REL])
t("cat-culture","Sex-Positive or Sex-Critical?","Should feminism celebrate sexual freedom, or critique the sexual culture it grew up in?",
 "A long split in feminism, renewed in recent books and debate.","book",[
 P("pos","Sex-positive","Celebrate sexual freedom and choice.",["Women's agency","Shame has harmed women","Pleasure matters"],NS,"Evidence that 'liberation' served men.",KNONE),
 P("crit","Sex-critical","Critique pornography, hook-up culture and pressure.",["Power shapes sex","Young women report pressure","Choice can be constrained"],NS,"Evidence that sex-critical views harm women's agency.",KNONE),
 ],[R_SXL])

# ---------- Positions and Preferences (added 2026-12-02 as an owner-directed correction; not blind; see §1 and FIXES-2026-12-02.md) ----------
# Non-explicit: attitudes and preferences about positions, roles and repertoire; no pole describes how to do any act.
POS_DIR="Directed correction (2026-12-02): this category was added after a reviewer's note showed that production Sex has a positions category; it is not blind work."
FRED="Frederick et al. 2018 (US online sample, N = 52,588): 'Heterosexual men were most likely to say they usually-always orgasmed when sexually intimate (95%)' against 'heterosexual women (65%)'; women who orgasmed more often were more likely to 'try new sexual positions' (correlational, convenience sample)."
t("cat-pos","Variety in Positions","Does trying new positions matter for a satisfying long-term sex life, or is a settled repertoire just as good?",
 POS_DIR+" Advice culture prizes novelty; survey data link variety to satisfaction only by correlation.","layers",[
 P("var","Variety matters","Trying new positions keeps a long-term sex life satisfying.",["Survey data link variety with more frequent orgasm","Novelty counters routine","Bodies and tastes change over time"],FRED,"Evidence that variety adds nothing once closeness and communication are accounted for.",K("frederick2018")),
 P("settled","A settled repertoire is fine","Familiar favourites are not a problem to be fixed.",["The data are correlational","Pressure to perform novelty creates anxiety","Comfort and trust matter more than range"],NS,"Evidence that couples who never vary report lower satisfaction over time.",KNONE),
 ],[R_REL,R_SXL])
t("cat-pos","The Orgasm Gap: Technique or Priorities?","Is the gap between men's and women's orgasm rates in heterosexual sex mainly about technique and positions, about partners' priorities and communication, or about cultural scripts?",
 POS_DIR+" The gap is well documented; its cause is argued.","split",[
 P("tech","Technique and positions","The gap closes mainly through knowledge of anatomy, positions and technique.",["Women orgasm more when encounters include more than intercourse","Many people lack basic anatomical knowledge","Knowledge is teachable"],FRED,"Evidence that technique alone leaves the gap when priorities stay the same.",K("wade2005","frederick2018")),
 P("prio","Priorities and communication","The gap closes when partners treat both people's pleasure as equally important and say what they want.",["Women who ask for what they want report more orgasms","The gap is far smaller between women partners","Communication predicts satisfaction"],FRED,"Evidence that couples who communicate well still show the same gap.",K("frederick2018")),
 P("script","Cultural scripts","Gendered scripts about who leads and whose pleasure counts drive the gap.",["Traditional sexual-role attitudes are linked with women's passivity","Passivity predicts lower satisfaction","Scripts shape what partners think sex is"],NS,"Evidence that the gap persists among couples who reject traditional scripts.",K("kiefer2007")),
 ],[R_SXL])
t("cat-pos","Top, Bottom or Versatile","Among gay and bisexual men, is a top, bottom or versatile label a stable identity, a flexible preference, or a label that does more harm than good?",
 POS_DIR+" Self-labels by preferred role are common, and research asks how well they match behaviour.","people",[
 P("ident","A stable identity","The label names something lasting about a person's sexuality.",["Tops and bottoms report behaviour that matches the label","Labels help partners find each other","They give language for a real preference"],"Moskowitz & Hart 2011 (429 men): 'Tops and bottoms showed a high degree of concordance between identity and enacted behavior; however, only half of versatiles reported concordant identity and behavior'.","Evidence that labels change often across partners and years.",K("moskowitz2011")),
 P("flex","A flexible preference","Roles are preferences that can shift with partner, mood and time.",["Half of versatile-labelled men do not match their label","Preferences change across life","Fixed labels can narrow choices"],"Moskowitz & Hart 2011: 'only half of versatiles reported concordant identity and behavior'.","Evidence that roles are stable for most men across years.",K("hart2003","moskowitz2011")),
 P("harm","Labels do more harm","The labels carry stereotypes about masculinity and body type and are best set aside.",["Labels correlate with stereotyped traits such as masculinity","Stereotypes can stigmatise bottoms","Labels can pressure people into a role"],NS,"Evidence that labelling improves communication and sexual health.",K("moskowitz2011")),
 ],[R_LGB])
t("cat-pos","Who Is on Top: Does It Mean Anything?","Do position roles in heterosexual sex carry meaning about gender and power, or are they simply a matter of preference?",
 POS_DIR+" Feminist critics read meaning into sexual roles; others treat position choice as taste.","compass",[
 P("mean","They carry gender meaning","Who leads and who follows in sex reflects and reinforces gender roles.",["Traditional sexual-role attitudes predict women's passivity","Passivity predicts poorer sexual satisfaction","Private habits echo public norms"],NS,"Evidence that role choice is unrelated to gender attitudes.",K("kiefer2007")),
 P("pref","Simply preference","Position choice is taste and comfort, not politics.",["Couples choose for comfort and pleasure","Reading politics into taste can shame people","Preferences vary within every group"],NS,"Evidence that gender attitudes shape role choice and harm satisfaction.",KNONE),
 ],[R_SXL])
t("cat-pos","Talking About Preferences","Should partners say out loud which positions and pace they like, or is it better left to non-verbal cues in the moment?",
 POS_DIR+" Health advice and sex research favour saying what is comfortable; romance scripts favour spontaneity.","speech",[
 P("say","Say it out loud","Partners should name likes, limits and what is comfortable.",["Women who ask for what they want report more orgasms","Comfort changes with health, pregnancy and age","Talking prevents guesswork"],FRED,"Evidence that explicit talk lowers satisfaction or spontaneity for most couples.",K("frederick2018")+"; "+W["tommys"]),
 P("cue","Read the moment","Non-verbal cues and spontaneity serve intimacy better than discussion.",["Talk can feel clinical","Many couples communicate well without words","Spontaneity is valued"],NS,"Evidence that cue-reading partners misjudge each other's preferences.",KNONE),
 ],[R_REL])
t("cat-pos","Adapting for Pain, Pregnancy or Age","When pain, pregnancy, disability or age make sex harder, should clinicians raise changes such as different positions, or leave it for couples to work out privately?",
 POS_DIR+" Back-pain biomechanics and pregnancy guidance discuss positions; few patients talk to clinicians about sex. Mapped, not advised.","heart",[
 P("raise","Clinicians should raise it","Clinicians should ask about sex and mention adaptations such as different positions.",["Pain during sex is a common reason people stop","Few older adults have discussed sex with a doctor","Biomechanics research has produced specific guidance"],"Lindau et al. 2007 (US adults 57–85): 'A total of 38% of men and 22% of women reported having discussed sex with a physician since the age of 50'.","Evidence that clinician-raised sex talk causes distress or harm.",K("sidorkewicz2014","sidorkewicz2014f","lindau2007","jones2011")+"; "+W["tommys"]),
 P("private","Leave it to couples","Couples can work it out themselves; clinicians should answer only when asked.",["Sex is private","Unprompted questions can embarrass","Appointments are short"],NS,"Evidence that patients want clinicians to raise it.",KNONE),
 ],[R_SEX])
