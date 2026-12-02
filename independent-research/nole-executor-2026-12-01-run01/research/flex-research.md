# Flexcapades — research

Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). NOT fully blind: built last, after reading the app's own public docs (quick start, glossary, FAQ and guide) under the owner's access order; no Flex skin file (production JSON, samples, bibliography or earlier reconstruction) was opened. Positions are quoted in the words of the texts that set rules for apps like this one: the GDPR and the ePrivacy Directive, the UK Online Safety Act 2023 and Ofcom, the EU AI Act, W3C's WCAG 2.2, the US FTC Endorsement Guides, the Open Source Definition, SAG-AFTRA's intimacy-coordinator standards and Apple's App Review Guidelines (company rules, labelled). The app's own docs are quoted as the app's claims, labelled. Research works were verified online (Crossref, OpenAlex abstracts, DataCite, Open Library).

## §1 Domain framing

**Domain.** The Flexcapades app itself: features, flows and growth (guide registry entry 'The Flexcapades app itself (features, flows, growth)', treated as authoritative). The skin asks how a new user should start, how ratings should be asked and shown, how comparison should work, what the app's AI should write, how data should be stored and shared, how adult content and safety should be handled, and how the app should be built, funded and grown.

**Mode: stance, and why.** Every topic is a contested product decision held with varying conviction by users, makers, researchers, regulators, standards bodies and advocates. Activity mode (how often a holder does something) was considered, because using an app is a practice, but the disputes are about what the app should do, not how often people use it.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance stated by a law or regulator (GDPR, ePrivacy, Online Safety Act, Ofcom, EU AI Act, FTC); by a standards body (W3C, OSI, Creative Commons); by a union document (SAG-AFTRA); by a company's published rules (Apple, labelled); by the app's own docs (labelled as the app's claims); by an advocacy body (EFF, Scarleteen, labelled); or by a verified research work. Experimental findings are reported as results of their stated setups.

**Stance of the skin.** No side is assumed right, including the app's own. Each current feature described in the docs (list-first start, a 54-topic first pass, hidden power tools, popularity order, no accounts, device-only storage, a count with no opt-out, embedded PNG data, own API keys, the lower Heat value for pairs, a self-declared adult gate, patron funding, referral codes, all rights reserved) appears as one pole, and the opposite pole is held at 56 or more by a named archetype.

**Not fully blind: exposures.** This skin was built last, with the owner's order (2026-12-02 05:06 CST) allowing everything except the Flex skin files. (1) The researcher read the app's public docs (quick start, glossary and FAQ in full; most of the guide), and the docs shaped the choice of topics: most topics ask whether a documented feature is the right choice. (2) An earlier git-log incident exposed one owner commit subject showing that production Flex uses the topic prefix 'xfl' and has a topic explaining Circle Minus with 'disagreement' wording; this skin uses the prefix 'flx' and has no Circle Minus or Indaba topic (see Boundaries). (3) The 24 skins already built in this run were readable, and Sex's research §3.12 was read to carry its unheld pole. No production Flex skin JSON, samples, bibliography or earlier independent Flex reconstruction was opened, and no repo-wide search was run. Details: §5, PROVENANCE and INDEPENDENT-AUDIT.

**Boundaries with neighbouring skins.**
- Tech keeps platform regulation, AI governance and privacy law in general; Flex uses those laws only as they bear on this app's design.
- Sage keeps AI models' behaviour in general; Flex keeps only the app's own use of AI (whether to write, keys, defaults, labels, drafting negotiations, AI-built code).
- Sex keeps desire, consent law, kink and sexual health as subjects; Flex keeps how an app should treat hard limits, risk flags, age checks and safety checks.
- Discourse keeps the craft of dialogue and Meta-Indaba keeps the practice of meeting; Flex has no topic on how the app runs its Indaba or Circle Minus view, which was left out to keep clear of the exposed production topic (§5).
- Praxi keeps statistics as method; Flex keeps rating-scale design only as a product choice.

**Carry-over.** Sex's unheld pole *Leave it to the cast* (intimacy coordinators) is carried as *Leave it to the people involved* (§3.37), held at 86 by The Experienced Scene Player. Meta-Indaba, Discourse and Sage left nothing unheld.

**Central-holder spread.** Every topic has at least one 80+ holder; no archetype holds 80+ on more than 3 topics (7 at 3, 6 at 2, 14 at 1; 3 at none).

**Institutional archetypes.** Seven: The EU Data-Protection Authority Official, The W3C Accessibility Guidelines Editor, The UK Online-Safety Regulator Official, The App-Store Review Officer (company rules, labelled), The US Consumer-Protection Official, The Open-Source Licence Steward and The Screen-Union Intimacy Standards Officer.

**Official statements first; claims labelled.** Where a body has written its rule, it is quoted. Apple's guidelines are company rules; EFF and Scarleteen are advocacy or education organisations; NN/g articles are company articles; the app's own docs are the app's claims. The SAG-AFTRA passage was read from search-index text of its PDF because the union's site returned 403, and is marked as such.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.

## §2 Topic rationale

### First Run and Onboarding

- **List or Map First?** (§3.1). The app's docs say a first-time user starts in List View and the map opens only after the first pass; others argue the map is the hook that makes people stay. Poles: Start in the list / Start on the map

- **How Long Is the First Pass?** (§3.2). The docs set a 54-topic first pass of about 20 minutes. Survey research finds that a longer stated length lowers starts and completions. Poles: A short first pass / Ask everything up front / Let each user choose

- **Hide Power Tools Until Earned?** (§3.3). The docs say advanced controls 'appear only when there is enough rating data'. Progressive disclosure is a standard usability pattern; power users find hidden tools frustrating. Poles: Unlock as data grows / Show everything from the start

- **Which Topics Come First?** (§3.4). The docs order categories and topics by 'synthesized popularity'. Survey methodologists worry about order effects; measurement people want early coverage of every dimension. Poles: Most popular first / Spread across the map / Random order

- **Celebrate Milestones?** (§3.5). Gamification reviews find positive but context-dependent effects; critics see reward loops as a dark pattern. Poles: Reward moments / Keep it plain

- **Accounts or No Accounts?** (§3.6). The docs promise 'No account. No cloud.' App stores ask that apps without account features work without a login; growth teams value accounts for retention. Poles: No account, device only / Optional account for sync / Account required

### Rating and Measurement

- **Fine Slider or Few Steps?** (§3.7). Web-survey experiments find sliders raise break-offs and time without changing answers; fine scales can carry more nuance. Poles: Fine-grained slider / A few labelled steps

- **One Score or Two?** (§3.8). The app separates conviction from openness; critics say two numbers per topic double the effort and confuse newcomers. Poles: Separate conviction and openness / One score only

- **More Than Two Sides?** (§3.9). The app uses sliders, triangles and switchboxes. Many questions have more than two sides; extra shapes add learning cost. Poles: Allow three or four poles / Keep every question two-sided

- **Types or Dimensions?** (§3.10). Named types are memorable and shareable; psychometricians criticise type indicators such as the MBTI for weak evidence. Poles: Name archetypes / Show only dimensions

- **Should Results Flatter?** (§3.11). Shame-free wording matters for an intimacy map; psychologists warn that flattering, general descriptions feel accurate whatever they say (the Forer effect). Poles: Warm, affirming wording / Plain, neutral wording

- **Import From Other Tests?** (§3.12). The docs describe Scan or Import. Data-portability law favours moving one's data; methodologists warn that different instruments do not map cleanly. Poles: Accept imports / Native ratings only

- **How Should a Hard Limit Work?** (§3.13). The docs treat a Hard Limit as distinct from 'Not Interested', and say Scribe keeps hard limits out. Some players want limits that can be renegotiated. Poles: An absolute block / A strong negative rating

### Comparison and Matching

- **Show Only Shared Yeses?** (§3.14). The docs' Blind Comparison 'deletes non-matching data at import'. Cryptographers have private-matching methods; therapists say differences are what couples need to talk about. Poles: Only shared interests / Full side-by-side

- **Give a Compatibility Score?** (§3.15). Dating apps sell scores; research finds self-reported traits cannot predict who will desire whom. Poles: Give a match score / No score, just the map

- **Similar or Complementary?** (§3.16). Similarity predicts initial attraction in studies; in kink, complementary roles matter. Poles: Match similar people / Match complements

- **One Group Profile or Many Voices?** (§3.17). The app supports group profiles. Merging is simple; averaging can hide one person's limit. Poles: Merge into one group profile / Keep each person visible

- **Whose Limit Governs a Pair?** (§3.18). The docs say pair runs use the lower Heat value. Consent practice favours the lower bound; some couples want to meet in the middle. Poles: The lower comfort level / The average / Ask each time

- **Point Users to Outside Communities?** (§3.19). The docs list hundreds of community links. Online meeting has displaced friends and family as matchmakers; outside links bring risks the app cannot control. Poles: Link out to communities / Stay self-contained

### AI-Written Output

- **Should the App Write With AI?** (§3.20). The app's Scribe writes stories and discussions from ratings. People trust AI-written self-presentation less when they suspect AI. Poles: AI writing as a core feature / An optional add-on / No AI writing

- **Your Own Key or a Hosted Service?** (§3.21). The docs say Scribe is 'powered by your own API keys'. Own keys keep costs and data off the maker's servers; most users do not have a key. Poles: Bring your own key / A hosted service

- **How Explicit by Default?** (§3.22). The docs describe five explicitness levels. Defaults strongly shape choices; a high default suits adults who came for it, a low one protects the surprised. Poles: A high default / Start low, let users raise it

- **Label AI-Written Text?** (§3.23). The EU AI Act requires machine-readable marking of AI-generated content from August 2026; for private use, some say labels are clutter. Poles: Label every output / No label for private use

- **Should AI Draft Scene Negotiations?** (§3.24). The docs say Scene Setter 'plans and negotiates play'. Consent educators say negotiation is a conversation between people, not a document. Poles: Let AI draft the negotiation / People negotiate; AI only lists overlaps

- **AI-Built App?** (§3.25). The docs say the current version 'was vibe coded over 52 days'. Studies find AI-assisted code can be less secure and, for experienced developers, slower. Poles: AI-built is fine if tested / Needs a human-written core

### Privacy and Data

- **Device Only or Cloud Sync?** (§3.26). The docs say 'Your data never leaves your device.' Local-first researchers argue for ownership without giving up sync. Poles: Keep everything on the device / Offer cloud sync

- **Count Visits Without an Opt-Out?** (§3.27). The docs say the anonymous count has 'no opt-out' because no identity is collected. EU device-storage rules allow storage without consent only where strictly necessary; re-identification research says anonymity is hard. Poles: Count anonymously, no opt-out / Count, with an opt-out / Count nothing

- **Data Inside Shared Images?** (§3.28). The docs describe PNG exports with an embedded profile. Convenient for import; risky if an image travels further than intended. Poles: Embed the profile in the image / Keep images data-free

- **Is Sexual Data Special?** (§3.29). GDPR Art. 9 treats data on sex life and sexual orientation as a special category. Behavioural traces can reveal orientation; local-only makers say the user holds the data. Poles: Treat it as high-risk data / Ordinary data, the user's call

- **Hide by Default When Sharing?** (§3.30). Privacy-by-default law says only necessary data should be processed by default; sharers may want the whole map seen. Poles: Hidden until chosen / Shown unless hidden

- **Ask Users for Research Data?** (§3.31). The docs describe an optional anonymous survey that 'asks first'. Researchers want data on intimacy; privacy advocates say such data is never truly anonymous. Poles: Ask for research data / Never collect it

- **One-Tap Delete Everything?** (§3.32). App-store rules require in-app account deletion; GDPR says consent must be as easy to withdraw as to give. Accidental wipes are a real risk. Poles: One tap deletes everything / Keep a recovery step

### Adult Content, Safety and Care

- **How Strong Should the Age Check Be?** (§3.33). The docs gate only the adult map. UK law and Ofcom require 'highly effective' checks for pornography services and say self-declaration is not enough; the EFF says every age-verification system is a surveillance system. [Revision: Ofcom guidance January 2025; US law after Free Speech Coalition v. Paxton (2025)] Poles: A self-declared gate / Highly effective age checks / No gate at all

- **Adult Map in the Same App?** (§3.34). The docs keep one app with the adult map gated. Store rules bar overtly sexual material; separation protects general users and the adult map alike. Poles: Same app, behind a gate / A separate app or site

- **App Stores or the Open Web?** (§3.35). Store review bars overtly sexual material and adds rules for user content; the open web avoids gatekeepers but loses reach. Poles: The open web only / Ship through app stores

- **Flag Risky Practices?** (§3.36). Sex educators favour flagged risk information; some practitioners say flags read as judgement. Poles: Flag high-risk practices / Leave flags out

- **Built-In Safety Check or Leave It to the People Involved?** (§3.37). Carried from the Sex skin, whose *Leave it to the cast* pole on intimacy coordinators had no holder. Screen unions set coordinator standards; experienced players say they manage their own safety. Poles: Build in a safety check / Leave it to the people involved

- **May AI Cross a Hard Limit in Fiction?** (§3.38). The docs say Scribe keeps hard limits out. Some users want to explore fantasy past their real-life limits. Poles: Never, even in fiction / Only if the user lifts it

### Building, Money and Growth

- **How Should the App Be Funded?** (§3.39). The docs say 'the site stays up because of patrons'. Pay-what-you-want can earn well when tied to a cause; ads in an intimacy app raise privacy alarms. Poles: Donations and patrons / Freemium / Pay once / Advertising

- **Referral Codes in the Docs?** (§3.40). The guide carries referral codes for an AI tool. US endorsement rules ask that material connections be disclosed; purists say docs should not sell. Poles: Fine if disclosed / Keep docs free of referrals

- **Open Source or All Rights Reserved?** (§3.41). The site says 'All rights reserved'. Open-source advocates say openness builds trust, especially for privacy claims; makers worry about forks and income. Poles: Open source / Source-available / All rights reserved

- **Community-Made Skins?** (§3.42). Community content spreads an idea fast; it also brings moderation work. Visible rules improve newcomer behaviour in online communities. Poles: Open to community skins / Curated by the maker only

- **Many Maps or One Universal Map?** (§3.43). The app runs many skins on one engine. A single universal map would be simpler; separate maps keep each subject deep. Poles: Many separate maps / One universal map

- **Growth or Depth?** (§3.44). Startup advice favours growth loops; long-time users want depth. Habit-forming design draws critics. Poles: Grow the user count / Deepen it for current users

- **How Far for Accessibility?** (§3.45). WCAG 2.2 sets 24-pixel targets at AA and 44-pixel targets at AAA. Most home pages fail even automated WCAG checks. Poles: Aim beyond AA / AA is enough

- **Translate Early or English First?** (§3.46). Culturally adapted interfaces test faster and better liked; translation of intimate vocabulary is hard and costly. Poles: Translate early / English first


## §3 Reasons and statistics backing each position

### §3.1 List or Map First?

- **Start in the list.** A list is easy to scan and finish; The map means little before any ratings. *Stat:* No reliable statistic found. *Move:* Evidence that a list-first start loses users before the reveal. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), 'First run': 'The map is what you earn, not where you start.'; Jakob Nielsen, 'Progressive Disclosure' (Nielsen Norman Group article, 2006; company article, labelled; fetched 2026-12-02): 'Progressive disclosure defers advanced or rarely used features to a secondary screen, making applications easier to learn and less error-prone'

- **Start on the map.** The map is what makes the app distinctive; Seeing the shape invites exploration. *Stat:* No reliable statistic found. *Move:* Evidence that an empty map confuses new users. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.2 How Long Is the First Pass?

- **A short first pass.** Fewer people quit a short survey; Later answers get careless. *Stat:* Galesic and Bosnjak (2009), stated length manipulated at 10, 20 and 30 minutes: 'the longer the stated length, the fewer respondents started and completed the questionnaire'; later answers were 'faster, shorter, and more uniform'. *Move:* Evidence that a short pass gives a misleading first map. *Key results:* Galesic (2009, *Public Opinion Quarterly* 73, 349-360) 'Effects of Questionnaire Length on Participation and Indicators of Response Quality in a Web Survey' doi:10.1093/poq/nfp031; Krosnick (1991, *Applied Cognitive Psychology* 5, 213-236) 'Response strategies for coping with the cognitive demands of attitude measures in surveys' doi:10.1002/acp.2350050305; FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'Categories are ordered by synthesized popularity, most popular first'

- **Ask everything up front.** A partial map can mislead; People who stay are committed. *Stat:* No reliable statistic found. *Move:* Evidence that full-length first passes keep data quality high. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Let each user choose.** Users differ in patience; Choice respects the user. *Stat:* No reliable statistic found. *Move:* Evidence that open-ended choice lowers completion. *Key results:* Schwartz (2004) *The Paradox of Choice*

### §3.3 Hide Power Tools Until Earned?

- **Unlock as data grows.** Fewer controls means fewer early mistakes; Unlocking gives a sense of progress. *Stat:* No reliable statistic found. *Move:* Evidence that hidden tools are never found. *Key results:* Jakob Nielsen, 'Progressive Disclosure' (Nielsen Norman Group article, 2006; company article, labelled; fetched 2026-12-02): 'Progressive disclosure defers advanced or rarely used features to a secondary screen, making applications easier to learn and less error-prone'; FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'Hiding them early keeps a new user focused on the first pass'; Nielsen (1993) *Usability Engineering*

- **Show everything from the start.** Experienced users want speed; Hidden features hurt discoverability. *Stat:* No reliable statistic found. *Move:* Evidence that full menus overwhelm first-time users. *Key results:* Nielsen Norman Group, '10 Usability Heuristics' (company article, labelled; fetched 2026-12-02): 'The design should always keep users informed about what is going on'

### §3.4 Which Topics Come First?

- **Most popular first.** Familiar topics ease people in; Matches are likelier between partners. *Stat:* No reliable statistic found. *Move:* Evidence that popularity order skews the map. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'Categories are ordered by synthesized popularity, most popular first'

- **Spread across the map.** Early answers should map the whole space; Avoids a lopsided first map. *Stat:* No reliable statistic found. *Move:* Evidence that spread-out first questions confuse users. *Key results:* Krosnick (1991, *Applied Cognitive Psychology* 5, 213-236) 'Response strategies for coping with the cognitive demands of attitude measures in surveys' doi:10.1002/acp.2350050305

- **Random order.** Fixed order biases later answers; Randomising is standard survey practice. *Stat:* Galesic and Bosnjak (2009), stated length manipulated at 10, 20 and 30 minutes: 'the longer the stated length, the fewer respondents started and completed the questionnaire'; later answers were 'faster, shorter, and more uniform'. *Move:* Evidence that random order hurts completion. *Key results:* Galesic (2009, *Public Opinion Quarterly* 73, 349-360) 'Effects of Questionnaire Length on Participation and Indicators of Response Quality in a Web Survey' doi:10.1093/poq/nfp031

### §3.5 Celebrate Milestones?

- **Reward moments.** Rewards keep people going; A reveal makes effort feel worth it. *Stat:* Hamari, Koivisto and Sarsa (2014), literature review: gamification 'provides positive effects, however, the effects are greatly dependent on the context'. *Move:* Evidence that rewards lower answer quality. *Key results:* Hamari et al. (2014, *2014 47th Hawaii International Conference on System Sciences*, 3025-3034) 'Does Gamification Work? -- A Literature Review of Empirical Studies on Gamification' doi:10.1109/HICSS.2014.377; FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), 'First run': 'The map is what you earn, not where you start.'

- **Keep it plain.** Rewards can push hurried answers; Reward loops can become manipulative. *Stat:* Mathur et al. (2019): across '~53K product pages from ~11K shopping websites, we discover 1,818 dark pattern instances'. *Move:* Evidence that plain progress loses users. *Key results:* Gray et al. (2018, *Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems*, 1-14) 'The Dark (Patterns) Side of UX Design' doi:10.1145/3173574.3174108; Mathur et al. (2019, *Proceedings of the ACM on Human-Computer Interaction* 3, 1-32) 'Dark Patterns at Scale: Findings from a Crawl of 11K Shopping Websites' doi:10.1145/3359183

### §3.6 Accounts or No Accounts?

- **No account, device only.** Nothing to leak if nothing is stored; Lower barrier to starting. *Stat:* No reliable statistic found. *Move:* Evidence that device-only users lose their data often. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'No account. No cloud. Your data never leaves your device.'; Apple, App Review Guidelines 5.1.1(v) (company rules, labelled): 'If your app doesn't include significant account-based features, let people use it without a login'; 'If your app supports account creation, you must also offer account deletion within the app'

- **Optional account for sync.** Lets people use several devices; Keeps the default private. *Stat:* No reliable statistic found. *Move:* Evidence that optional accounts become de facto required. *Key results:* Kleppmann, Wiggins, van Hardenberg and McGranaghan, 'Local-first software' (Ink & Switch essay, 2019; fetched 2026-12-02): 'the cloud gives us collaboration, but old-fashioned apps give us ownership'

- **Account required.** Makes recovery and support possible; Lets the product learn what works. *Stat:* No reliable statistic found. *Move:* Evidence that required sign-up loses most new users. *Key results:* Ries (2011) *The Lean Startup*

### §3.7 Fine Slider or Few Steps?

- **Fine-grained slider.** Captures small differences; Fits a map drawn from distances. *Stat:* No reliable statistic found. *Move:* Evidence that fine scales add real information over a few steps. *Key results:* Preston (2000, *Acta Psychologica* 104, 1-15) 'Optimal number of response categories in rating scales: reliability, validity, discriminating power, and respondent preferences' doi:10.1016/S0001-6918(99)00050-5

- **A few labelled steps.** Sliders raise drop-out; Labelled steps are easier for everyone. *Stat:* Funke, Reips and Thomas (2011): slider scales 'lead to statistically significantly higher break-off rates (odds ratio = 6.9)' than radio buttons.; Couper et al. (2006), web experiment: the visual analog scale 'had higher rates of missing data and longer completion times' than radio buttons or numeric entry. *Move:* Evidence that steps lose information people care about. *Key results:* Funke et al. (2010, *Social Science Computer Review* 29, 221-231) 'Sliders for the Smart: Type of Rating Scale on the Web Interacts With Educational Level' doi:10.1177/0894439310376896; Couper et al. (2006, *Social Science Computer Review* 24, 227-245) 'Evaluating the Effectiveness of Visual Analog Scales: A Web Experiment' doi:10.1177/0894439305281503

### §3.8 One Score or Two?

- **Separate conviction and openness.** Strength and openness are different things; Shows where people can meet. *Stat:* No reliable statistic found. *Move:* Evidence that users cannot tell the two apart. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **One score only.** Halves the work; Fewer chances for confusion. *Stat:* Galesic and Bosnjak (2009), stated length manipulated at 10, 20 and 30 minutes: 'the longer the stated length, the fewer respondents started and completed the questionnaire'; later answers were 'faster, shorter, and more uniform'. *Move:* Evidence that one score hides what matters. *Key results:* Krosnick (1991, *Applied Cognitive Psychology* 5, 213-236) 'Response strategies for coping with the cognitive demands of attitude measures in surveys' doi:10.1002/acp.2350050305

### §3.9 More Than Two Sides?

- **Allow three or four poles.** Forcing two sides distorts views; Richer shapes show richer maps. *Stat:* No reliable statistic found. *Move:* Evidence that users misread triangle and box widgets. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Keep every question two-sided.** One widget is easier to learn; Comparable across topics. *Stat:* Couper et al. (2006), web experiment: the visual analog scale 'had higher rates of missing data and longer completion times' than radio buttons or numeric entry. *Move:* Evidence that two-sided questions lose real positions. *Key results:* Couper et al. (2006, *Social Science Computer Review* 24, 227-245) 'Evaluating the Effectiveness of Visual Analog Scales: A Web Experiment' doi:10.1177/0894439305281503

### §3.10 Types or Dimensions?

- **Name archetypes.** Names are memorable; Types make comparison easy. *Stat:* No reliable statistic found. *Move:* Evidence that type labels change how people rate. *Key results:* Eyal (2014) *Hooked*

- **Show only dimensions.** Types throw away information; Type tests have weak validity. *Stat:* No reliable statistic found. *Move:* Evidence that dimensions alone bore users. *Key results:* Pittenger (1993, *Review of Educational Research* 63, 467-488) 'The Utility of the Myers-Briggs Type Indicator' doi:10.3102/00346543063004467

### §3.11 Should Results Flatter?

- **Warm, affirming wording.** Shame keeps people from honest answers; Affirmation helps people talk. *Stat:* No reliable statistic found. *Move:* Evidence that warm wording lowers accuracy. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Plain, neutral wording.** Flattery feels true whatever it says; Neutral words travel between partners. *Stat:* No reliable statistic found. *Move:* Evidence that neutral wording drives users away. *Key results:* Forer (1949, *The Journal of Abnormal and Social Psychology* 44, 118-123) 'The fallacy of personal validation: a classroom demonstration of gullibility' doi:10.1037/h0059240

### §3.12 Import From Other Tests?

- **Accept imports.** People should not have to start over; Your data is yours to move. *Stat:* No reliable statistic found. *Move:* Evidence that imported answers distort maps. *Key results:* GDPR Art. 20(1) (fetched 2026-12-02): a right to receive one's data 'in a structured, commonly used and machine-readable format'

- **Native ratings only.** Other tests ask different questions; Mapping one scale onto another adds error. *Stat:* No reliable statistic found. *Move:* Evidence that imports match native ratings. *Key results:* Krosnick (1991, *Applied Cognitive Psychology* 5, 213-236) 'Response strategies for coping with the cognitive demands of attitude measures in surveys' doi:10.1002/acp.2350050305

### §3.13 How Should a Hard Limit Work?

- **An absolute block.** Limits must be honoured without exception; Clear rules build trust. *Stat:* No reliable statistic found. *Move:* Evidence that absolute blocks stop people revisiting limits. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): Scribe 'keeps anything marked as a Hard Limit' out of what it writes; Scarleteen, 'Yes, No, Maybe So: A Sexual Inventory Stock List' (sex-education organisation; Tulane Campus Health PDF copy, fetched 2026-12-02): a self-inventory titled 'a sexual inventory stock list' with Yes, No and Maybe codes

- **A strong negative rating.** Limits change over time; A scale keeps nuance. *Stat:* No reliable statistic found. *Move:* Evidence that soft limits are crossed. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.14 Show Only Shared Yeses?

- **Only shared interests.** No one learns what the other refused; Lowers the risk of pressure. *Stat:* No reliable statistic found. *Move:* Evidence that blind matching hides important differences. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'Blind Comparison deletes non-matching data at import'; Freedman et al. (2004, *Lecture Notes in Computer Science*, 1-19) 'Efficient Private Matching and Set Intersection' doi:10.1007/978-3-540-24676-3_1

- **Full side-by-side.** Differences need talking about; Hidden gaps surface later. *Stat:* No reliable statistic found. *Move:* Evidence that full comparison causes pressure. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.15 Give a Compatibility Score?

- **Give a match score.** People like a simple summary; Scores invite exploration. *Stat:* No reliable statistic found. *Move:* Evidence that scores predict anything about a pair. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **No score, just the map.** Pair desire is not predictable from traits; A number can end a conversation early. *Stat:* Joel, Eastwick and Finkel (2017), two speed-dating studies with more than 100 self-report measures: models 'were unable to predict relationship variance using any combination of traits and preferences reported before the dates'. *Move:* Evidence that scores help couples. *Key results:* Joel et al. (2017, *Psychological Science* 28, 1478-1489) 'Is Romantic Desire Predictable? Machine Learning Applied to Initial Romantic Attraction' doi:10.1177/0956797617714580; Finkel et al. (2012, *Psychological Science in the Public Interest* 13, 3-66) 'Online Dating: A Critical Analysis From the Perspective of Psychological Science' doi:10.1177/1529100612436522

### §3.16 Similar or Complementary?

- **Match similar people.** Similarity predicts attraction; Shared ratings are easy to read. *Stat:* Montoya, Horton and Kirchner (2008), meta-analysis of 460 effect sizes: 'the effect of actual similarity in existing relationships was not significant', while perceived similarity still predicted attraction. *Move:* Evidence that similarity matters in existing relationships. *Key results:* Montoya et al. (2008, *Journal of Social and Personal Relationships* 25, 889-922) 'Is actual similarity necessary for attraction? A meta-analysis of actual and perceived similarity' doi:10.1177/0265407508096700

- **Match complements.** Roles like giving and receiving fit together; Sameness can miss a good fit. *Stat:* No reliable statistic found. *Move:* Evidence that complement matching works. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.17 One Group Profile or Many Voices?

- **Merge into one group profile.** Groups need one plan; Simpler to read. *Stat:* No reliable statistic found. *Move:* Evidence that merged profiles hide limits. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Keep each person visible.** An average can hide one person's no; Individuals stay accountable. *Stat:* No reliable statistic found. *Move:* Evidence that individual views overwhelm groups. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.18 Whose Limit Governs a Pair?

- **The lower comfort level.** Consent needs both people; Lower bound avoids pressure. *Stat:* No reliable statistic found. *Move:* Evidence that lower-bound rules frustrate couples. *Key results:* SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; union document, search-index text of the PDF because sagaftra.org returned 403 to direct fetch, marked): a coordinator is 'an advocate, a liaison between actors and production'; the aim is that actors 'give their informed and continued consent'

- **The average.** Both people count equally; Avoids one person always deciding. *Stat:* No reliable statistic found. *Move:* Evidence that averaging pushes people past comfort. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Ask each time.** Comfort changes from day to day; Asking is itself consent. *Stat:* No reliable statistic found. *Move:* Evidence that repeated asking wears people down. *Key results:* SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; union document, search-index text of the PDF because sagaftra.org returned 403 to direct fetch, marked): a coordinator is 'an advocate, a liaison between actors and production'; the aim is that actors 'give their informed and continued consent'

### §3.19 Point Users to Outside Communities?

- **Link out to communities.** Isolation is a harm; Communities teach safety. *Stat:* Rosenfeld, Thomas and Hausen (2019), 2017 US survey: for heterosexual couples, 'meeting online has become the most popular way couples meet'. *Move:* Evidence that linked communities harm users. *Key results:* Rosenfeld et al. (2019, *Proceedings of the National Academy of Sciences* 116, 17753-17758) 'Disintermediating your friends: How online dating in the United States displaces other ways of meeting' doi:10.1073/pnas.1908630116

- **Stay self-contained.** Outside spaces have their own risks; Links go stale. *Stat:* No reliable statistic found. *Move:* Evidence that self-contained apps leave users isolated. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.20 Should the App Write With AI?

- **AI writing as a core feature.** Turns ratings into something people can use; One profile is enough to get value. *Stat:* No reliable statistic found. *Move:* Evidence that AI writing harms trust between partners. *Key results:* Hancock et al. (2020, *Journal of Computer-Mediated Communication* 25, 89-100) 'AI-Mediated Communication: Definition, Research Agenda, and Ethical Considerations' doi:10.1093/jcmc/zmz022

- **An optional add-on.** Not everyone wants AI; Keeps the core simple. *Stat:* No reliable statistic found. *Move:* Evidence that optional features go unused. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **No AI writing.** Suspected AI text loses trust; Intimate words should be one's own. *Stat:* Jakesch et al. (2019), three experiments: only in mixed sets, participants 'mistrusted hosts whose profiles were labeled as or suspected to be written by AI'. *Move:* Evidence that AI writing improves communication. *Key results:* Jakesch et al. (2019, *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*, 1-13) 'AI-Mediated Communication: How the Perception that Profile Text was Written by AI Affects Trustworthiness' doi:10.1145/3290605.3300469

### §3.21 Your Own Key or a Hosted Service?

- **Bring your own key.** No middleman sees the text; No running costs for a small project. *Stat:* No reliable statistic found. *Move:* Evidence that few users ever set up a key. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), Scribe 5.0: 'powered by your own API keys'

- **A hosted service.** Most people will not get an API key; Easier support and safety checks. *Stat:* No reliable statistic found. *Move:* Evidence that hosted AI adds privacy risk. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.22 How Explicit by Default?

- **A high default.** Users came for explicit writing; Low defaults feel patronising. *Stat:* No reliable statistic found. *Move:* Evidence that high defaults upset users. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Start low, let users raise it.** Defaults stick; Raising is easy, unseeing is not. *Stat:* Johnson and Goldstein (2003), organ-donor defaults: 'Default options can lead to striking differences in preferences'. *Move:* Evidence that low defaults frustrate adults. *Key results:* Johnson (2003, *Science* 302, 1338-1339) 'Do Defaults Save Lives?' doi:10.1126/science.1091721; Thaler (2008) *Nudge*

### §3.23 Label AI-Written Text?

- **Label every output.** People deserve to know; Labels travel when text is shared. *Stat:* No reliable statistic found. *Move:* Evidence that labels change nothing. *Key results:* EU AI Act (Regulation (EU) 2024/1689) Art. 50(2) (unofficial consolidated text at artificialintelligenceact.eu, labelled; fetched 2026-12-02): generative systems' outputs must be 'marked in a machine-readable format and detectable as artificially generated or manipulated' [Revision: Art. 50 applies from 2 August 2026]

- **No label for private use.** Private text does not mislead anyone; Labels spoil immersion. *Stat:* Jakesch et al. (2019), three experiments: only in mixed sets, participants 'mistrusted hosts whose profiles were labeled as or suspected to be written by AI'. *Move:* Evidence that unlabelled text is shared and misleads. *Key results:* Jakesch et al. (2019, *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*, 1-13) 'AI-Mediated Communication: How the Perception that Profile Text was Written by AI Affects Trustworthiness' doi:10.1145/3290605.3300469

### §3.24 Should AI Draft Scene Negotiations?

- **Let AI draft the negotiation.** A draft breaks the ice; Covers points people forget. *Stat:* No reliable statistic found. *Move:* Evidence that AI drafts replace real talk. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **People negotiate; AI only lists overlaps.** Consent must be informed and continued; A script can pressure. *Stat:* No reliable statistic found. *Move:* Evidence that lists alone leave gaps. *Key results:* SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; union document, search-index text of the PDF because sagaftra.org returned 403 to direct fetch, marked): a coordinator is 'an advocate, a liaison between actors and production'; the aim is that actors 'give their informed and continued consent'

### §3.25 AI-Built App?

- **AI-built is fine if tested.** Lets a solo maker ship; Testing catches errors. *Stat:* No reliable statistic found. *Move:* Evidence that AI-built apps fail more. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), credits: the current version 'was vibe coded over 52 days' [Revision: as stated for 18 November 2026]

- **Needs a human-written core.** AI-assisted code is less secure; Maintainers need to know the code. *Stat:* Perry et al. (2023), user study: 'participants who had access to an AI assistant wrote significantly less secure code than those without access'.; Becker et al. (METR, 2025), randomised trial of 16 experienced developers on 246 tasks: 'allowing AI actually increases completion time by 19%'. [Revision: early-2025 tools; METR may update] *Move:* Evidence that AI-built code is as safe. *Key results:* Perry et al. (2023, *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security*, 2785-2799) 'Do Users Write More Insecure Code with AI Assistants?' doi:10.1145/3576915.3623157; Becker et al. (2025, *arXiv preprint 2507.09089*) 'Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity' arXiv:2507.09089

### §3.26 Device Only or Cloud Sync?

- **Keep everything on the device.** No server to breach; No account to subpoena. *Stat:* No reliable statistic found. *Move:* Evidence that local-only users lose data. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'No account. No cloud. Your data never leaves your device.'; Kleppmann et al. (2019, *Proceedings of the 2019 ACM SIGPLAN International Symposium on New Ideas, New Paradigms, and Reflections on Programming and Software*, 154-178) 'Local-first software: you own your data, in spite of the cloud' doi:10.1145/3359591.3359737

- **Offer cloud sync.** People use several devices; Backups prevent loss. *Stat:* No reliable statistic found. *Move:* Evidence that encrypted sync leaks. *Key results:* Kleppmann, Wiggins, van Hardenberg and McGranaghan, 'Local-first software' (Ink & Switch essay, 2019; fetched 2026-12-02): 'the cloud gives us collaboration, but old-fashioned apps give us ownership'

### §3.27 Count Visits Without an Opt-Out?

- **Count anonymously, no opt-out.** Makers need to know anyone uses it; Nothing personal is kept. *Stat:* No reliable statistic found. *Move:* Evidence that the count can identify someone. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), 'What the gate counts': 'There is no opt-out, because there is nothing to opt out of'; 'The anonymous survey is separate, and it asks first'

- **Count, with an opt-out.** Respect costs little; Anonymity claims are hard to prove. *Stat:* Rocher, Hendrickx and de Montjoye (2019): '99.98% of Americans would be correctly re-identified in any dataset using 15 demographic attributes'. *Move:* Evidence that opt-outs ruin the count. *Key results:* Directive 2002/58/EC (ePrivacy) Art. 5(3) as amended in 2009 (legislation.gov.uk, fetched 2026-12-02): storage or access on a device without consent only where 'strictly necessary in order for the provider of an information society service explicitly requested by the subscriber or user to provide the service'; Rocher et al. (2019, *Nature Communications* 10) 'Estimating the success of re-identifications in incomplete datasets using generative models' doi:10.1038/s41467-019-10933-3

- **Count nothing.** Any count is a habit to grow; Intimate apps should collect nothing. *Stat:* No reliable statistic found. *Move:* Evidence that makers without data build worse apps. *Key results:* Zuboff (2019) *The Age of Surveillance Capitalism*

### §3.28 Data Inside Shared Images?

- **Embed the profile in the image.** Easy to share and re-import; No server needed. *Stat:* No reliable statistic found. *Move:* Evidence that embedded data leaks in practice. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Keep images data-free.** Images get forwarded; Few rows identify a person. *Stat:* Rocher, Hendrickx and de Montjoye (2019): '99.98% of Americans would be correctly re-identified in any dataset using 15 demographic attributes'.; Kosinski, Stillwell and Graepel (2013), over 58,000 volunteers: Facebook Likes alone 'correctly discriminates between homosexual and heterosexual men in 88% of cases'. *Move:* Evidence that users understand embedded data. *Key results:* Rocher et al. (2019, *Nature Communications* 10) 'Estimating the success of re-identifications in incomplete datasets using generative models' doi:10.1038/s41467-019-10933-3; Kosinski et al. (2013, *Proceedings of the National Academy of Sciences* 110, 5802-5805) 'Private traits and attributes are predictable from digital records of human behavior' doi:10.1073/pnas.1218772110

### §3.29 Is Sexual Data Special?

- **Treat it as high-risk data.** Exposure can cause lasting harm; The law singles it out. *Stat:* Kosinski, Stillwell and Graepel (2013), over 58,000 volunteers: Facebook Likes alone 'correctly discriminates between homosexual and heterosexual men in 88% of cases'. *Move:* Evidence that extra safeguards change nothing. *Key results:* Regulation (EU) 2016/679 (GDPR) Art. 9(1) (text via legislation.gov.uk, fetched 2026-12-02): processing of 'data concerning a natural person's sex life or sexual orientation shall be prohibited', unless an Art. 9(2) exception such as explicit consent applies; GDPR Art. 25(2) (fetched 2026-12-02): controllers must ensure that 'by default, only personal data which are necessary for each specific purpose of the processing are processed'; Kosinski et al. (2013, *Proceedings of the National Academy of Sciences* 110, 5802-5805) 'Private traits and attributes are predictable from digital records of human behavior' doi:10.1073/pnas.1218772110

- **Ordinary data, the user's call.** Nothing is collected centrally; Adults decide what to share. *Stat:* No reliable statistic found. *Move:* Evidence that device-only data is exposed. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'No account. No cloud. Your data never leaves your device.'

### §3.30 Hide by Default When Sharing?

- **Hidden until chosen.** Defaults stick; Protects people who share in a hurry. *Stat:* Johnson and Goldstein (2003), organ-donor defaults: 'Default options can lead to striking differences in preferences'. *Move:* Evidence that hidden defaults spoil sharing. *Key results:* GDPR Art. 25(2) (fetched 2026-12-02): controllers must ensure that 'by default, only personal data which are necessary for each specific purpose of the processing are processed'; Johnson (2003, *Science* 302, 1338-1339) 'Do Defaults Save Lives?' doi:10.1126/science.1091721

- **Shown unless hidden.** Partial maps mislead; Users can hide what they want. *Stat:* No reliable statistic found. *Move:* Evidence that shown-by-default causes regret. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.31 Ask Users for Research Data?

- **Ask for research data.** Real data improves the map; Asking first respects consent. *Stat:* No reliable statistic found. *Move:* Evidence that research data is re-identified. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), 'What the gate counts': 'There is no opt-out, because there is nothing to opt out of'; 'The anonymous survey is separate, and it asks first'

- **Never collect it.** Anonymity is hard; Intimate data should stay home. *Stat:* Rocher, Hendrickx and de Montjoye (2019): '99.98% of Americans would be correctly re-identified in any dataset using 15 demographic attributes'. *Move:* Evidence that research collection harms anyone. *Key results:* Acquisti et al. (2015, *Science* 347, 509-514) 'Privacy and human behavior in the age of information' doi:10.1126/science.aaa1465; Rocher et al. (2019, *Nature Communications* 10) 'Estimating the success of re-identifications in incomplete datasets using generative models' doi:10.1038/s41467-019-10933-3

### §3.32 One-Tap Delete Everything?

- **One tap deletes everything.** Leaving must be as easy as joining; Someone may need to wipe fast. *Stat:* No reliable statistic found. *Move:* Evidence that instant wipes lose data people wanted. *Key results:* Apple, App Review Guidelines 5.1.1(v) (company rules, labelled): 'If your app doesn't include significant account-based features, let people use it without a login'; 'If your app supports account creation, you must also offer account deletion within the app'; GDPR Art. 7(3) (fetched 2026-12-02): 'It shall be as easy to withdraw as to give consent'

- **Keep a recovery step.** Accidents happen; Ratings take hours to rebuild. *Stat:* No reliable statistic found. *Move:* Evidence that recovery steps keep data too long. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.33 How Strong Should the Age Check Be?

- **A self-declared gate.** No ID collected; Keeps the app private. *Stat:* No reliable statistic found. *Move:* Evidence that self-declared gates keep children out. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'The vanilla maps are ungated' (the adult map opens behind a gate); Electronic Frontier Foundation (advocacy organisation claim; eff.org, fetched 2026-12-02): 'every age-verification system is, at its core, a surveillance system'

- **Highly effective age checks.** Children must be kept out; Self-declaration does not work. *Stat:* No reliable statistic found. *Move:* Evidence that strong checks push users to riskier sites. *Key results:* UK Online Safety Act 2023, s.81(3) (legislation.gov.uk, fetched 2026-12-02): age verification or estimation must be 'highly effective at correctly determining whether or not a particular user is a child'; Ofcom, 'Age checks to protect children online' (16 January 2025; read via fetch and saved, as for the Tech skin): 'methods including self-declaration of age and online payments which don't require a person to be 18 are not highly effective' [Revision: Ofcom guidance as of January 2025]

- **No gate at all.** Gates give false comfort; Words are not pornography. *Stat:* No reliable statistic found. *Move:* Evidence that open access harms minors. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.34 Adult Map in the Same App?

- **Same app, behind a gate.** One codebase is easier to keep; Adults move between maps. *Stat:* No reliable statistic found. *Move:* Evidence that a shared app exposes minors. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'The vanilla maps are ungated' (the adult map opens behind a gate)

- **A separate app or site.** Stores and schools can allow the general app; Less chance of stumbling in. *Stat:* No reliable statistic found. *Move:* Evidence that separation adds no protection. *Key results:* Apple, App Review Guidelines (company rules, labelled; fetched 2026-12-02) 1.1.4: apps may not contain 'Overtly sexual or pornographic material'

### §3.35 App Stores or the Open Web?

- **The open web only.** No store can remove the adult map; No store fees. *Stat:* No reliable statistic found. *Move:* Evidence that web-only apps fail to reach users. *Key results:* Kleppmann, Wiggins, van Hardenberg and McGranaghan, 'Local-first software' (Ink & Switch essay, 2019; fetched 2026-12-02): 'the cloud gives us collaboration, but old-fashioned apps give us ownership'; Raymond (1999) *The Cathedral and the Bazaar*

- **Ship through app stores.** Stores bring reach and trust; Store review adds a safety check. *Stat:* No reliable statistic found. *Move:* Evidence that store review harms small apps. *Key results:* Apple, App Review Guidelines (company rules, labelled; fetched 2026-12-02) 1.1.4: apps may not contain 'Overtly sexual or pornographic material'; Apple, App Review Guidelines 1.2 (company rules, labelled): 'Apps that enable users to create, generate, upload, share, or otherwise contribute content present particular challenges'

### §3.36 Flag Risky Practices?

- **Flag high-risk practices.** People need risk information; Flags prompt a safety talk. *Stat:* No reliable statistic found. *Move:* Evidence that flags deter safe practice. *Key results:* Scarleteen, 'Yes, No, Maybe So: A Sexual Inventory Stock List' (sex-education organisation; Tulane Campus Health PDF copy, fetched 2026-12-02): a self-inventory titled 'a sexual inventory stock list' with Yes, No and Maybe codes

- **Leave flags out.** Flags read as judgement; Adults know their risks. *Stat:* No reliable statistic found. *Move:* Evidence that unflagged maps lead to harm. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.37 Built-In Safety Check or Leave It to the People Involved?

- **Build in a safety check.** Consent should be informed and continued; Checklists catch what people forget. *Stat:* No reliable statistic found. *Move:* Evidence that built-in checks add little. *Key results:* SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; union document, search-index text of the PDF because sagaftra.org returned 403 to direct fetch, marked): a coordinator is 'an advocate, a liaison between actors and production'; the aim is that actors 'give their informed and continued consent'

- **Leave it to the people involved.** Experienced people manage their own scenes; Rigid checks get skipped or resented. *Stat:* No reliable statistic found. *Move:* Evidence that optional checks leave people exposed. *Key results:* Sean Bean, actor, on intimacy coordinators, as reported by Variety (8 August 2022) from a Times Magazine interview (reported speech; search-index text, marked): 'I think the natural way lovers behave would be ruined by someone bringing it right down to a technical exercise'

### §3.38 May AI Cross a Hard Limit in Fiction?

- **Never, even in fiction.** Writing can still hurt; Consistency builds trust. *Stat:* No reliable statistic found. *Move:* Evidence that fiction past limits causes harm. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): Scribe 'keeps anything marked as a Hard Limit' out of what it writes

- **Only if the user lifts it.** Fiction is a safe place to explore; Adults choose their reading. *Stat:* No reliable statistic found. *Move:* Evidence that fiction past limits is harmless. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): a 'Fantasy only' marker that 'stays distinct from a Hard Limit'; Scarleteen, 'Yes, No, Maybe So: A Sexual Inventory Stock List' (sex-education organisation; Tulane Campus Health PDF copy, fetched 2026-12-02): a self-inventory titled 'a sexual inventory stock list' with Yes, No and Maybe codes

### §3.39 How Should the App Be Funded?

- **Donations and patrons.** No paywall on intimacy; Patrons share the mission. *Stat:* Gneezy et al. (2010), field experiment with N = 113,047: pay-what-you-want combined with a charity share was 'substantially more profitable'. *Move:* Evidence that donations cannot sustain apps. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02): 'the site stays up because of patrons'; Gneezy et al. (2010, *Science* 329, 325-327) 'Shared Social Responsibility: A Field Experiment in Pay-What-You-Want Pricing and Charitable Giving' doi:10.1126/science.1186744

- **Freemium.** Funds steady work; Free core keeps reach. *Stat:* No reliable statistic found. *Move:* Evidence that freemium pushes dark patterns. *Key results:* Anderson (2009) *Free*

- **Pay once.** Clear deal; No incentive to harvest data. *Stat:* No reliable statistic found. *Move:* Evidence that paid apps lose users. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Advertising.** Free for everyone; Proven model. *Stat:* No reliable statistic found. *Move:* Evidence that ads in intimate apps harm users. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.40 Referral Codes in the Docs?

- **Fine if disclosed.** Small projects need income; Disclosure lets readers judge. *Stat:* No reliable statistic found. *Move:* Evidence that disclosed referrals mislead. *Key results:* US FTC Guides Concerning the Use of Endorsements and Testimonials, 16 CFR Part 255 (eCFR, fetched 2026-12-02): advertisers should ensure endorsers 'disclose unexpected material connections'

- **Keep docs free of referrals.** Referrals colour advice; Users trust neutral docs more. *Stat:* No reliable statistic found. *Move:* Evidence that referrals reduce trust. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.41 Open Source or All Rights Reserved?

- **Open source.** Privacy claims can be checked; Communities can keep it alive. *Stat:* No reliable statistic found. *Move:* Evidence that open source costs makers their living. *Key results:* Open Source Initiative, The Open Source Definition (organisation text; opensource.org, fetched 2026-12-02): 'Open source doesn't just mean access to the source code'; 'The license must not restrict anyone from making use of the program in a specific field of endeavor'; Lerner (2002, *The Journal of Industrial Economics* 50, 197-234) 'Some Simple Economics of Open Source' doi:10.1111/1467-6451.00174; Raymond (1999) *The Cathedral and the Bazaar*

- **Source-available.** Lets people audit; Protects the maker's income. *Stat:* No reliable statistic found. *Move:* Evidence that source-available code is audited. *Key results:* Eghbal (now Asparouhova) (2020) *Working in Public*

- **All rights reserved.** Stops low-quality forks; Keeps the work's integrity. *Stat:* No reliable statistic found. *Move:* Evidence that closed code hides harm. *Key results:* FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02), footer: 'All rights reserved'

### §3.42 Community-Made Skins?

- **Open to community skins.** More subjects than one maker can cover; Communities know their own subjects. *Stat:* Matias (2019), randomised in a 13-million-subscriber forum: posting rules 'increased newcomer rule compliance by >8 percentage points and increased the participation rate of newcomers in discussions by 70% on average'. *Move:* Evidence that community skins lower quality. *Key results:* Creative Commons, Attribution-ShareAlike 4.0 deed (organisation text; fetched 2026-12-02): 'If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original'; Contributor Covenant 2.1 (community code of conduct; fetched 2026-12-02): members 'pledge to make participation in our community a harassment-free experience for everyone'; Matias (2019, *Proceedings of the National Academy of Sciences* 116, 9785-9789) 'Preventing harassment and increasing group participation through social norms in 2,190 online science discussions' doi:10.1073/pnas.1813486116

- **Curated by the maker only.** Quality and tone stay consistent; Adult content needs care. *Stat:* No reliable statistic found. *Move:* Evidence that curation slows growth. *Key results:* Apple, App Review Guidelines 1.2 (company rules, labelled): 'Apps that enable users to create, generate, upload, share, or otherwise contribute content present particular challenges'

### §3.43 Many Maps or One Universal Map?

- **Many separate maps.** Each subject needs its own questions; Users pick what interests them. *Stat:* Iyengar and Lepper (2000): people were more likely to buy or act 'when offered a limited array of 6 choices rather than a more extensive array of 24 or 30 choices'. *Move:* Evidence that many maps confuse users. *Key results:* Iyengar (2000, *Journal of Personality and Social Psychology* 79, 995-1006) 'When choice is demotivating: Can one desire too much of a good thing?' doi:10.1037/0022-3514.79.6.995

- **One universal map.** Connections across subjects; Fewer choices to make. *Stat:* Scheibehenne, Greifeneder and Todd (2010), meta-analysis of 63 conditions (N = 5,036): 'we found a mean effect size of virtually zero but considerable variance between studies'. *Move:* Evidence that a universal map is too shallow. *Key results:* Scheibehenne et al. (2010, *Journal of Consumer Research* 37, 409-425) 'Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload' doi:10.1086/651235

### §3.44 Growth or Depth?

- **Grow the user count.** Comparison needs other users; Growth funds the work. *Stat:* No reliable statistic found. *Move:* Evidence that growth hurts current users. *Key results:* Ries (2011) *The Lean Startup*; Eyal (2014) *Hooked*

- **Deepen it for current users.** Loyal users sustain small projects; Growth tactics can become manipulative. *Stat:* No reliable statistic found. *Move:* Evidence that depth alone keeps a project alive. *Key results:* Gray et al. (2018, *Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems*, 1-14) 'The Dark (Patterns) Side of UX Design' doi:10.1145/3173574.3174108

### §3.45 How Far for Accessibility?

- **Aim beyond AA.** Touch apps need large targets; Most sites already fail. *Stat:* WebAIM, The WebAIM Million (2026 report; organisation claim, fetched 2026-12-02): '95.9% of home pages had detected WCAG 2 failures' [Revision: WebAIM Million 2026; re-check each annual report] *Move:* Evidence that AAA targets crowd the screen. *Key results:* W3C, WCAG 2.2 (W3C Recommendation; w3.org/TR/WCAG22, fetched 2026-12-02), SC 2.5.5 Target Size (Enhanced), Level AAA: 'The size of the target for pointer inputs is at least 44 by 44 CSS pixels'; WebAIM, The WebAIM Million (2026 report; organisation claim, fetched 2026-12-02): '95.9% of home pages had detected WCAG 2 failures' [Revision: WebAIM Million 2026; re-check each annual report]

- **AA is enough.** AA is the widely required level; AAA everywhere can limit design. *Stat:* No reliable statistic found. *Move:* Evidence that AA leaves users out. *Key results:* W3C, WCAG 2.2 (fetched 2026-12-02), SC 2.5.8 Target Size (Minimum), Level AA: 'The size of the target for pointer inputs is at least 24 by 24 CSS pixels'; W3C, WCAG 2.2 (fetched 2026-12-02), SC 1.4.3 Contrast (Minimum), Level AA: text needs 'a contrast ratio of at least 4.5:1'

### §3.46 Translate Early or English First?

- **Translate early.** Intimacy is felt in one's first language; Adapted interfaces work better. *Stat:* Reinecke and Bernstein (2011): 'users were 22% faster using the culturally adapted interface'. *Move:* Evidence that early translation wastes effort. *Key results:* Reinecke (2011, *ACM Transactions on Computer-Human Interaction* 18, 1-29) 'Improving performance, perceived usability, and aesthetics with culturally adaptive user interfaces' doi:10.1145/1970378.1970382

- **English first.** Topics still change; Bad translations of intimate words harm trust. *Stat:* No reliable statistic found. *Move:* Evidence that English-first loses most users. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.


## §4 Archetype research

### The EU Data-Protection Authority Official (`flx-eu-data-protection-official`)
Institutional archetype. Works for a national data-protection authority applying the GDPR; quotes the Regulation's own words. Why: Holds that imported data should be portable, anonymous counting still needs an opt-out, and sexual data is a special category (§3.12, 3.27, 3.29). Receptive to: Receptive to device-only storage. Closed to: Closed to telemetry without a choice. Emblem: `flx-eu-data-protection-official.svg`.

### The W3C Accessibility Guidelines Editor (`flx-w3c-accessibility-editor`)
Institutional archetype. Helps edit the Web Content Accessibility Guidelines; quotes WCAG 2.2 as published. Why: Central on no topic; AA is the common baseline, with AAA where it fits. Receptive to: Receptive to larger touch targets. Closed to: Closed to accessibility as an afterthought. Emblem: `flx-w3c-accessibility-editor.svg`.

### The UK Online-Safety Regulator Official (`flx-uk-online-safety-official`)
Institutional archetype. Works for the UK online-safety regulator under the Online Safety Act 2023. Why: Holds that adult content needs highly effective age checks (§3.33). Receptive to: Receptive to privacy-preserving age estimation. Closed to: Closed to tick-box gates. Emblem: `flx-uk-online-safety-official.svg`.

### The App-Store Review Officer (`flx-app-store-review-officer`)
Institutional archetype. Reviews apps against a major store's published guidelines (company rules, labelled). Why: Holds that users must be able to delete everything from inside the app (§3.32). Receptive to: Receptive to apps that work without a login. Closed to: Closed to overtly sexual material in the store. Emblem: `flx-app-store-review-officer.svg`.

### The US Consumer-Protection Official (`flx-us-consumer-protection-official`)
Institutional archetype. Works on endorsement and advertising rules at a US consumer-protection agency. Why: Holds that referral links are acceptable only when the material connection is disclosed (§3.40). Receptive to: Receptive to clear labels. Closed to: Closed to hidden incentives. Emblem: `flx-us-consumer-protection-official.svg`.

### The Open-Source Licence Steward (`flx-open-source-licence-steward`)
Institutional archetype. Reviews licences against the Open Source Definition for an open-source standards body (organisation claims labelled). Why: Holds that privacy software should be open source (§3.41). Receptive to: Receptive to community-made content. Closed to: Closed to field-of-use restrictions. Emblem: `flx-open-source-licence-steward.svg`.

### The Screen-Union Intimacy Standards Officer (`flx-screen-union-intimacy-standards-officer`)
Institutional archetype. Works on a performers' union's standards for intimacy coordinators (union documents quoted). Why: Holds that the more cautious person sets the pace, people negotiate scenes themselves, and hard limits hold even in fiction (§3.18, 3.24, 3.38). Receptive to: Receptive to structured safety checks. Closed to: Closed to scripts that pressure. Emblem: `flx-screen-union-intimacy-standards-officer.svg`.

### The First-Time User (`flx-first-time-user`)
Arrives curious, with twenty minutes and no partner yet. Why: Holds that power tools should unlock as data grows (§3.3). Receptive to: Receptive to hosted AI. Closed to: Closed to long questionnaires. Emblem: `flx-first-time-user.svg`.

### The Power User (`flx-power-user`)
Has rated every topic on several maps and lives in the Layout Editor. Why: Central on no topic; depth matters more than growth. Receptive to: Receptive to fine sliders and imports. Closed to: Closed to hidden menus. Emblem: `flx-power-user.svg`.

### The Experienced Scene Player (`flx-experienced-scene-player`)
Has negotiated scenes for years in kink communities; positions follow published community accounts. Why: Holds that complementary roles matter and safety should be left to the people involved (§3.16, 3.37). Receptive to: Receptive to fantasy past real limits. Closed to: Closed to apps that police play. Emblem: `flx-experienced-scene-player.svg`.

### The Sex Educator (`flx-sex-educator`)
Teaches consent and sexual health; uses yes/no/maybe inventories. Why: Holds that hard limits must be absolute blocks, communities teach safety, and sensitive parts should be hidden by default when sharing (§3.13, 3.19, 3.30). Receptive to: Receptive to warm wording and risk flags. Closed to: Closed to judgemental language. Emblem: `flx-sex-educator.svg`.

### The Privacy Advocate (`flx-privacy-advocate`)
Campaigns for digital privacy and against age-verification mandates (advocacy claims labelled). Why: Holds that no account is needed, data stays on the device, and images should carry no hidden data (§3.6, 3.26, 3.28). Receptive to: Receptive to open source. Closed to: Closed to telemetry and ads. Emblem: `flx-privacy-advocate.svg`.

### The Growth Marketer (`flx-growth-marketer`)
Runs acquisition and retention for consumer apps. Why: Holds that milestones should be celebrated (§3.5). Receptive to: Receptive to named types and scores. Closed to: Closed to friction at sign-up. Emblem: `flx-growth-marketer.svg`.

### The Investor (`flx-investor`)
Funds early-stage consumer software. Why: Holds that the next effort should go into growth (§3.44). Receptive to: Receptive to freemium. Closed to: Closed to all-free with no revenue. Emblem: `flx-investor.svg`.

### The UX Researcher (`flx-ux-researcher`)
Runs usability tests on onboarding flows. Why: Holds that new users should start in the list (§3.1). Receptive to: Receptive to progressive disclosure. Closed to: Closed to untested assumptions. Emblem: `flx-ux-researcher.svg`.

### The Accessibility Lead (`flx-accessibility-lead`)
Leads accessibility for a mobile product team. Why: Holds that the app should aim beyond AA (§3.45). Receptive to: Receptive to labelled steps. Closed to: Closed to tiny controls. Emblem: `flx-accessibility-lead.svg`.

### The Localisation Lead (`flx-localisation-lead`)
Manages translation and cultural adaptation for apps. Why: Holds that translation should come early (§3.46). Receptive to: Receptive to adapted interfaces. Closed to: Closed to English-only roadmaps. Emblem: `flx-localisation-lead.svg`.

### The Solo Developer-Author (`flx-solo-developer-author`)
Builds and maintains a small app alone, with AI coding tools; a type, not a person. Why: Holds that conviction and openness belong apart, users bring their own AI key, and many maps beat one (§3.8, 3.21, 3.43). Receptive to: Receptive to AI-built code that is tested. Closed to: Closed to required accounts. Emblem: `flx-solo-developer-author.svg`.

### The AI-Fiction Enthusiast (`flx-ai-fiction-enthusiast`)
Uses AI to write personalised fiction from their own ratings. Why: Holds that AI writing should be core and explicitness high by default (§3.20, 3.22). Receptive to: Receptive to AI-drafted negotiations. Closed to: Closed to labels on private text. Emblem: `flx-ai-fiction-enthusiast.svg`.

### The Human-Writing Purist (`flx-human-writing-purist`)
Writer who distrusts AI-generated intimacy. Why: Holds that every AI output should be labelled (§3.23). Receptive to: Receptive to plain design. Closed to: Closed to AI at the core. Emblem: `flx-human-writing-purist.svg`.

### The Personality Psychologist (`flx-personality-psychologist`)
Studies personality measurement and its misuse. Why: Holds that early questions should spread across the map, results should be dimensions, and wording should be plain (§3.4, 3.10, 3.11). Receptive to: Receptive to research data. Closed to: Closed to type labels and scores. Emblem: `flx-personality-psychologist.svg`.

### The Survey Methodologist (`flx-survey-methodologist`)
Designs web questionnaires and studies response quality. Why: Holds that first passes should be short, scales should use labelled steps, and users may be asked for research data (§3.2, 3.7, 3.31). Receptive to: Receptive to randomised order. Closed to: Closed to sliders without evidence. Emblem: `flx-survey-methodologist.svg`.

### The Couples Therapist (`flx-couples-therapist`)
Works with couples on desire and communication. Why: Holds that each person should stay visible in a group and risky practices should be flagged (§3.17, 3.36). Receptive to: Receptive to full comparisons. Closed to: Closed to compatibility scores. Emblem: `flx-couples-therapist.svg`.

### The Community Moderator (`flx-community-moderator`)
Moderates large online communities about sex and relationships. Why: Central on no topic; community links and risk flags help. Receptive to: Receptive to curated community skins. Closed to: Closed to unmoderated content. Emblem: `flx-community-moderator.svg`.

### The Community Skin Author (`flx-community-skin-author`)
Wants to build a topic map for their own subject. Why: Holds that questions can have three or four sides and community skins should be open (§3.9, 3.42). Receptive to: Receptive to open licences. Closed to: Closed to one-maker control. Emblem: `flx-community-skin-author.svg`.

### The Patron Supporter (`flx-patron-supporter`)
Pays monthly to keep a small free project online. Why: Holds that the app should be funded by patrons (§3.39). Receptive to: Receptive to depth over growth. Closed to: Closed to ads. Emblem: `flx-patron-supporter.svg`.

### The Security Engineer (`flx-security-engineer`)
Audits privacy-sensitive apps. Why: Holds that matching should reveal only overlaps and AI-built apps need a human-understood core (§3.14, 3.25). Receptive to: Receptive to open source. Closed to: Closed to unexamined anonymity claims. Emblem: `flx-security-engineer.svg`.

### The Child-Safety Campaigner (`flx-child-safety-campaigner`)
Campaigns to keep children away from adult content online. Why: Holds that the adult map belongs in a separate app and needs real age checks (§3.33, 3.34). Receptive to: Receptive to low explicitness defaults. Closed to: Closed to self-declared gates. Emblem: `flx-child-safety-campaigner.svg`.

### The Dating-App Product Manager (`flx-dating-app-product-manager`)
Builds matching features for a dating product. Why: Holds that pairs should get a compatibility score (§3.15). Receptive to: Receptive to blind matching. Closed to: Closed to maps with no summary. Emblem: `flx-dating-app-product-manager.svg`.

### The Free-Expression Advocate (`flx-free-expression-advocate`)
Argues against gatekeeping lawful adult expression (advocacy claims labelled). Why: Holds that the app should stay on the open web (§3.35). Receptive to: Receptive to no gate at all for text. Closed to: Closed to store censorship. Emblem: `flx-free-expression-advocate.svg`.



## §5 Gap analysis

**Unheld poles.** None: every pole has at least one archetype at 56 or more.

**Carry-over from Sex.** Sex's unheld *Leave it to the cast* (intimacy coordinators) is carried as *Leave it to the people involved* on whether the app should build in a structured safety check for a planned scene (§3.37). It is held at 86 by The Experienced Scene Player and backed by the only published wording found against required coordinators: an actor's reported interview remarks (Variety, 2022), marked as reported speech. The Screen-Union Intimacy Standards Officer holds the other pole at 78, quoting SAG-AFTRA's standards. The carry fits only by analogy: an app is not a film set, and the topic says so.

**Null topics.** None: every topic has at least one 80+ holder. Two topics have two 80+ holders (§3.33 age checks: the Online-Safety Regulator Official at 90 and the Child-Safety Campaigner at 80, on the same pole).

**Central-holder spread.** 46 topics, 30 archetypes: 7 archetypes hold 80+ on 3 topics (The EU Data-Protection Authority Official, The Survey Methodologist, The Personality Psychologist, The Privacy Advocate, The Solo Developer-Author, The Sex Educator, The Screen-Union Intimacy Standards Officer), 6 on 2, 14 on 1, and 3 on none (The W3C Accessibility Guidelines Editor, The Power User, The Community Moderator; each holds poles at 60–78). The cap of 3 holds.

**Thin evidence, counted.** 77 of 102 poles carry "No reliable statistic found." and 26 carry the "no published key text" marker. Product decisions are mostly argued in design writing, rules and practice, not measured; where a figure exists it comes from one study's own setup (questionnaire length, sliders, speed-dating prediction, similarity, AI-written profiles, defaults, AI-assisted code, re-identification, prediction from Likes, dark patterns, pay-what-you-want, posted rules, cultural adaptation, choice overload), and §3 says so. No study was found on any of this app's own features, and no figure about the app (users, visits, survey responses) was used: the docs give none and the anonymous count is not public. Poles without a key text: start on the map; ask everything up front; separate conviction and openness; allow three or four poles; warm, affirming wording; a strong negative rating; full side-by-side; give a match score; match complements; merge into one group profile; keep each person visible; the average; stay self-contained; an optional add-on; a hosted service; a high default; let AI draft the negotiation; embed the profile in the image; shown unless hidden; keep a recovery step; no gate at all; leave flags out; pay once; advertising; keep docs free of referrals; English first. Several are common practice (hosted AI, cloud recovery, advertising); the gap is in citable texts that argue for them, not in holders.

**Sensitive topics and multi-side quotes.** Ten topics are flagged sensitive: how a hard limit works (§3.13), whose limit governs a pair (§3.18), explicitness default (§3.22), AI-drafted negotiations (§3.24), sexual data (§3.29), age checks (§3.33), a separate adult app (§3.34), risk flags (§3.36), the built-in safety check (§3.37) and hard limits in fiction (§3.38). Both sides are quoted in their own words on sexual data (GDPR Art. 9 against the app's own 'Your data never leaves your device'), age checks (Online Safety Act and Ofcom against the EFF and the app's gate), a separate adult app (Apple 1.1.4 against the app's docs), the safety check (SAG-AFTRA against a reported actor's remarks) and hard limits in fiction (the app's own Hard Limit rule against its 'Fantasy only' marker and the Scarleteen inventory). On the other five, one side has no published wording that this run could find (a strong negative rating instead of a block; averaging comfort levels; a high explicitness default; AI-drafted negotiation; leaving risk flags out); those poles are stated from public argument, marked, and held by named archetypes. The map takes no side on any of them, and health or safety questions are mapped, not advised on.

**Not fully blind: exposures, recorded plainly.** Flex was built last under the owner's order (2026-12-02 05:06 CST): everything readable except the Flex skin files. (1) *App docs.* The quick start, glossary and FAQ were read in full and most of the guide (first run, ladder, list view, comparison, Blind Comparison, stacks, Circle Minus, Scene Setter, Heat, Scribe 5.0, Scene Sentinel, sharing, gate counting, credits). The topic list was chosen largely by asking, for each documented feature, whether it is the right choice; so the map's coverage follows the docs, and features the docs do not mention are under-covered. (2) *Commit-subject incident* (INDEPENDENT-AUDIT 117–119): a plain git log showed an owner commit subject revealing that production Flex uses the prefix 'xfl' and has a topic (number 8) explaining Circle Minus, with 'disagreement' replacing 'feud' in its question, hovertip and two pole texts. This skin uses 'flx' and has no Circle Minus or Indaba topic; leaving that topic out was a deliberate choice to avoid echoing exposed content, and is a known gap (how the app should present disagreement between profiles). (3) *Other skins.* The 24 skins built in this run were readable; only Sex §3.12 and §5 were read, to carry the unheld pole. (4) *Sexcapades content in the docs.* The docs mention Sexcapades's size (~400 topics, 18 categories, 44 subcategories), its hanky-code colours, its Hard Limit, Not Interested, Fantasy only and Already Tried markers, and archetype examples; these shaped §3.13 and §3.38 (hard limits) and are recorded here. Not opened: any production Flex skin JSON, its samples or bibliography, any earlier independent Flex reconstruction, and the commission text itself, which this worker could not read (the attachments folder was empty); no repo-wide search or grep was run. Residual risk: if production Flex also asks about documented features, overlap is likely and would come from the shared docs, not from the skin.

**Left out.** How the app should present disagreement (Circle Minus / Indaba view; see above); Scene Sentinel and the GibberLink watch link (too thinly documented to frame fairly); hanky-code colours; Layout Editor detail; stacks across time (palimpsest); QR and sync-card formats; the app's TTS voices; notifications; monetising data (no holder found who would defend it for an intimacy app).

**Method limits.** No user research, analytics or app-store data on Flexcapades itself; positions about the app are argued from general product, privacy and survey research and from rules that apply to apps like it. sagaftra.org, Variety and Ofcom pages were read from search-index text or earlier saved fetches, as marked; Apple's guidelines and the app docs are as fetched or read on 2 December 2026 [Revision: re-check the App Review Guidelines and the app docs, both change often].



## §6 Sources

**Laws and regulators (fetched 2026-12-02).** Regulation (EU) 2016/679 (GDPR) Arts. 7(3), 9(1), 20(1), 25(2), text via legislation.gov.uk; Directive 2002/58/EC Art. 5(3) as amended 2009 (legislation.gov.uk); UK Online Safety Act 2023 s.81(3) (legislation.gov.uk); Ofcom, 'Age checks to protect children online' (16 January 2025; saved passage from the Tech skin's fetch); EU AI Act Art. 50(2) (unofficial consolidated text, artificialintelligenceact.eu, labelled); US FTC Endorsement Guides, 16 CFR Part 255 (eCFR).

**Standards and community texts (fetched).** W3C, WCAG 2.2 (SC 1.4.3, 2.5.5, 2.5.8); Open Source Initiative, The Open Source Definition; Creative Commons BY-SA 4.0 deed; Contributor Covenant 2.1.

**Union, company and organisation claims (labelled).** SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; search-index text of the PDF, the site returned 403); Apple, App Review Guidelines 1.1.4, 1.2, 5.1.1(v) (company rules); Electronic Frontier Foundation, 'Age Verification Systems Are Surveillance Systems' (advocacy); Scarleteen, 'Yes, No, Maybe So' inventory (Tulane Campus Health PDF copy); WebAIM Million 2026; Nielsen Norman Group, 'Progressive Disclosure' and '10 Usability Heuristics' (company articles); Ink & Switch, 'Local-first software' (essay).

**The app's own docs (labelled as the app's claims).** FlexCapades hosted quick start, glossary, FAQ and guide (local copies at FlexCapades HEAD 9ef60f9): 'No account. No cloud.'; 'There is no opt-out'; 'The map is what you earn'; progressive unlocking; popularity order; Blind Comparison; own API keys; 'vibe coded over 52 days'; ungated vanilla maps; Hard Limit and Fantasy only markers; patrons; 'All rights reserved'.

**Reported speech (marked).** Sean Bean on intimacy coordinators, Variety, 8 August 2022 (from The Times Magazine), search-index text.

**Research works.** Registry of 40 works: 30 articles verified on Crossref (29) or DataCite (Becker et al. 2025, arXiv:2507.09089), abstracts read via OpenAlex where available; 10 books verified on Open Library (9 by script, 1 by hand: Eghbal 2020, listed under her later name Asparouhova). Articles: Galesic and Bosnjak 2009; Krosnick 1991; Preston and Colman 2000; Funke et al. 2011; Couper et al. 2006; Pittenger 1993; Forer 1949; Hamari et al. 2014; Joel et al. 2017; Finkel et al. 2012; Montoya et al. 2008; Rosenfeld et al. 2019; Freedman et al. 2004; Jakesch et al. 2019; Hancock et al. 2020; Johnson and Goldstein 2003; Perry et al. 2023; Becker et al. 2025; Kleppmann et al. 2019; Rocher et al. 2019; Kosinski et al. 2013; Acquisti et al. 2015; Mathur et al. 2019; Gneezy et al. 2010; Lerner and Tirole 2002; Matias 2019; Reinecke and Bernstein 2011; Iyengar and Lepper 2000; Scheibehenne et al. 2010; Gray et al. 2018. Books: Nielsen, Krug, Ries, Eyal, Zuboff, Raymond, Eghbal, Thaler and Sunstein, Schwartz, Anderson. Five articles (Preston and Colman, Forer, Finkel et al., Freedman et al., and Funke et al. at first) had no OpenAlex abstract under the registry DOI; Funke's DOI was corrected via Crossref search (10.1177/0894439310376896) and its abstract then read; the other four are cited for what their titles and verified metadata state, and no figure is taken from them.

**Spot-checks.** Every single-quoted span in the citations and statistics (58 texts, 69 spans) was string-checked against the fetched or saved texts by flex-work/quotecheck.py: 0 misses. Hand checks: WCAG 2.5.5 '44 by 44' and 2.5.8 '24 by 24'; GDPR Art. 9(1) 'sex life or sexual orientation'; Online Safety Act s.81(3) 'highly effective'; the Ofcom self-declaration line; the METR '19%' figure on DataCite; Rocher '99.98%'.
