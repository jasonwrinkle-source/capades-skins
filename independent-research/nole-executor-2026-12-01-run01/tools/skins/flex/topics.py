# Flexcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, NOT fully blind: built after reading
# the FlexCapades app docs (quick start, glossary, FAQ, guide) under the owner's 05:06 CST access order; no Flex skin file read.
# Stance skin about the Flexcapades app as a product: onboarding, rating design, comparison, AI writing, privacy, adult
# content and care, and how the app is built, funded and grown.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Key results: fetched texts (cites.W) and registry
# works verified online (cites_verified.json); none from memory.
NS = "No reliable statistic found."
KNONE = "No published key text found that states this position in its own words; it is stated here from public argument."
CATS = [
 ("cat-first","First Run and Onboarding"),
 ("cat-rate","Rating and Measurement"),
 ("cat-match","Comparison and Matching"),
 ("cat-ai","AI-Written Output"),
 ("cat-priv","Privacy and Data"),
 ("cat-adult","Adult Content, Safety and Care"),
 ("cat-grow","Building, Money and Growth"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_UX,R_PRIV,R_A11Y,R_BDSM,R_OSS,R_START,R_SELF=(R("UXDesign"),R("privacy"),R("accessibility"),R("BDSMcommunity"),R("opensource"),R("startups"),R("selfhosted"))
from stats import *
from cites import K, W
def J(*xs): return "; ".join(xs)

# ---------- First Run and Onboarding ----------
t("cat-first","List or Map First?","Should a new user start in a plain list of questions, or land straight on the visual map?",
 "The app's docs say a first-time user starts in List View and the map opens only after the first pass; others argue the map is the hook that makes people stay.","grid",[
 ("list","Start in the list","Questions first, map as the reward.",
  ["A list is easy to scan and finish","The map means little before any ratings"],
  NS,"Evidence that a list-first start loses users before the reveal.",
  J(W["d_earn"],W["nngpd"])),
 ("map","Start on the map","Show the whole picture at once.",
  ["The map is what makes the app distinctive","Seeing the shape invites exploration"],
  NS,"Evidence that an empty map confuses new users.",
  KNONE),
 ],[R_UX])
t("cat-first","How Long Is the First Pass?","How many questions should a new user answer before seeing a result?",
 "The docs set a 54-topic first pass of about 20 minutes. Survey research finds that a longer stated length lowers starts and completions.","loop",[
 ("short","A short first pass","A few minutes, then a result.",
  ["Fewer people quit a short survey","Later answers get careless"],
  GAL,"Evidence that a short pass gives a misleading first map.",
  J(K("galesic2009","krosnick1991"),W["d_pop"])),
 ("full","Ask everything up front","One sitting, the full picture.",
  ["A partial map can mislead","People who stay are committed"],
  NS,"Evidence that full-length first passes keep data quality high.",
  KNONE),
 ("pick","Let each user choose","Pick your own depth.",
  ["Users differ in patience","Choice respects the user"],
  NS,"Evidence that open-ended choice lowers completion.",
  K("schwartz2004")),
 ],[R_UX])
t("cat-first","Hide Power Tools Until Earned?","Should advanced features stay hidden until a user has enough ratings to use them?",
 "The docs say advanced controls 'appear only when there is enough rating data'. Progressive disclosure is a standard usability pattern; power users find hidden tools frustrating.","gear",[
 ("hide","Unlock as data grows","Show tools when they are useful.",
  ["Fewer controls means fewer early mistakes","Unlocking gives a sense of progress"],
  NS,"Evidence that hidden tools are never found.",
  J(W["nngpd"],W["d_hide"],K("nielsen1993"))),
 ("show","Show everything from the start","No hidden rooms.",
  ["Experienced users want speed","Hidden features hurt discoverability"],
  NS,"Evidence that full menus overwhelm first-time users.",
  W["nngheur"]),
 ],[R_UX])
t("cat-first","Which Topics Come First?","Should the first questions be the most popular ones, a spread across the whole map, or a random draw?",
 "The docs order categories and topics by 'synthesized popularity'. Survey methodologists worry about order effects; measurement people want early coverage of every dimension.","target",[
 ("pop","Most popular first","Start where most people are.",
  ["Familiar topics ease people in","Matches are likelier between partners"],
  NS,"Evidence that popularity order skews the map.",
  W["d_pop"]),
 ("spread","Spread across the map","Cover every dimension early.",
  ["Early answers should map the whole space","Avoids a lopsided first map"],
  NS,"Evidence that spread-out first questions confuse users.",
  K("krosnick1991")),
 ("rand","Random order","Shuffle to cancel order effects.",
  ["Fixed order biases later answers","Randomising is standard survey practice"],
  GAL,"Evidence that random order hurts completion.",
  K("galesic2009")),
 ])
t("cat-first","Celebrate Milestones?","Should the app mark progress with celebrations and rewards, such as a map reveal overlay?",
 "Gamification reviews find positive but context-dependent effects; critics see reward loops as a dark pattern.","star",[
 ("celeb","Reward moments","Mark the milestone.",
  ["Rewards keep people going","A reveal makes effort feel worth it"],
  HAMARI,"Evidence that rewards lower answer quality.",
  J(K("hamari2014"),W["d_earn"])),
 ("plain","Keep it plain","No confetti.",
  ["Rewards can push hurried answers","Reward loops can become manipulative"],
  MATHUR,"Evidence that plain progress loses users.",
  K("gray2018","mathur2019")),
 ])
t("cat-first","Accounts or No Accounts?","Should using the app need an account, offer one only for sync, or work with no account at all?",
 "The docs promise 'No account. No cloud.' App stores ask that apps without account features work without a login; growth teams value accounts for retention.","lock",[
 ("none","No account, device only","Nothing to sign up for.",
  ["Nothing to leak if nothing is stored","Lower barrier to starting"],
  NS,"Evidence that device-only users lose their data often.",
  J(W["d_local"],W["applelogin"])),
 ("opt","Optional account for sync","Sign in only if you want sync.",
  ["Lets people use several devices","Keeps the default private"],
  NS,"Evidence that optional accounts become de facto required.",
  W["localfirst"]),
 ("req","Account required","One identity, kept across devices.",
  ["Makes recovery and support possible","Lets the product learn what works"],
  NS,"Evidence that required sign-up loses most new users.",
  K("ries2011")),
 ],[R_PRIV])

# ---------- Rating and Measurement ----------
t("cat-rate","Fine Slider or Few Steps?","Should ratings use a fine-grained slider (such as -100 to 100) or a few labelled steps?",
 "Web-survey experiments find sliders raise break-offs and time without changing answers; fine scales can carry more nuance.","scale",[
 ("fine","Fine-grained slider","Every shade of feeling.",
  ["Captures small differences","Fits a map drawn from distances"],
  NS,"Evidence that fine scales add real information over a few steps.",
  K("preston2000")),
 ("few","A few labelled steps","Words people can agree on.",
  ["Sliders raise drop-out","Labelled steps are easier for everyone"],
  J(FUNKE,COUPER),"Evidence that steps lose information people care about.",
  K("funke2011","couper2006")),
 ],[R_UX])
t("cat-rate","One Score or Two?","Should a user give one score per topic, or separate scores for how strongly they hold a view and how open they are?",
 "The app separates conviction from openness; critics say two numbers per topic double the effort and confuse newcomers.","table",[
 ("two","Separate conviction and openness","How firm, and how open.",
  ["Strength and openness are different things","Shows where people can meet"],
  NS,"Evidence that users cannot tell the two apart.",
  KNONE),
 ("one","One score only","Keep it to one number.",
  ["Halves the work","Fewer chances for confusion"],
  GAL,"Evidence that one score hides what matters.",
  K("krosnick1991")),
 ])
t("cat-rate","More Than Two Sides?","Should some questions offer three or four positions (a triangle or a box) rather than a simple two-ended slider?",
 "The app uses sliders, triangles and switchboxes. Many questions have more than two sides; extra shapes add learning cost.","hexagon",[
 ("multi","Allow three or four poles","Some questions have more sides.",
  ["Forcing two sides distorts views","Richer shapes show richer maps"],
  NS,"Evidence that users misread triangle and box widgets.",
  KNONE),
 ("two","Keep every question two-sided","One shape everywhere.",
  ["One widget is easier to learn","Comparable across topics"],
  COUPER,"Evidence that two-sided questions lose real positions.",
  K("couper2006")),
 ])
t("cat-rate","Types or Dimensions?","Should the app sum people up as named archetypes, or show only their positions on each dimension?",
 "Named types are memorable and shareable; psychometricians criticise type indicators such as the MBTI for weak evidence.","puzzle",[
 ("types","Name archetypes","A name you can share.",
  ["Names are memorable","Types make comparison easy"],
  NS,"Evidence that type labels change how people rate.",
  K("eyal2014")),
 ("dims","Show only dimensions","Positions, not boxes.",
  ["Types throw away information","Type tests have weak validity"],
  NS,"Evidence that dimensions alone bore users.",
  K("pittenger1993")),
 ])
t("cat-rate","Should Results Flatter?","Should profile write-ups use warm, affirming wording, or plain neutral description?",
 "Shame-free wording matters for an intimacy map; psychologists warn that flattering, general descriptions feel accurate whatever they say (the Forer effect).","speaker",[
 ("warm","Warm, affirming wording","Say it kindly.",
  ["Shame keeps people from honest answers","Affirmation helps people talk"],
  NS,"Evidence that warm wording lowers accuracy.",
  KNONE),
 ("plain","Plain, neutral wording","Describe, don't praise.",
  ["Flattery feels true whatever it says","Neutral words travel between partners"],
  NS,"Evidence that neutral wording drives users away.",
  K("forer1949")),
 ])
t("cat-rate","Import From Other Tests?","Should the app accept results imported from other questionnaires and tests?",
 "The docs describe Scan or Import. Data-portability law favours moving one's data; methodologists warn that different instruments do not map cleanly.","folder",[
 ("accept","Accept imports","Bring your past answers.",
  ["People should not have to start over","Your data is yours to move"],
  NS,"Evidence that imported answers distort maps.",
  W["gdpr20"]),
 ("native","Native ratings only","Rate here, on these questions.",
  ["Other tests ask different questions","Mapping one scale onto another adds error"],
  NS,"Evidence that imports match native ratings.",
  K("krosnick1991")),
 ])
t("cat-rate","How Should a Hard Limit Work?","Should marking a hard limit act as an absolute block everywhere in the app, or as a very strong negative rating?",
 "The docs treat a Hard Limit as distinct from 'Not Interested', and say Scribe keeps hard limits out. Some players want limits that can be renegotiated.","shield",[
 ("abs","An absolute block","No means no, everywhere.",
  ["Limits must be honoured without exception","Clear rules build trust"],
  NS,"Evidence that absolute blocks stop people revisiting limits.",
  J(W["d_hard"],W["ynm"])),
 ("strong","A strong negative rating","Very unlikely, not walled off.",
  ["Limits change over time","A scale keeps nuance"],
  NS,"Evidence that soft limits are crossed.",
  KNONE),
 ],[R_BDSM],True)

# ---------- Comparison and Matching ----------
t("cat-match","Show Only Shared Yeses?","When two people compare, should they see only what they both want, or every difference side by side?",
 "The docs' Blind Comparison 'deletes non-matching data at import'. Cryptographers have private-matching methods; therapists say differences are what couples need to talk about.","eye",[
 ("blind","Only shared interests","See the overlap, nothing else.",
  ["No one learns what the other refused","Lowers the risk of pressure"],
  NS,"Evidence that blind matching hides important differences.",
  J(W["d_blind"],K("freedman2004"))),
 ("full","Full side-by-side","See all of it, together.",
  ["Differences need talking about","Hidden gaps surface later"],
  NS,"Evidence that full comparison causes pressure.",
  KNONE),
 ],[R_PRIV])
t("cat-match","Give a Compatibility Score?","Should the app give two people a single compatibility number?",
 "Dating apps sell scores; research finds self-reported traits cannot predict who will desire whom.","coin",[
 ("score","Give a match score","One number to start the talk.",
  ["People like a simple summary","Scores invite exploration"],
  NS,"Evidence that scores predict anything about a pair.",
  KNONE),
 ("noscore","No score, just the map","Let people read the map.",
  ["Pair desire is not predictable from traits","A number can end a conversation early"],
  JOEL,"Evidence that scores help couples.",
  K("joel2017","finkel2012")),
 ])
t("cat-match","Similar or Complementary?","Should comparisons favour people who rate alike, or people whose ratings fit together, such as one who likes to lead and one who likes to follow?",
 "Similarity predicts initial attraction in studies; in kink, complementary roles matter.","bond",[
 ("sim","Match similar people","Like with like.",
  ["Similarity predicts attraction","Shared ratings are easy to read"],
  MONT,"Evidence that similarity matters in existing relationships.",
  K("montoya2008")),
 ("comp","Match complements","Fit, not sameness.",
  ["Roles like giving and receiving fit together","Sameness can miss a good fit"],
  NS,"Evidence that complement matching works.",
  KNONE),
 ],[R_BDSM])
t("cat-match","One Group Profile or Many Voices?","Should a group's ratings be merged into one group profile, or should each person stay visible?",
 "The app supports group profiles. Merging is simple; averaging can hide one person's limit.","atom",[
 ("avg","Merge into one group profile","One map for the group.",
  ["Groups need one plan","Simpler to read"],
  NS,"Evidence that merged profiles hide limits.",
  KNONE),
 ("keep","Keep each person visible","Every voice on the map.",
  ["An average can hide one person's no","Individuals stay accountable"],
  NS,"Evidence that individual views overwhelm groups.",
  KNONE),
 ])
t("cat-match","Whose Limit Governs a Pair?","When two people's comfort levels differ, should the lower one govern, the average, or should the app ask each time?",
 "The docs say pair runs use the lower Heat value. Consent practice favours the lower bound; some couples want to meet in the middle.","drop",[
 ("low","The lower comfort level","The more cautious person sets the pace.",
  ["Consent needs both people","Lower bound avoids pressure"],
  NS,"Evidence that lower-bound rules frustrate couples.",
  W["sag"]),
 ("avg","The average","Meet in the middle.",
  ["Both people count equally","Avoids one person always deciding"],
  NS,"Evidence that averaging pushes people past comfort.",
  KNONE),
 ("ask","Ask each time","Check in, every time.",
  ["Comfort changes from day to day","Asking is itself consent"],
  NS,"Evidence that repeated asking wears people down.",
  W["sag"]),
 ],[R_BDSM],True)
t("cat-match","Point Users to Outside Communities?","Should the app link users to outside communities (forums, groups, events), or stay self-contained?",
 "The docs list hundreds of community links. Online meeting has displaced friends and family as matchmakers; outside links bring risks the app cannot control.","arrow",[
 ("link","Link out to communities","Help people find their people.",
  ["Isolation is a harm","Communities teach safety"],
  ROSEN,"Evidence that linked communities harm users.",
  K("rosenfeld2019")),
 ("self","Stay self-contained","The app is a mirror, not a door.",
  ["Outside spaces have their own risks","Links go stale"],
  NS,"Evidence that self-contained apps leave users isolated.",
  KNONE),
 ])

# ---------- AI-Written Output ----------
t("cat-ai","Should the App Write With AI?","Should AI-written stories and discussions be a core feature, an optional add-on, or left out?",
 "The app's Scribe writes stories and discussions from ratings. People trust AI-written self-presentation less when they suspect AI.","robot",[
 ("core","AI writing as a core feature","The map comes alive in words.",
  ["Turns ratings into something people can use","One profile is enough to get value"],
  NS,"Evidence that AI writing harms trust between partners.",
  K("hancock2020")),
 ("opt","An optional add-on","There if you want it.",
  ["Not everyone wants AI","Keeps the core simple"],
  NS,"Evidence that optional features go unused.",
  KNONE),
 ("none","No AI writing","Keep it human.",
  ["Suspected AI text loses trust","Intimate words should be one's own"],
  JAK,"Evidence that AI writing improves communication.",
  K("jakesch2019")),
 ])
t("cat-ai","Your Own Key or a Hosted Service?","Should AI features run on each user's own API key, or on a service the app provides?",
 "The docs say Scribe is 'powered by your own API keys'. Own keys keep costs and data off the maker's servers; most users do not have a key.","plug",[
 ("byok","Bring your own key","You hold the key and the bill.",
  ["No middleman sees the text","No running costs for a small project"],
  NS,"Evidence that few users ever set up a key.",
  W["d_keys"]),
 ("hosted","A hosted service","It just works.",
  ["Most people will not get an API key","Easier support and safety checks"],
  NS,"Evidence that hosted AI adds privacy risk.",
  KNONE),
 ])
t("cat-ai","How Explicit by Default?","For adult writing, should the default level of explicitness be high, or start low and let users raise it?",
 "The docs describe five explicitness levels. Defaults strongly shape choices; a high default suits adults who came for it, a low one protects the surprised.","sun",[
 ("high","A high default","Adults chose an adult app.",
  ["Users came for explicit writing","Low defaults feel patronising"],
  NS,"Evidence that high defaults upset users.",
  KNONE),
 ("low","Start low, let users raise it","Opt in to more.",
  ["Defaults stick","Raising is easy, unseeing is not"],
  JOHN,"Evidence that low defaults frustrate adults.",
  K("johnson2003","thaler2008")),
 ],[],True)
t("cat-ai","Label AI-Written Text?","Should every AI-written story or discussion carry a visible label?",
 "The EU AI Act requires machine-readable marking of AI-generated content from August 2026; for private use, some say labels are clutter.","seal",[
 ("label","Label every output","Always say AI wrote it.",
  ["People deserve to know","Labels travel when text is shared"],
  NS,"Evidence that labels change nothing.",
  W["aiact50"]),
 ("private","No label for private use","It's your own story.",
  ["Private text does not mislead anyone","Labels spoil immersion"],
  JAK,"Evidence that unlabelled text is shared and misleads.",
  K("jakesch2019")),
 ])
t("cat-ai","Should AI Draft Scene Negotiations?","Should the app's AI draft a negotiation for a scene, or only list where two people overlap and leave the talking to them?",
 "The docs say Scene Setter 'plans and negotiates play'. Consent educators say negotiation is a conversation between people, not a document.","hand",[
 ("draft","Let AI draft the negotiation","A starting script.",
  ["A draft breaks the ice","Covers points people forget"],
  NS,"Evidence that AI drafts replace real talk.",
  KNONE),
 ("list","People negotiate; AI only lists overlaps","The map informs; people decide.",
  ["Consent must be informed and continued","A script can pressure"],
  NS,"Evidence that lists alone leave gaps.",
  W["sag"]),
 ],[R_BDSM],True)
t("cat-ai","AI-Built App?","Is it fine for the app itself to be largely built with AI coding tools, or does it need a human-written core?",
 "The docs say the current version 'was vibe coded over 52 days'. Studies find AI-assisted code can be less secure and, for experienced developers, slower.","chip",[
 ("fine","AI-built is fine if tested","Results matter, not authorship.",
  ["Lets a solo maker ship","Testing catches errors"],
  NS,"Evidence that AI-built apps fail more.",
  W["d_vibe"]),
 ("core","Needs a human-written core","Someone must understand it.",
  ["AI-assisted code is less secure","Maintainers need to know the code"],
  J(PERRY,BECK),"Evidence that AI-built code is as safe.",
  K("perry2023","becker2025")),
 ])

# ---------- Privacy and Data ----------
t("cat-priv","Device Only or Cloud Sync?","Should all data stay on the user's device, or should the app offer cloud sync?",
 "The docs say 'Your data never leaves your device.' Local-first researchers argue for ownership without giving up sync.","lock",[
 ("dev","Keep everything on the device","Your map never leaves you.",
  ["No server to breach","No account to subpoena"],
  NS,"Evidence that local-only users lose data.",
  J(W["d_local"],K("kleppmann2019"))),
 ("sync","Offer cloud sync","Your map, on every device.",
  ["People use several devices","Backups prevent loss"],
  NS,"Evidence that encrypted sync leaks.",
  W["localfirst"]),
 ],[R_PRIV,R_SELF])
t("cat-priv","Count Visits Without an Opt-Out?","Should the app count anonymous visits with no opt-out, offer an opt-out, or count nothing?",
 "The docs say the anonymous count has 'no opt-out' because no identity is collected. EU device-storage rules allow storage without consent only where strictly necessary; re-identification research says anonymity is hard.","eye",[
 ("count","Count anonymously, no opt-out","A number, not a person.",
  ["Makers need to know anyone uses it","Nothing personal is kept"],
  NS,"Evidence that the count can identify someone.",
  W["d_optout"]),
 ("opt","Count, with an opt-out","Count, but let people say no.",
  ["Respect costs little","Anonymity claims are hard to prove"],
  ROCHER,"Evidence that opt-outs ruin the count.",
  J(W["eprivacy"],K("rocher2019"))),
 ("none","Count nothing","No telemetry at all.",
  ["Any count is a habit to grow","Intimate apps should collect nothing"],
  NS,"Evidence that makers without data build worse apps.",
  K("zuboff2019")),
 ],[R_PRIV])
t("cat-priv","Data Inside Shared Images?","Should shared images (such as a PNG of the map) carry the full profile data inside them?",
 "The docs describe PNG exports with an embedded profile. Convenient for import; risky if an image travels further than intended.","folder",[
 ("embed","Embed the profile in the image","One file, everything in it.",
  ["Easy to share and re-import","No server needed"],
  NS,"Evidence that embedded data leaks in practice.",
  KNONE),
 ("plain","Keep images data-free","A picture is only a picture.",
  ["Images get forwarded","Few rows identify a person"],
  J(ROCHER,KOS),"Evidence that users understand embedded data.",
  K("rocher2019","kosinski2013")),
 ],[R_PRIV])
t("cat-priv","Is Sexual Data Special?","Should ratings about sex and intimacy be treated as specially protected data, even inside a device-only app?",
 "GDPR Art. 9 treats data on sex life and sexual orientation as a special category. Behavioural traces can reveal orientation; local-only makers say the user holds the data.","shield",[
 ("special","Treat it as high-risk data","Extra care by design.",
  ["Exposure can cause lasting harm","The law singles it out"],
  KOS,"Evidence that extra safeguards change nothing.",
  J(W["gdpr9"],W["gdpr25"],K("kosinski2013"))),
 ("ordinary","Ordinary data, the user's call","It's theirs, on their device.",
  ["Nothing is collected centrally","Adults decide what to share"],
  NS,"Evidence that device-only data is exposed.",
  W["d_local"]),
 ],[R_PRIV],True)
t("cat-priv","Hide by Default When Sharing?","When a profile is shared, should sensitive parts be hidden until the user chooses to show them, or shown unless hidden?",
 "Privacy-by-default law says only necessary data should be processed by default; sharers may want the whole map seen.","eye",[
 ("hide","Hidden until chosen","Share less unless you say more.",
  ["Defaults stick","Protects people who share in a hurry"],
  JOHN,"Evidence that hidden defaults spoil sharing.",
  J(W["gdpr25"],K("johnson2003"))),
 ("show","Shown unless hidden","Share the whole map.",
  ["Partial maps mislead","Users can hide what they want"],
  NS,"Evidence that shown-by-default causes regret.",
  KNONE),
 ],[R_PRIV])
t("cat-priv","Ask Users for Research Data?","Should the app invite users to send anonymous ratings for research?",
 "The docs describe an optional anonymous survey that 'asks first'. Researchers want data on intimacy; privacy advocates say such data is never truly anonymous.","book",[
 ("ask","Ask for research data","Ask, and use it well.",
  ["Real data improves the map","Asking first respects consent"],
  NS,"Evidence that research data is re-identified.",
  W["d_optout"]),
 ("never","Never collect it","No survey at all.",
  ["Anonymity is hard","Intimate data should stay home"],
  ROCHER,"Evidence that research collection harms anyone.",
  K("acquisti2015","rocher2019")),
 ],[R_PRIV])
t("cat-priv","One-Tap Delete Everything?","Should a user be able to wipe all their data in one step, or should deletion have a recovery step?",
 "App-store rules require in-app account deletion; GDPR says consent must be as easy to withdraw as to give. Accidental wipes are a real risk.","warning",[
 ("delete","One tap deletes everything","Gone means gone.",
  ["Leaving must be as easy as joining","Someone may need to wipe fast"],
  NS,"Evidence that instant wipes lose data people wanted.",
  J(W["applelogin"],W["gdpr7"])),
 ("recover","Keep a recovery step","Undo for a while.",
  ["Accidents happen","Ratings take hours to rebuild"],
  NS,"Evidence that recovery steps keep data too long.",
  KNONE),
 ],[R_PRIV])

# ---------- Adult Content, Safety and Care ----------
t("cat-adult","How Strong Should the Age Check Be?","Should the adult map open behind a self-declared age gate, behind highly effective age checks, or with no gate at all?",
 "The docs gate only the adult map. UK law and Ofcom require 'highly effective' checks for pornography services and say self-declaration is not enough; the EFF says every age-verification system is a surveillance system. [Revision: Ofcom guidance January 2025; US law after Free Speech Coalition v. Paxton (2025)]","shield",[
 ("self","A self-declared gate","Ask, and trust adults.",
  ["No ID collected","Keeps the app private"],
  NS,"Evidence that self-declared gates keep children out.",
  J(W["d_gate"],W["eff"])),
 ("strong","Highly effective age checks","Check age properly.",
  ["Children must be kept out","Self-declaration does not work"],
  NS,"Evidence that strong checks push users to riskier sites.",
  J(W["osa81"],W["ofcom"])),
 ("none","No gate at all","Text about adults, for anyone who finds it.",
  ["Gates give false comfort","Words are not pornography"],
  NS,"Evidence that open access harms minors.",
  KNONE),
 ],[R_PRIV],True)
t("cat-adult","Adult Map in the Same App?","Should the adult map live in the same app as the general maps, or in a separate app or site?",
 "The docs keep one app with the adult map gated. Store rules bar overtly sexual material; separation protects general users and the adult map alike.","folder",[
 ("same","Same app, behind a gate","One app, many maps.",
  ["One codebase is easier to keep","Adults move between maps"],
  NS,"Evidence that a shared app exposes minors.",
  W["d_gate"]),
 ("sep","A separate app or site","Keep adult content apart.",
  ["Stores and schools can allow the general app","Less chance of stumbling in"],
  NS,"Evidence that separation adds no protection.",
  W["apple114"]),
 ],[],True)
t("cat-adult","App Stores or the Open Web?","Should the app ship through app stores, or stay on the open web?",
 "Store review bars overtly sexual material and adds rules for user content; the open web avoids gatekeepers but loses reach.","plug",[
 ("web","The open web only","No gatekeeper.",
  ["No store can remove the adult map","No store fees"],
  NS,"Evidence that web-only apps fail to reach users.",
  J(W["localfirst"],K("raymond1999"))),
 ("store","Ship through app stores","Go where users are.",
  ["Stores bring reach and trust","Store review adds a safety check"],
  NS,"Evidence that store review harms small apps.",
  J(W["apple114"],W["appleugc"])),
 ])
t("cat-adult","Flag Risky Practices?","Should high-risk activities on the adult map carry a visible risk flag?",
 "Sex educators favour flagged risk information; some practitioners say flags read as judgement.","warning",[
 ("flag","Flag high-risk practices","Mark the risks.",
  ["People need risk information","Flags prompt a safety talk"],
  NS,"Evidence that flags deter safe practice.",
  W["ynm"]),
 ("none","Leave flags out","No warning labels.",
  ["Flags read as judgement","Adults know their risks"],
  NS,"Evidence that unflagged maps lead to harm.",
  KNONE),
 ],[R_BDSM],True)
t("cat-adult","Built-In Safety Check or Leave It to the People Involved?","Should the app build in a structured safety check for a planned scene (in the spirit of an intimacy coordinator), or leave safety to the people involved?",
 "Carried from the Sex skin, whose *Leave it to the cast* pole on intimacy coordinators had no holder. Screen unions set coordinator standards; experienced players say they manage their own safety.","hand",[
 ("build","Build in a safety check","The app as a coordinator.",
  ["Consent should be informed and continued","Checklists catch what people forget"],
  NS,"Evidence that built-in checks add little.",
  W["sag"]),
 ("leave","Leave it to the people involved","Adults negotiate their own safety.",
  ["Experienced people manage their own scenes","Rigid checks get skipped or resented"],
  NS,"Evidence that optional checks leave people exposed.",
  W["bean"]),
 ],[R_BDSM],True)
t("cat-adult","May AI Cross a Hard Limit in Fiction?","Should AI writing ever include an activity a user marked as a hard limit, if the user asks for it in fiction?",
 "The docs say Scribe keeps hard limits out. Some users want to explore fantasy past their real-life limits.","seal",[
 ("never","Never, even in fiction","A limit is a limit.",
  ["Writing can still hurt","Consistency builds trust"],
  NS,"Evidence that fiction past limits causes harm.",
  W["d_hard"]),
 ("user","Only if the user lifts it","Fantasy is not action.",
  ["Fiction is a safe place to explore","Adults choose their reading"],
  NS,"Evidence that fiction past limits is harmless.",
  J(W["d_fantasy"],W["ynm"])),
 ],[R_BDSM],True)

# ---------- Building, Money and Growth ----------
t("cat-grow","How Should the App Be Funded?","Should the app be funded by donations and patrons, freemium upgrades, a one-off price, or advertising?",
 "The docs say 'the site stays up because of patrons'. Pay-what-you-want can earn well when tied to a cause; ads in an intimacy app raise privacy alarms.","coin",[
 ("don","Donations and patrons","Free for all, kept up by fans.",
  ["No paywall on intimacy","Patrons share the mission"],
  GNEEZY,"Evidence that donations cannot sustain apps.",
  J(W["d_patron"],K("gneezy2010"))),
 ("frm","Freemium","Free core, paid extras.",
  ["Funds steady work","Free core keeps reach"],
  NS,"Evidence that freemium pushes dark patterns.",
  K("anderson2009")),
 ("paid","Pay once","Buy it, own it.",
  ["Clear deal","No incentive to harvest data"],
  NS,"Evidence that paid apps lose users.",
  KNONE),
 ("ads","Advertising","Free, paid by advertisers.",
  ["Free for everyone","Proven model"],
  NS,"Evidence that ads in intimate apps harm users.",
  KNONE),
 ],[R_START])
t("cat-grow","Referral Codes in the Docs?","Is it fine for the app's guide to carry the maker's referral codes, or should the docs stay free of them?",
 "The guide carries referral codes for an AI tool. US endorsement rules ask that material connections be disclosed; purists say docs should not sell.","coin",[
 ("fine","Fine if disclosed","Say it, and it's fair.",
  ["Small projects need income","Disclosure lets readers judge"],
  NS,"Evidence that disclosed referrals mislead.",
  W["ftc255"]),
 ("out","Keep docs free of referrals","Docs teach, they don't sell.",
  ["Referrals colour advice","Users trust neutral docs more"],
  NS,"Evidence that referrals reduce trust.",
  KNONE),
 ])
t("cat-grow","Open Source or All Rights Reserved?","Should the app be open source, source-available, or all rights reserved?",
 "The site says 'All rights reserved'. Open-source advocates say openness builds trust, especially for privacy claims; makers worry about forks and income.","book",[
 ("open","Open source","Anyone can read and reuse it.",
  ["Privacy claims can be checked","Communities can keep it alive"],
  NS,"Evidence that open source costs makers their living.",
  J(W["osd"],K("lerner2002","raymond1999"))),
 ("src","Source-available","Read it, don't resell it.",
  ["Lets people audit","Protects the maker's income"],
  NS,"Evidence that source-available code is audited.",
  K("eghbal2020")),
 ("closed","All rights reserved","The maker keeps control.",
  ["Stops low-quality forks","Keeps the work's integrity"],
  NS,"Evidence that closed code hides harm.",
  W["d_rights"]),
 ],[R_OSS])
t("cat-grow","Community-Made Skins?","Should users be able to build and share their own skins (topic maps), or should skins come only from the maker?",
 "Community content spreads an idea fast; it also brings moderation work. Visible rules improve newcomer behaviour in online communities.","grid",[
 ("open","Open to community skins","Let anyone map a subject.",
  ["More subjects than one maker can cover","Communities know their own subjects"],
  MATIAS,"Evidence that community skins lower quality.",
  J(W["ccbysa"],W["covenant"],K("matias2019"))),
 ("curated","Curated by the maker only","One hand on the map.",
  ["Quality and tone stay consistent","Adult content needs care"],
  NS,"Evidence that curation slows growth.",
  W["appleugc"]),
 ],[R_OSS])
t("cat-grow","Many Maps or One Universal Map?","Should the app offer many separate subject maps (skins), or one universal map of a person?",
 "The app runs many skins on one engine. A single universal map would be simpler; separate maps keep each subject deep.","orbital",[
 ("many","Many separate maps","One map per subject.",
  ["Each subject needs its own questions","Users pick what interests them"],
  IYEN,"Evidence that many maps confuse users.",
  K("iyengar2000")),
 ("one","One universal map","One map of a whole person.",
  ["Connections across subjects","Fewer choices to make"],
  SCHEIB,"Evidence that a universal map is too shallow.",
  K("scheibehenne2010")),
 ])
t("cat-grow","Growth or Depth?","Should the app's next effort go into reaching more users, or into deepening it for the people already using it?",
 "Startup advice favours growth loops; long-time users want depth. Habit-forming design draws critics.","spark",[
 ("grow","Grow the user count","More people, more value.",
  ["Comparison needs other users","Growth funds the work"],
  NS,"Evidence that growth hurts current users.",
  K("ries2011","eyal2014")),
 ("depth","Deepen it for current users","Better, not bigger.",
  ["Loyal users sustain small projects","Growth tactics can become manipulative"],
  NS,"Evidence that depth alone keeps a project alive.",
  K("gray2018")),
 ],[R_START])
t("cat-grow","How Far for Accessibility?","Should the app aim beyond WCAG AA (for example, AAA-size 44-pixel touch targets), or is AA enough?",
 "WCAG 2.2 sets 24-pixel targets at AA and 44-pixel targets at AAA. Most home pages fail even automated WCAG checks.","hand",[
 ("aaa","Aim beyond AA","Big targets, high contrast.",
  ["Touch apps need large targets","Most sites already fail"],
  W["webaim"],"Evidence that AAA targets crowd the screen.",
  J(W["wcag44"],W["webaim"])),
 ("aa","AA is enough","Meet the common standard.",
  ["AA is the widely required level","AAA everywhere can limit design"],
  NS,"Evidence that AA leaves users out.",
  J(W["wcag24"],W["wcag143"])),
 ],[R_A11Y])
t("cat-grow","Translate Early or English First?","Should the app be translated and culturally adapted early, or stay English-first until it is mature?",
 "Culturally adapted interfaces test faster and better liked; translation of intimate vocabulary is hard and costly.","speaker",[
 ("early","Translate early","Meet people in their language.",
  ["Intimacy is felt in one's first language","Adapted interfaces work better"],
  REIN,"Evidence that early translation wastes effort.",
  K("reinecke2011")),
 ("english","English first","Get it right, then translate.",
  ["Topics still change","Bad translations of intimate words harm trust"],
  NS,"Evidence that English-first loses most users.",
  KNONE),
 ])
assert len(T)==46,len(T)
