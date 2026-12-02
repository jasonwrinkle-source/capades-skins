# Techcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Stance skin: each pole is a position people hold about technology and digital life; ratings say how strongly a holder is
# convinced of it (advocacy) and how open they are on the topic (openness, CSV).
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving items carry [Revision: ...].
# Key results: official texts in their own words (cites.W, fetched 2026-12-02; company and organisation claims labelled)
# plus registry works verified online (cites.py / cites_verified.json / manual.json); none from memory.
NS = "No reliable statistic found."
KNONE = "No published key text found that states this position in its own words; it is stated here from public argument."
CATS = [
 ("cat-ai","AI Rules and Risks"),
 ("cat-priv","Privacy and Data"),
 ("cat-plat","Platforms and Speech"),
 ("cat-kids","Children, Screens and Wellbeing"),
 ("cat-truth","Truth, Fakes and Elections"),
 ("cat-state","The Digital State and Security"),
 ("cat-life","Living with Machines"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_AI,R_ML,R_PRIV,R_SEC,R_TECH,R_PAR,R_TEA,R_FUT,R_R2R,R_BTC,R_SDC,R_LAW,R_EU=(R("artificial"),R("MachineLearning"),R("privacy"),R("netsec"),R("technology"),R("Parenting"),R("Teachers"),R("Futurology"),R("righttorepair"),R("Bitcoin"),R("SelfDrivingCars"),R("law"),R("europe"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."

# ---------- AI Rules and Risks ----------
t("cat-ai","How to Regulate AI","Should AI be governed by binding risk-based law, by voluntary standards, or as lightly as possible to win the race?",
 "The EU's AI Act, NIST's voluntary framework and the US policy of 'AI dominance' are three live models.","scale",[
 ("law","Binding risk-based law","Ban the worst uses and set duties by level of risk.",
  ["Some uses (social scoring, emotion recognition at work) are too dangerous to allow","Clear rules build public trust","A single market needs one rulebook"],
  NS,"Evidence that the law blocks useful AI without reducing harm, or that its timetable keeps slipping.",
  J(W["aiact"],W["aiomni"],K("bradford2020"))),
 ("std","Voluntary standards","Use management standards and risk frameworks that firms adopt.",
  ["Technology moves faster than legislation","Standards bodies hold the technical expertise","Firms can certify against ISO/IEC 42001"],
  NS,"Evidence that voluntary frameworks are ignored when they cost money.",
  J(W["nistrmf"],W["iso42001"])),
 ("light","Light touch to lead","Remove barriers so the country leads in AI.",
  ["Over-regulation hands the lead to rivals","Existing law already covers fraud and discrimination","Fifty different state regimes are unworkable"],
  NS,"Evidence of serious AI harms that existing law failed to prevent.",
  J(W["eo14179"],W["eo14365"],W["aiplan"])),
 ],[R_AI,R_EU])
t("cat-ai","Extinction Risk from AI","Is the risk that advanced AI could kill or disempower humanity a top priority, a distraction from present harms, or hype?",
 "AI lab leaders and scientists signed a one-line extinction-risk statement; critics say it shifts attention from bias, labour and power.","warning",[
 ("prio","A global priority","Treat extinction risk alongside pandemics and nuclear war.",
  ["Capabilities are rising quickly and unpredictably","We do not know how to control systems smarter than us","The cost of being wrong is total"],
  NS,"Evidence that capabilities have plateaued or that control problems are solved.",
  J(W["cais"],W["bletch"],K("bengio2024","bostrom2014","russell2019"))),
 ("now","Focus on present harms","Bias, surveillance, misinformation and labour harms are here now.",
  ["Speculative risk draws attention from documented harm","It suits firms to talk about distant risks","Present harms fall on the vulnerable"],
  NS,"Evidence that present-harm policies leave catastrophic risks unaddressed.",
  K("bender2021","narayanan2024")),
 ("hype","Mostly hype","Talk of AI doom overstates what the systems can do.",
  ["Many AI claims fail when tested","Doom talk inflates company valuations","Past technology panics proved wrong"],
  NS,"Evidence of AI systems acting dangerously beyond their designers' control.",
  K("narayanan2024")),
 ],[R_AI,R_FUT])
t("cat-ai","Pausing Frontier AI","Should labs pause training of the most powerful AI systems until safety is assured?",
 "The 2023 'pause letter' asked for six months; no lab paused.","clock",[
 ("pause","Pause the frontier","Stop training more powerful systems until safety is shown.",
  ["Developers cannot yet explain or control these systems","Such decisions should not rest with a few firms","A pause gives regulators time"],
  FLI,"Evidence that a pause would only hand the lead to less careful actors.",
  J(W["flipause"],K("bengio2024"))),
 ("build","Keep building","Progress with safety research alongside, not a stop.",
  ["A pause cannot be verified or enforced worldwide","Safety research needs frontier systems to study","The benefits are large and urgent"],
  NS,"Evidence of a near miss that a pause would have prevented.",
  J(W["aiplan"],K("amodei2016"))),
 ],[R_AI,R_FUT])
t("cat-ai","Open or Closed Model Weights","Should the most capable AI models be released openly, kept closed, or released in stages?",
 "Meta and others release model weights; other labs keep them closed; governments have so far declined to restrict open weights.","link",[
 ("open","Release them openly","Open weights let anyone study, adapt and check models.",
  ["Openness spreads power beyond a few firms","Researchers can audit open models","Open source made software safer before"],
  NS,"Evidence that open weights enabled serious misuse that closed models prevent.",
  J(W["metaopen"],W["ntiaopen"],W["aiplan"])),
 ("closed","Keep frontier models closed","The most capable models are too risky to release.",
  ["Released weights cannot be recalled","Safeguards can be stripped from open models","Misuse for weapons or cyberattacks is a real risk"],
  NS,"Evidence that open release added little marginal risk.",
  K("solaiman2023","bengio2024")),
 ("staged","Release in stages","Move from closed to open as risks are understood.",
  ["Release methods sit on a gradient","Staged access allows monitoring","Different models need different treatment"],
  NS,"Evidence that staged release only delays the same outcome.",
  K("solaiman2023")),
 ],[R_ML,R_AI])
t("cat-ai","Frontier AI Safety Laws","Should governments require developers of the largest models to publish safety plans and report incidents, or leave this to a single light federal standard?",
 "California's SB 53 created frontier AI transparency duties; a 2025 US executive order seeks to override 'onerous' state AI laws.","shield",[
 ("req","Require safety disclosure","Large developers must publish safety frameworks and report incidents.",
  ["The public deserves to know how risks are managed","Transparency is a low-cost first step","Voluntary commitments can be dropped"],
  NS,"Evidence that disclosure rules are box-ticking that changes nothing.",
  J(W["sb53"],W["bletch"])),
 ("pre","One light national standard","Avoid a patchwork; preempt conflicting state rules.",
  ["Fifty state regimes burden start-ups","AI is interstate commerce","State laws can force ideological outputs"],
  NS,"Evidence that state rules have not hampered development.",
  W["eo14365"]),
 ],[R_AI,R_LAW])
t("cat-ai","Who Pays When AI Causes Harm","When an AI system causes harm, should its developer be strictly liable, should ordinary product and negligence law apply, or should new liability be avoided?",
 "The EU's new Product Liability Directive covers software and AI; the EU withdrew its separate AI liability proposal.","scale",[
 ("strict","Developers strictly liable","Those who build and profit should pay for harm.",
  ["Victims cannot prove fault in opaque systems","Liability drives safety investment","Profit and responsibility should go together"],
  NS,"Evidence that strict liability drives developers out of the market.",
  K("bender2021")),
 ("prod","Product law covers it","Treat AI like any other product: defects make makers liable.",
  ["Existing doctrine is tested and flexible","Software is now in product law","Deployers who misuse a tool should share blame"],
  NS,"Evidence that courts cannot apply defect tests to AI.",
  W["pld"]),
 ("none","No new liability","New liability would chill innovation.",
  ["Uncertain liability deters start-ups","Users choose how to use tools","Insurance markets can price risk"],
  NS,"Evidence of uncompensated victims of AI harm.",
  J(W["eo14179"])),
 ],[R_LAW,R_AI])
t("cat-ai","Autonomous Weapons","Should weapons that select and attack targets without human intervention be banned by treaty, regulated with human control, or allowed?",
 "The ICRC and the Holy See call for binding limits; UN talks in November 2026 again stopped short of negotiating a treaty.","target",[
 ("ban","Ban by treaty","Prohibit unpredictable systems and those that target people.",
  ["Machines cannot bear moral responsibility","Delegating killing to algorithms erodes humanity in war","Arms races are easier to prevent than reverse"],
  NS,"Evidence that autonomous weapons reduce civilian harm.",
  J(W["icrc"],W["antiqua"],K("scharre2018"))),
 ("reg","Regulate with human control","Allow them with meaningful human control and testing.",
  ["Some defensive systems already need machine speed","Rules can require human judgement","A ban would not bind major powers"],
  NS,"Evidence that 'meaningful human control' is unworkable in practice.",
  J(W["armsctl"],K("scharre2018"))),
 ("allow","Allow under existing law","International humanitarian law already applies.",
  ["Precision may reduce civilian casualties","Adversaries will build them anyway","New rules would favour those who ignore them"],
  NS,"Evidence of unlawful attacks by autonomous weapons.",
  K("scharre2018")),
 ],[R_FUT],risk=True)

# ---------- Privacy and Data ----------
t("cat-priv","Comprehensive Privacy Law","Should every country have a single comprehensive privacy law like the GDPR, or rely on sector rules and notice-and-choice?",
 "The GDPR became a model worldwide; its costs and effects on competition are debated.","lock",[
 ("gdpr","A comprehensive law","One law covering all personal data, with strong principles.",
  ["Principles like data minimisation apply everywhere","People cannot read every privacy notice","Strong rules travel abroad"],
  NS,"Evidence that comprehensive laws mostly add cost and entrench big firms.",
  J(W["gdpr5"],K("acquisti2015","bradford2020"))),
 ("sector","Sector rules and choice","Regulate health, finance and children's data; let people choose elsewhere.",
  ["Compliance costs fall hardest on small firms","Different data carry different risks","Users can decide what to share"],
  GOLDB,"Evidence that people make informed privacy choices online.",
  K("goldberg2024","johnson2020")),
 ],[R_PRIV,R_EU])
t("cat-priv","Data Brokers","Should the trade in personal data by brokers be banned, controlled through registries and opt-outs, or left to the market?",
 "California's DROP lets residents tell every registered broker to delete their data at once.","folder",[
 ("ban","Ban selling personal data","Personal data should not be a commodity.",
  ["People never agreed to be profiled","Brokers sell location and health data","Opt-outs put the burden on victims"],
  NS,"Evidence that broker data serve important public uses.",
  K("zuboff2019","schneier2015")),
 ("reg","Register and allow opt-out","Brokers must register and honour deletion requests.",
  ["One request can reach every broker","Transparency shows who holds data","It keeps legitimate uses such as fraud checks"],
  NS,"Evidence that few people use opt-out tools.",
  W["drop"]),
 ("mkt","Leave it to the market","Data sharing funds free services and fraud prevention.",
  ["Data help lenders and employers verify identity","Rules already cover misuse","Bans would push the trade offshore"],
  NS,"Evidence of widespread harm from broker sales.",
  K("johnson2020")),
 ],[R_PRIV])
t("cat-priv","Encryption and Lawful Access","Should end-to-end encryption stay unbreakable, should police get lawful access by design, or should services scan for child-abuse material before encryption?",
 "The UK's demand led Apple to withdraw Advanced Data Protection for new UK users; the EU plans a 2026 encryption roadmap.","lock",[
 ("strong","No backdoors","Encryption must stay strong for everyone.",
  ["A door for police is a door for criminals and hostile states","Weakening encryption harms dissidents and journalists","Police have other ways to get data"],
  NS,"Evidence that a lawful-access mechanism has been run securely at scale.",
  J(W["appleadp"],K("abelson2015"))),
 ("lawful","Lawful access by design","Police with a warrant must be able to read communications.",
  ["Criminals 'go dark' behind encryption","Warrants already reach homes and phones","Technical solutions can be found"],
  NS,"Evidence that experts can build lawful access without weakening security.",
  W["lawacc"]),
 ("scan","Scan for abuse only","Detect known child-abuse images on devices, nothing more.",
  ["Protecting children justifies narrow scanning","Hash-matching targets known material","Platforms already scan unencrypted content"],
  NS,"Evidence that client-side scanning can be limited to its stated purpose.",
  KNONE),
 ],[R_PRIV,R_SEC],risk=True)
t("cat-priv","Police Facial Recognition","Should police use live facial recognition in public, use it under strict rules, or be banned from it?",
 "The EU largely bans real-time remote biometric identification by police; England plans a statutory framework.","eye",[
 ("ban","Ban it","Mass face scanning is incompatible with a free society.",
  ["It turns public space into a checkpoint","Errors and bias fall on minorities","Once built it will be misused"],
  NS,"Evidence that error rates are low and equal across groups.",
  J(W["aiact"],K("grother2019"))),
 ("rules","Use under strict rules","Allow targeted, intelligence-led use with oversight.",
  ["It finds wanted and missing people","Independent oversight can catch abuse","Testing for bias can be required"],
  NS,"Evidence that safeguards fail in practice.",
  W["frtresp"]),
 ("free","Use it freely","Faces in public are not private.",
  ["CCTV is already everywhere","It speeds up investigations","Only the guilty need fear it"],
  NS,"Evidence of wrongful arrests from face matching.",
  KNONE),
 ],[R_PRIV,R_LAW])
t("cat-priv","Behavioural Advertising","Should targeted ads based on tracking be banned, allowed only with real consent, or left as the price of free services?",
 "European regulators reject 'consent or pay' for large platforms; the ad industry says tracking funds the open web.","coin",[
 ("ban","Ban surveillance ads","Stop profiling people for ads.",
  ["Profiling exploits vulnerabilities","Contextual ads work without tracking","Consent banners are a fiction"],
  NS,"Evidence that contextual ads cannot fund publishers.",
  K("zuboff2019","acquisti2015")),
 ("consent","Real consent","Allow tracking only with free, informed consent.",
  ["People should choose","A paid alternative must not be the only option","Consent can be withdrawn"],
  NS,"Evidence that consent prompts give meaningful choice.",
  W["edpbpay"]),
 ("keep","Keep targeted ads","Targeting makes ads relevant and services free.",
  ["Small businesses reach customers cheaply","Free services depend on ad revenue","Most users accept it"],
  NS,"Evidence that targeting adds little value over contextual ads.",
  K("johnson2020","goldberg2024")),
 ],[R_PRIV,R_TECH])
t("cat-priv","Nothing to Hide","Is privacy only a concern for people with something to hide?",
 "A common reply to surveillance; privacy scholars argue it misunderstands what privacy protects.","question",[
 ("matter","Privacy matters for everyone","Privacy protects freedom, dignity and dissent.",
  ["Data can be misused later by others","Everyone has things they keep private","Surveillance chills lawful behaviour"],
  NS,"Evidence that people under surveillance behave no differently.",
  K("schneier2015","acquisti2015")),
 ("hide","Nothing to hide, nothing to fear","Law-abiding people lose little to monitoring.",
  ["Security needs information","Most people share freely online","Abuses are rare and punishable"],
  NS,"Evidence of innocent people harmed by data misuse.",
  KNONE),
 ],[R_PRIV])
t("cat-priv","Online Anonymity","Should people be able to stay anonymous online, or should platforms verify who users are?",
 "Anonymity protects whistleblowers and abuse victims; critics link it to trolling and scams. The EU fined X over a paid 'verified' badge.","mask",[
 ("anon","Protect anonymity","People must be able to speak without giving their name.",
  ["Dissidents and victims need cover","Real-name rules do not stop abuse","ID databases get breached"],
  NS,"Evidence that anonymity drives most abuse.",
  J(W["ukdid"],K("schneier2015"))),
 ("verify","Verify users","Platforms should know who is behind accounts.",
  ["Scams and bots hide behind fake accounts","Accountability improves behaviour","Verification can be private to the platform"],
  NS,"Evidence that verification reduces abuse without silencing the vulnerable.",
  W["xfine"]),
 ],[R_PRIV,R_TECH])

# ---------- Platforms and Speech ----------
t("cat-plat","Content Moderation Duties","Should law require platforms to manage harmful content, should platforms decide for themselves, or should they moderate as little as possible?",
 "The EU's Digital Services Act sets duties; US courts treat moderation as protected editorial choice; some platforms cut back.","speech",[
 ("duty","Legal duties","Platforms must assess risks, act on reports and allow appeals.",
  ["Platforms shape public life at scale","Users need due process","Self-regulation failed"],
  NS,"Evidence that duties lead to over-removal of lawful speech.",
  J(W["dsa"],K("helberger2018"))),
 ("edit","Platforms decide","Moderation is the platform's own editorial choice.",
  ["Governments should not dictate speech rules","Different platforms can compete on rules","Courts protect editorial discretion"],
  NS,"Evidence that platform choices harm users who cannot leave.",
  W["moody"]),
 ("min","Moderate as little as possible","Remove only illegal content and let people speak.",
  ["Moderation errors silence legitimate views","Users can block and filter","More speech answers bad speech"],
  METAMIS,"Evidence that less moderation increases harm to users.",
  W["metams"]),
 ],[R_TECH,R_LAW])
t("cat-plat","Section 230","Should US law keep shielding platforms from liability for users' posts, reform the shield, or repeal it?",
 "Section 230 is often called the law that created the internet; bills to sunset it remain in committee.","seal",[
 ("keep","Keep it","Without it, platforms would either censor heavily or stop moderating.",
  ["It lets small sites host users","It protects good-faith moderation","Liability belongs with the speaker"],
  NS,"Evidence that platforms would host speech responsibly without the shield.",
  J(W["s230"],K("kosseff2019"))),
 ("reform","Reform it","Narrow the shield for platform design and paid content.",
  ["The shield was written before algorithmic feeds","Design choices are the platform's own conduct","Victims need a remedy"],
  NS,"Evidence that reform would mainly burden small platforms.",
  J(K("kosseff2019"),W["laverdict"])),
 ("repeal","Repeal it","Platforms should face the same liability as publishers.",
  ["Platforms profit from harmful content","Immunity removes the incentive to care","Other industries bear liability"],
  NS,"Evidence that repeal would not lead to mass removal of speech.",
  KNONE),
 ],[R_LAW,R_TECH])
t("cat-plat","Fact-Checks or Community Notes","Should platforms label false claims with professional fact-checkers, crowd-sourced notes, or neither?",
 "Meta ended US third-party fact-checking in 2025 and moved to community notes.","check",[
 ("pro","Professional fact-checkers","Trained checkers should label false claims.",
  ["Professionals follow standards and cite sources","False news spreads faster than corrections","Crowds can be captured"],
  VOSO,"Evidence that fact-check labels backfire or are seen as biased.",
  K("vosoughi2018","lazer2018")),
 ("notes","Community notes","Let users from different viewpoints add context.",
  ["Crowd notes are seen as less partisan","They scale to more posts","Users trust peers more than labels"],
  NS,"Evidence that notes arrive too late to matter.",
  J(W["metams"],K("pennycook2019"))),
 ("neither","Neither","Platforms should not judge truth.",
  ["Yesterday's misinformation can be today's fact","Labels shade into censorship","Adults can judge for themselves"],
  NS,"Evidence that unlabelled falsehoods cause measurable harm.",
  KNONE),
 ],[R_TECH])
t("cat-plat","Deplatforming Leaders","Should platforms ever ban elected leaders and candidates?",
 "Platforms suspended Donald Trump in 2021; the Oversight Board upheld the suspension but rejected its open-ended form.","flag",[
 ("yes","Yes, when they incite harm","Leaders get no exemption from rules on violence.",
  ["Powerful voices do more harm","Rules must apply to all","Platforms are private spaces"],
  NS,"Evidence that bans radicalise followers or backfire.",
  W["obtrump"]),
 ("never","Never","Voters, not companies, should judge leaders.",
  ["Citizens have a right to hear candidates","Bans look partisan","Leaders' words are newsworthy"],
  NS,"Evidence that leaders' posts led to violence that a ban would have prevented.",
  KNONE),
 ],[R_TECH],risk=True)
t("cat-plat","Algorithmic Feeds","Should users get chronological feeds by default, or are ranking algorithms fine?",
 "Feed algorithms are blamed for outrage and addiction; a large 2020 election experiment tested a switch to chronological feeds.","layers",[
 ("chrono","Chronological by default","Show what you follow, in order.",
  ["Engagement ranking rewards outrage","Users should control what they see","It reduces time spent"],
  GUESS,"Evidence that chronological feeds raise exposure to low-quality content.",
  J(W["dsa"],K("guess2023"))),
 ("algo","Ranking is fine","Ranking helps people find what they value.",
  ["Chronological feeds are flooded with spam","Tests found little effect on polarisation","Users prefer ranked feeds"],
  GUESS,"Evidence that ranking itself causes polarisation or harm.",
  K("guess2023")),
 ],[R_TECH])
t("cat-plat","Breaking Up Big Tech","Should the largest tech firms be broken up, regulated as gatekeepers, or left to market competition?",
 "A US court barred Google's exclusive search deals in 2025; the EU's Digital Markets Act regulates 'gatekeepers'.","grid",[
 ("break","Break them up","Separate platforms from the businesses that depend on them.",
  ["Concentrated power harms democracy","Conduct remedies are slow to enforce","Past breakups unleashed innovation"],
  NS,"Evidence that breakups reduce quality or raise prices.",
  K("wu2018")),
 ("gate","Regulate as gatekeepers","Set rules of conduct for the largest platforms.",
  ["Clear do's and don'ts are faster than lawsuits","Users keep integrated services","Rules can open app stores and data"],
  NS,"Evidence that conduct rules have not changed market shares.",
  J(W["dma"],W["googrem"])),
 ("mkt","Leave it to competition","Today's giants face new challengers.",
  ["Tech leaders change every decade","Scale brings free and better services","Regulators misjudge fast markets"],
  NS,"Evidence of entrenched dominance and higher prices.",
  KNONE),
 ],[R_TECH,R_LAW])
t("cat-plat","Foreign-Owned Apps","Should governments force the sale or ban of popular apps owned by companies in rival states?",
 "The US Supreme Court upheld the TikTok divest-or-ban law in January 2025; a US joint venture took over in January 2026.","globe",[
 ("force","Force sale or ban","Rival states must not control data or feeds of millions.",
  ["A foreign government could compel data access","It could shape what citizens see","Reciprocity: rivals ban our apps"],
  NS,"Evidence that the app was not a channel for foreign influence.",
  J(W["tiktok"],W["tiktokjv"])),
 ("free","Leave users free","Banning an app restricts speech and choice.",
  ["Users chose the app","Data risks apply to all apps","A ban sets a precedent for censorship"],
  NS,"Evidence of foreign misuse of the app's data or feed.",
  KNONE),
 ],[R_TECH,R_LAW],risk=True)

# ---------- Children, Screens and Wellbeing ----------
t("cat-kids","Social Media and Teen Mental Health","Is social media a major cause of the rise in teenage anxiety and depression, a small factor inflated by a moral panic, or unproven but worth precaution?",
 "Haidt's *The Anxious Generation* argues for a 'great rewiring'; many researchers say the evidence shows small, mixed effects.","heart",[
 ("cause","A major cause","Smartphones and social media rewired adolescence after 2010.",
  ["Mental-health declines began as smartphones spread","Experiments show gains from cutting use","Girls are hit hardest through comparison"],
  J(TWENGE,BRAG),"Evidence that trends began before smartphones or differ across countries.",
  K("haidt2024","twenge2018","braghieri2022")),
 ("small","A small effect, a moral panic","Associations are tiny and causation is unclear.",
  ["Technology explains a tiny share of well-being","Every generation panics about new media","Other causes are neglected"],
  ORBEN,"Evidence of large causal effects from well-designed studies.",
  K("orben2019","odgers2024","przybylski2017")),
 ("prec","Unproven, act anyway","The evidence is incomplete, but the risk justifies precaution.",
  ["Children cannot wait for perfect evidence","Platforms have not shown their products are safe","Precaution is cheap compared with harm"],
  SGADV,"Evidence that precautionary limits cause harm of their own.",
  W["sgadv"]),
 ],[R_PAR],risk=True)
t("cat-kids","A Minimum Age for Social Media","Should children under 16 be barred from social media accounts, protected by safer design and parental controls, or left to families?",
 "Australia's under-16 rule took effect on 10 December 2025; other countries are watching.","people",[
 ("u16","Bar under-16s","Platforms must keep under-16s off accounts.",
  ["Children need time to develop before facing feeds","Collective rules stop the 'everyone else has it' pressure","Platforms, not parents, should carry the duty"],
  ESAFE,"Evidence that the rule pushes children to less safe corners of the internet.",
  J(W["esafety"],W["sfc"])),
 ("design","Safer design, not bans","Require safe-by-design features for young users.",
  ["Bans are easy to evade","Teens use social media for support and identity","Design duties reach harms bans miss"],
  NS,"Evidence that design duties fail to reduce exposure to harm.",
  J(W["ofcomage"],K("odgers2024"))),
 ("family","Leave it to families","Parents, not the state, should decide.",
  ["Families differ in needs and values","Age checks threaten privacy for all","State limits erode parental authority"],
  NS,"Evidence that parental controls are rarely used or work poorly.",
  K("przybylski2017")),
 ],[R_PAR],risk=True)
t("cat-kids","Age Verification Online","Should sites with pornography or other adult content be required to verify users' ages?",
 "The UK's Online Safety Act required 'highly effective' age assurance by July 2025; the US Supreme Court upheld Texas's law in 2025.","lock",[
 ("req","Require age checks","Children should not be able to reach adult content.",
  ["Offline shops check age","Self-declaration does not work","Most adults support checks"],
  OFCOM80,"Evidence that checks are easily bypassed or drive users to riskier sites.",
  J(W["ofcomage"],W["fscpaxton"])),
 ("priv","A threat to privacy and speech","Age checks expose adults' identities and browsing.",
  ["ID databases get breached","VPNs defeat checks","Adults have a right to lawful content"],
  NS,"Evidence of privacy-preserving checks that work at scale.",
  J(W["ukdid"],K("schneier2015"))),
 ],[R_PRIV,R_PAR],risk=True)
t("cat-kids","Phones in Schools","Should phones be banned for the whole school day, left to schools and teachers, or allowed?",
 "England made phone-free school days statutory guidance from September 2026; UNESCO counts bans in 40% of education systems.","school",[
 ("ban","Ban for the whole day","No phones in lessons, breaks or lunch.",
  ["Phones distract and lower attainment","Breaks without phones mean more play","A clear rule is easier to enforce"],
  J(BELAND,UNESCO),"Evidence that bans do not improve learning or wellbeing.",
  J(W["dfephones"],K("beland2016","ward2017"))),
 ("school","Leave it to schools","Schools know their pupils and context best.",
  ["Restrictive and permissive schools show similar wellbeing","Some pupils need phones for health or care","Teaching digital habits beats prohibition"],
  GOODY,"Evidence that local discretion leads to inconsistent and weak rules.",
  J(W["unescophone"],K("goodyear2025"))),
 ("allow","Allow phones","Phones are learning tools and safety lines.",
  ["Parents want to reach children","Phones can support lessons","Bans push use out of sight"],
  NS,"Evidence of learning gains from phone use in class.",
  KNONE),
 ],[R_TEA,R_PAR])
t("cat-kids","Screen Time for Young Children","Should screen time for toddlers be kept to strict limits, or does what they watch and with whom matter more than minutes?",
 "WHO advises no more than an hour a day at age 2; some researchers say content and context matter more than time.","clock",[
 ("limit","Strict limits","Keep screens to a minimum in early years.",
  ["Screen time displaces play, talk and sleep","Higher screen time predicts poorer development","Simple limits help parents"],
  MADIGAN,"Evidence that moderate, co-viewed screen time does no harm.",
  J(W["whoscreen"],K("madigan2019"))),
 ("quality","Quality over minutes","What children watch, and with whom, matters most.",
  ["Effects of moderate use are small","Educational content can help","Time limits cause family conflict"],
  PRZY,"Evidence that even good content harms when time is high.",
  K("przybylski2017","orben2019")),
 ],[R_PAR])
t("cat-kids","Laptops and Tablets in Class","Should schools put more devices in classrooms, or return to paper and books?",
 "Some countries are cutting back on screens in class; UNESCO says technology should be used only when it helps learning.","book",[
 ("more","More ed-tech","Digital tools personalise and widen learning.",
  ["Software adapts to each pupil","Digital skills are essential","Access to resources is wider"],
  NS,"Evidence that devices lower test scores.",
  KNONE),
 ("paper","Back to paper","Books and handwriting serve learning better.",
  ["Laptops distract","Handwritten notes aid understanding","Exam scores were lower where computers were allowed"],
  J(CARTER,MUELLER),"Evidence of learning gains from well-designed ed-tech.",
  J(W["unescophone"],K("carter2017","mueller2014"))),
 ],[R_TEA])
t("cat-kids","Liability for Addictive Design","Should platforms be legally liable when design features such as infinite scroll and autoplay harm young users?",
 "A Los Angeles jury found Meta and YouTube liable in 2026; hundreds of similar cases are pending.","warning",[
 ("liable","Hold them liable","Addictive design is a product defect.",
  ["Firms designed for compulsive use","Cutting use improves wellbeing in experiments","Liability changes design"],
  J(VERDICT,HUNT,ALLC20),"Evidence that design features do not cause harm.",
  J(W["laverdict"],K("hunt2018","allcott2020"))),
 ("not","Not liable","Use is a choice; design is protected expression.",
  ["Causation for an individual is unproven","Parents control children's use","Liability would chill innovation"],
  NS,"Evidence that companies knowingly designed for addiction.",
  J(W["s230"],K("orben2019"))),
 ],[R_LAW,R_PAR],risk=True)

# ---------- Truth, Fakes and Elections ----------
t("cat-truth","Sexual Deepfakes","Should creating or sharing sexual deepfakes of real people be a crime, with fast takedown duties for platforms?",
 "The US TAKE IT DOWN Act requires removal within 48 hours; the EU AI Act bans nudification apps. Critics worry about false takedown claims.","shield",[
 ("crime","Criminalise and take down fast","Non-consensual sexual images are abuse, real or fake.",
  ["The harm to victims is the same","Speed matters before images spread","Platforms must share responsibility"],
  NS,"Evidence that takedown duties are widely abused to remove lawful content.",
  J(W["tida"],W["aiact"],K("chesney2019"))),
 ("narrow","Narrower rules","Use existing harassment law; avoid broad takedown duties.",
  ["48-hour duties invite false claims","Automated takedowns remove lawful speech","Existing law already covers harassment"],
  NS,"Evidence that existing law protected victims.",
  K("chesney2019")),
 ],[R_LAW,R_PRIV],risk=True)
t("cat-truth","Labelling AI-Made Content","Should AI-generated images, audio and text carry mandatory labels or watermarks, voluntary provenance credentials, or nothing?",
 "The EU AI Act's transparency duties apply from August 2026; industry promotes Content Credentials.","eye",[
 ("mand","Mandatory labels","People have a right to know when content is AI-made.",
  ["Deepfakes deceive voters and victims","Machine-readable marks allow detection","Labels build trust"],
  NS,"Evidence that labels are stripped easily or ignored.",
  J(W["aitime"],K("chesney2019"))),
 ("vol","Voluntary provenance","Let creators and platforms attach content credentials.",
  ["Provenance proves what is real","Open standards spread faster than law","Mandates are hard to enforce"],
  NS,"Evidence that voluntary credentials reach most content.",
  W["c2pa"]),
 ("none","No labelling duty","Judge content on its merits, not its tools.",
  ["Most AI content is harmless","Watermarks are easily removed","Labels stigmatise legitimate use"],
  NS,"Evidence of serious harm from unlabelled AI content.",
  KNONE),
 ],[R_AI])
t("cat-truth","Government Pressure on Platforms","Should governments be able to press platforms to remove misinformation, or is that censorship?",
 "US officials' contacts with platforms during COVID-19 reached the Supreme Court in *Murthy v. Missouri* (2024).","speaker",[
 ("legit","Legitimate in a crisis","Governments may flag dangerous falsehoods.",
  ["Health misinformation costs lives","Flagging is not coercion","Platforms still decide"],
  NS,"Evidence that government flags led to removal of true information.",
  J(W["murthy"],K("lazer2018"))),
 ("censor","Censorship by proxy","Officials must not lean on platforms to remove speech.",
  ["The state cannot do indirectly what it may not do directly","Officials get the facts wrong","Pressure chills debate"],
  NS,"Evidence that government contacts improved public health outcomes.",
  K("kosseff2019")),
 ],[R_LAW],risk=True)
t("cat-truth","Social Media and Polarisation","Is social media a main driver of political polarisation?",
 "Large experiments around the 2018 and 2020 US elections tested what happens when people leave or change their feeds.","split",[
 ("driver","A main driver","Feeds reward outrage and divide societies.",
  ["Falsehood and outrage spread fastest","Quitting Facebook reduced polarisation in one experiment","Echo chambers harden views"],
  J(ALLC20,VOSO),"Evidence from large experiments of near-zero effects.",
  K("allcott2020","vosoughi2018")),
 ("little","Little effect","Polarisation has deeper causes; social media effects are small.",
  ["Six-week deactivation had near-zero effects","Polarisation rose before social media","Television and parties matter more"],
  J(ALLC24,GUESS),"Evidence of large long-run effects that short experiments miss.",
  K("allcott2024","guess2023")),
 ],[R_TECH])
t("cat-truth","Fighting Misinformation","Is misinformation best fought by improving people's reasoning and media literacy, or by changing platform design?",
 "Some studies find falling for fake news reflects lack of reflection more than partisanship; others stress how design spreads falsehood.","target",[
 ("people","Build people's skills","Teach reasoning, prebunking and media literacy.",
  ["Reflective thinkers spot fake news better","Skills work across platforms","It avoids censorship"],
  PENNY,"Evidence that literacy training fades quickly.",
  K("pennycook2019","lazer2018")),
 ("design","Change the platforms","Fix the systems that spread falsehood.",
  ["False news outruns the truth","Design choices shape what spreads","Individual skills cannot match scale"],
  VOSO,"Evidence that design changes do not reduce false beliefs.",
  J(W["dsa"],K("vosoughi2018"))),
 ],[R_TECH])

# ---------- The Digital State and Security ----------
t("cat-state","National Digital ID","Should governments issue a national digital ID, rely on voluntary private digital identity services, or avoid digital ID?",
 "The EU is rolling out digital identity wallets; the UK cancelled its national digital ID in July 2026 after protests.","seal",[
 ("nat","A national digital ID","One secure state-backed ID for services.",
  ["It cuts fraud and paperwork","Credentials can prove age without revealing birth date","Biometric systems cut leakage in welfare"],
  MURAL,"Evidence of breaches or exclusion in national ID systems.",
  J(W["eudi"],K("muralidharan2016"))),
 ("priv","Voluntary private services","Certified private providers, chosen by users.",
  ["Competition protects privacy","No single database to hack","Already in use for right-to-work checks"],
  NS,"Evidence that private providers misuse data.",
  W["ukdid"]),
 ("none","No digital ID","Digital ID enables surveillance and exclusion.",
  ["Function creep is inevitable","Those without phones are shut out","A central record invites abuse"],
  UKDID,"Evidence of a digital ID that stayed limited to its purpose.",
  W["ukdid"]),
 ],[R_PRIV,R_EU],risk=True)
t("cat-state","Digital Euro and Cash","Should central banks issue digital currency, should cash be protected as the core of public money, or should private crypto take over?",
 "The ECB plans a possible first digital euro issue in 2029 if laws pass in 2026; crypto advocates want money outside banks.","coin",[
 ("cbdc","A central bank digital currency","Public digital money, like cash online.",
  ["Payments should not depend on foreign card firms","It works offline and is free for basic use","It keeps central bank money relevant"],
  NS,"Evidence of privacy loss or bank runs from a CBDC.",
  W["ecbde"]),
 ("cash","Protect cash","Keep notes and coins as the people's money.",
  ["Cash is private and works in outages","Older and poorer people rely on it","Digital money can be switched off"],
  NS,"Evidence that cash use is collapsing beyond rescue.",
  K("schneier2015")),
 ("crypto","Private crypto","Money should be free from central banks.",
  ["Bitcoin has a fixed supply","No government can freeze it","Open networks innovate faster"],
  NS,"Evidence of crypto's volatility and use in crime.",
  W["btcres"]),
 ],[R_BTC,R_EU])
t("cat-state","A Strategic Bitcoin Reserve","Should governments hold bitcoin as a strategic reserve asset?",
 "The US created a Strategic Bitcoin Reserve in March 2025 from forfeited coins.","coin",[
 ("yes","Hold bitcoin","Bitcoin is 'digital gold' for a nation's reserves.",
  ["Fixed supply protects value","Early movers gain advantage","It costs taxpayers nothing if forfeited coins are used"],
  NS,"Evidence of large losses from price swings.",
  W["btcres"]),
 ("no","Do not","Reserves should be stable assets.",
  ["Bitcoin's price is volatile","It legitimises speculation","Public money should not pick crypto winners"],
  NS,"Evidence that bitcoin holds value through crises.",
  W["ecbde"]),
 ],[R_BTC])
t("cat-state","Banning Ransom Payments","Should paying ransoms to cyber criminals be banned, at least for public bodies and critical infrastructure?",
 "The UK has proposed a targeted ban; insurers and victims warn it may push payments underground.","lock",[
 ("ban","Ban payments","Stop funding the ransomware business.",
  ["Payments fund more attacks","A ban removes the incentive to target","Public money should not reward crime"],
  NS,"Evidence that bans lead to concealed payments or lost services.",
  J(W["ransom"],K("anderson2006"))),
 ("allow","Allow as a last resort","Victims must be able to save data and lives.",
  ["Hospitals cannot wait","A ban punishes victims","Reporting rules work better"],
  NS,"Evidence that payments rarely restore systems.",
  KNONE),
 ],[R_SEC])
t("cat-state","Security Duties for Software","Should software and connected-device makers face legal security duties, or should the market decide?",
 "The EU's Cyber Resilience Act sets security requirements for products with digital elements.","chip",[
 ("duty","Legal security duties","Makers must ship secure products and patch them.",
  ["Buyers cannot judge security","Insecure products harm third parties","Incentives, not technology, cause insecurity"],
  NS,"Evidence that duties raise costs without improving security.",
  J(W["cra"],K("anderson2006"))),
 ("mkt","Let the market decide","Competition and insurance will reward security.",
  ["Rules lag fast-moving threats","Open-source developers could be burdened","Firms already invest in security"],
  NS,"Evidence of persistent market failure in security.",
  KNONE),
 ],[R_SEC])
t("cat-state","Algorithms in Public Services","Should governments use automated decision systems for welfare and public services, or keep decisions with humans?",
 "Australia's Robodebt scheme raised unlawful debts by automated income averaging; a Royal Commission called it 'crude and cruel'.","robot",[
 ("auto","Automate with safeguards","Automation can make services faster and fairer.",
  ["It cuts fraud and leakage","Consistent rules beat human bias","Savings fund services"],
  MURAL,"Evidence of systematic harm from automated decisions.",
  K("muralidharan2016")),
 ("human","Keep humans deciding","Decisions about people's lives need human judgement.",
  ["Algorithms can automate injustice at scale","The poorest are tested first","People need someone to appeal to"],
  NS,"Evidence that human decisions are less fair than automated ones.",
  J(W["robopm"],K("eubanks2018"))),
 ],[R_LAW],risk=True)

# ---------- Living with Machines ----------
t("cat-life","Right to Repair","Should makers be required to provide parts, tools and information so owners and independent shops can repair products?",
 "The EU repair directive applies from 31 July 2026; manufacturers cite safety, security and intellectual property.","gear",[
 ("law","Make it law","Owners should be able to fix what they buy.",
  ["Repair saves money and waste","Independent shops keep prices down","Ownership means control"],
  NS,"Evidence that independent repair causes safety or security failures.",
  J(W["r2r"],K("perzanowski2022"))),
 ("maker","Leave it to makers","Manufacturers should control repair of complex devices.",
  ["Poor repairs cause injuries and breaches","Software locks protect users","Makers already offer repair programmes"],
  NS,"Evidence that makers' programmes are cheap and widely available.",
  KNONE),
 ],[R_R2R])
t("cat-life","Data Centres and Energy","Should AI data centres be built as fast as possible, built only with clean power and local consent, or paused?",
 "The IEA expects data-centre electricity use to roughly double by 2030; communities fight over grids, water and bills.","plug",[
 ("build","Build fast","Compute is strategic infrastructure.",
  ["Falling behind in AI is costly","Data centres bring investment","Efficiency improves over time"],
  IEA,"Evidence that new data centres raise household bills or emissions.",
  J(W["aiplan"],K("masanet2020"))),
 ("cond","Build with conditions","Require clean power, water limits and local benefit.",
  ["Grids are under strain","Communities should share the gains","Clean power keeps climate goals"],
  IEA,"Evidence that conditions halt needed investment.",
  J(W["iea"],K("devries2023"))),
 ("pause","Pause new projects","Stop until the climate and grid impacts are clear.",
  ["AI's energy footprint is growing fast","Benefits are unproven","Local resources are finite"],
  NS,"Evidence that AI cuts emissions elsewhere by more than it adds.",
  K("devries2023","bender2021")),
 ],[R_FUT,R_TECH])
t("cat-life","The Digital Divide","Should internet access be treated as an essential service that governments guarantee, or left to markets and personal choice?",
 "ITU counts 2.2 billion people offline in 2025; skills and affordability matter as much as cables.","globe",[
 ("util","An essential service","Governments should guarantee access and skills.",
  ["Services, jobs and school are online","Markets skip poor and rural areas","Exclusion compounds inequality"],
  ITU,"Evidence that subsidies fail to raise use.",
  J(W["itu"],K("vandijk2020"))),
 ("mkt","Markets and choice","Competition and cheaper devices will close the gap.",
  ["Mobile access spread without subsidies","Some people choose to stay offline","Public schemes waste money"],
  NS,"Evidence that markets leave the poorest behind.",
  KNONE),
 ],[R_TECH])
t("cat-life","Self-Driving Cars","Should robotaxis expand now, or wait for much stronger proof of safety?",
 "Waymo reports hundreds of millions of driverless miles; statisticians note how many miles are needed to prove safety.","compass",[
 ("now","Expand now","They already crash less than human drivers.",
  ["Human drivers kill over a million people a year","Data show fewer injury crashes","Waiting costs lives"],
  WAYMO,"Evidence of serious crashes humans would have avoided.",
  W["waymo"]),
 ("wait","Wait for proof","Demand independent evidence before scaling.",
  ["Proving safety takes enormous mileage","Company data are not independent","Edge cases remain"],
  NS,"Independent data showing large safety gains.",
  K("kalra2016")),
 ],[R_SDC])
t("cat-life","Techno-Optimism","Should society embrace rapid technological growth, steer technology by human dignity and the common good, or slow down?",
 "Venture capitalists published a techno-optimist manifesto; the Vatican issued guidance on AI and human dignity.","sun",[
 ("accel","Embrace acceleration","Technology and growth solve problems.",
  ["Growth has lifted billions from poverty","Stagnation breeds conflict","Fear of technology has cost lives"],
  NS,"Evidence that growth now harms well-being or the planet.",
  J(W["a16z"],W["eo14179"])),
 ("human","Steer by human dignity","Judge technology by what it does to people.",
  ["Tools should serve persons, not replace them","Some uses degrade dignity","The common good needs deliberate choice"],
  NS,"Evidence that ethical steering blocks beneficial technology.",
  J(W["antiqua"],K("russell2019"))),
 ("slow","Slow down","Pace change to what societies can absorb.",
  ["Harms arrive faster than rules","Many technologies are irreversible","Benefits concentrate among few"],
  NS,"Evidence that slowing technology makes people worse off.",
  J(W["flipause"],K("bender2021"))),
 ],[R_FUT])
assert len(T)==44, len(T)
