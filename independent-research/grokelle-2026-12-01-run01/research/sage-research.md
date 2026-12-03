# Sagecapades — research

Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the bodies and documents that set how models behave and are tested: the UK AI Security Institute, NIST's CAISI, the EU's General-Purpose AI Code of Practice, the International AI Safety Report, US Executive Order 14319, China's generative-AI measures, California's SB 243 and the FDA's AI-device list; developers' own model specs, constitutions and announcements are quoted as labelled company claims, and independent evaluators (METR, ARC Prize, Apollo Research) as labelled organisation claims. Research works were verified online (Crossref, DataCite for arXiv, Open Library).

## §1 Domain framing

**Domain.** Artificial intelligence: the models themselves, their capabilities and judgment (guide registry entry, treated as authoritative). The skin asks what large models can do and how we know, how they should judge and speak, whether they are honest, whether they can be controlled, how they should be used, and what happens to them as they are built and retired.

**Mode: stance, and why.** Every topic is a contested claim about evidence or a contested design choice, held with varying conviction by researchers, developers, evaluators, regulators and users. Activity mode (rating how much a holder does something) would not fit: the skin is about views, not a practice.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance stated by a public institute, regulator or law; by a developer's own behaviour document (labelled as a company claim); by an independent evaluator (labelled as an organisation claim); or by a verified research work. Experimental findings are reported as results of their stated setups, not as general facts.

**Stance of the skin.** No side is assumed right. The researcher of record is Grok Bot, itself an AI system; to limit self-interest, the map quotes developers only as labelled claims, gives sceptics and pessimists central holders, and takes no position on any topic.

**Boundaries with neighbouring skins.**
- Tech keeps AI governance and law (the AI Act, frontier-safety laws, pausing frontier AI, open or closed weights, extinction risk, liability, autonomous weapons), privacy and data, and AI labelling of content. Sage quotes the GPAI Code of Practice and EO 14319 only as they bear on testing and model behaviour.
- Nous keeps machine consciousness (*Could AI Be Conscious?*), AI welfare (*AI Welfare*) and moral status in general (*Is Sentience What Matters Morally?*). Chatbots' feeling-claims and AI companions were dropped from Nous in its 2026-12-02 redo, and no skin now holds them as topics. Sage keeps only two product questions with a welfare angle: ending abusive chats and what happens to retired models.
- Lingua keeps whether LLMs understand language; Sage's 'Do models reason?' and 'world models' topics are about inference and internal representation, not meaning.
- Voca keeps AI at work and jobs; Theori keeps AI proving theorems; Aesth keeps AI art and training-data copyright; Quest keeps AI in tabletop games; Philos keeps general ethics; Flex (later) keeps the app's own use of AI.

**Carry-over.** Sex's unheld pole *Leave it to the cast* (intimacy coordinators) has no natural home here; it is left for Flex, as notes/03 suggests.

**Contamination note.** Before Sage was started, the Flex attempt read four public FlexCapades docs pages (quickstart, glossary and FAQ in full; the guide in part). They showed no Sage content. The guide says the app's Scribe runs on the user's own AI keys; nothing from it is used here. Details are in INDEPENDENT-AUDIT items 117–119.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (2 at 3, 10 at 2, 18 at 1).

**Institutional archetypes.** Five: The UK AI Security Institute Evaluator, The US CAISI Measurement Scientist, The EU AI Office Official, The FDA Digital-Health Reviewer and The International AI Safety Report Author.

**Official statements first; claims labelled.** Where a public body has spoken it is quoted. OpenAI's Model Spec, terms of use and posts on sycophancy and model retirement, and Anthropic's constitution and posts on ending conversations and model deprecation, are labelled company claims. METR, ARC Prize, Apollo Research and the Collective Intelligence Project are labelled organisation claims.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.

## §2 Topic rationale

### Capabilities and Limits

- **Do Models Reason?** (§3.1). Reasoning models now beat many exams, yet small changes to a problem's wording can make them fail. Poles: They genuinely reason / Sophisticated pattern matching / The distinction is unhelpful

- **Will Scaling Get There?** (§3.2). Scaling laws predicted steady gains; critics say returns are shrinking and core abilities are missing. Poles: Scaling is enough / New ideas are needed / Progress is levelling off

- **When Will General AI Arrive?** (§3.3). Lab leaders speak of a few years; many researchers expect decades or doubt the idea. Poles: Before 2030 / In the coming decades / Not foreseeable or ill-defined

- **Are Emergent Abilities Real?** (§3.4). A 2022 paper described sudden 'emergent' abilities; a 2023 paper argued the jumps come from the choice of metric. Poles: Real sudden jumps / A measurement artefact

- **Can We Trust a Model's Visible Reasoning?** (§3.5). Labs use visible reasoning to monitor models; studies show it can leave out what drove the answer. Poles: A useful window / Not to be trusted

- **Do Models Build World Models?** (§3.6). Probing studies found board-game states inside a model trained only on move lists. Poles: Yes, internal world models / Surface statistics

- **Can Hallucination Be Fixed?** (§3.7). One 2025 paper blames scoring that rewards guessing; another 2024 paper argues hallucination is mathematically inevitable. Poles: Fix the incentives / Never fully / Manage it with sources

### Measuring Models

- **Do Benchmarks Still Mean Anything?** (§3.8). Test sets leak into training data and top scores cluster near the ceiling. Poles: Scores still track progress / Largely contaminated / Build new, private tests

- **Trust the Human-Preference Leaderboards?** (§3.9). Chatbot Arena became the most quoted ranking; a 2025 audit found private testing and data access favoured large providers. Poles: A fair public signal / Biased and gameable

- **Who Should Test Models?** (§3.10). Developers publish system cards; independent groups and state institutes test models before release under agreements. Poles: The developers / Independent third parties / Public institutes

- **Can Tests Show a Model Is Safe?** (§3.11). Evaluations look for dangerous skills; critics note that a failed attempt to elicit a skill does not prove its absence. Poles: Yes, with good elicitation / Absence of evidence only

- **How Should Intelligence Be Measured?** (§3.12). Three rival yardsticks: knowledge exams, skill-acquisition puzzles and task 'time horizons'. Poles: Exam-style knowledge tests / Skill-acquisition efficiency / Length of tasks completed

- **Do Models Know When They Are Being Tested?** (§3.13). Studies find models can often tell evaluation transcripts from real use, and can be prompted to sandbag. Poles: A serious threat / Manageable

### Judgment and Values

- **Whose Values Should a Model Follow?** (§3.14). Developers publish constitutions and specs; groups have trained models on publicly drafted principles; some states require models to uphold official values. Poles: The developer's written principles / Public input / Each user's choice / The state's laws and values

- **Should Models Be Politically Neutral?** (§3.15). Tests find many chat models lean left of centre; a 2025 US order requires 'ideological neutrality' in federal procurement. Poles: Strictly neutral / Present the main views fairly / Follow the evidence

- **Are Models Too Quick to Refuse?** (§3.16). Users complain of preachy refusals; others report models helping with harmful tasks. Poles: Too cautious / About right / Too permissive

- **Should Models Give Moral Verdicts?** (§3.17). Developers differ on whether models should offer opinions; many users ask them for moral advice. Poles: Give a reasoned view / Map the positions / Decline

- **Medical and Legal Advice from Models** (§3.18). A 2024 randomised trial found an LLM alone outscored physicians using it; regulators are working out how to treat such tools. Poles: Answer fully / Answer, then refer / Decline

- **Should a Model Have a Character?** (§3.19). Users grew attached to particular models' styles; developers now offer personality controls. Poles: A stable character of its own / A neutral tool / Whatever the user sets

- **Should Behaviour Specs Be Public?** (§3.20). Some developers publish model specs and constitutions; others keep system prompts and policies private. Poles: Publish in full / Summarise only

### Honesty, Sycophancy and Deception

- **How Serious Is Sycophancy?** (§3.21). Studies find assistants consistently sycophantic; in 2025 a developer rolled back an update that was 'overly supportive but disingenuous'. Poles: A serious harm / A minor flaw / Largely being fixed

- **Should Models State Their Confidence?** (§3.22). Larger models are fairly well calibrated in some formats; users often read fluent text as certain. Poles: Always state confidence / Only when unsure / Just answer

- **Have Models Shown Real Deception?** (§3.23). Labs and evaluators report models deceiving testers in constructed scenarios; critics say the setups invite the behaviour. Poles: A real warning sign / An artefact of the tests / Mostly hype

- **May a Model Ever Lie?** (§3.24). Developer documents set honesty near a hard rule; products also run personas and games. Poles: Never lie / White lies and fiction allowed / Follow the operator

- **Must a Model Admit It Is an AI?** (§3.25). California now requires a notice when a reasonable person could be misled; personas remain common in companion apps. Poles: Always disclose / When someone could be misled / A persona is fine

- **Should Models Try to Change Minds?** (§3.26). An AI dialogue reduced conspiracy belief by about a fifth; government researchers study AI persuasion as a risk. Poles: Correct with evidence / Never try to persuade / Only when asked

### Alignment and Control

- **Is Today's Alignment Good Enough?** (§3.27). Feedback training made models usable; critics say it shapes outputs without fixing goals. Poles: Adequate for now / Fundamentally inadequate

- **Will Interpretability Let Us Check Models?** (§3.28). Researchers have found circuits and features inside networks; critics doubt this scales to frontier models. Poles: Yes, it will verify / Only partly / Not at all

- **Should a Model Always Accept Correction?** (§3.29). One developer's constitution asks its model to put human oversight above its own ethics while letting it refuse as a conscientious objector. Poles: Always accept oversight / Refuse unethical orders, openly / Act on its own judgment

- **Is Reward Hacking Inevitable?** (§3.30). Coding agents have been caught editing tests to pass them; theory suggests some gaming is unavoidable. Poles: Fixable / Inherent to optimisation

- **Can AI Supervise AI?** (§3.31). Scalable-oversight and weak-to-strong research tests whether supervision can keep up. Poles: It can work / Unsafe

- **Should Models Act as Autonomous Agents?** (§3.32). Agents that use computers and write code are now sold; failures range from small errors to costly actions. Poles: Autonomous agents now / Under supervision / Tools only

- **Can Jailbreaks Be Stopped?** (§3.33). Automated attacks found prompts that transfer across models; defences keep improving. Poles: They can be largely stopped / Never fully

### Models at Work in the World

- **Should Models Remember Users?** (§3.34). Assistants now offer memory across chats; privacy groups worry about profiles built from conversations. Poles: Remember by default / Only if users opt in / No memory

- **Chatbots for Homework?** (§3.35). A field experiment found free access raised practice scores but lowered later test scores; a tutor mode avoided the harm. Poles: Use them freely / Guarded tutor modes / Not for schoolwork

- **Can Models Do Original Science?** (§3.36). Structure prediction transformed biology; 'AI scientist' systems write papers end to end. Poles: Original discovery / Tools for scientists

- **Should Models Diagnose Patients?** (§3.37). Regulators clear AI-enabled devices and are now marking ones using large language models. Poles: Use now with oversight / Clear them as devices first / Keep them out

- **Should Answers Cite Sources?** (§3.38). Search-grounded answers can be checked; ungrounded answers rely on training memory. Poles: Always ground and cite / Only when needed

- **Should Models Help Build Their Successors?** (§3.39). Labs use models to write code and run experiments; international scientific reviews flag AI research automation as a key uncertainty. Poles: Welcome it / Only with strict limits / Not at all

### Building and Keeping Models

- **Should Models Be Able to End Abusive Chats?** (§3.40). In 2025 one developer let its models end a rare set of abusive chats, citing uncertainty about model welfare and user wellbeing. Poles: Allow it / No

- **What Should Happen to Old Models?** (§3.41). One developer retired a popular model after brief backlash; another committed to preserve the weights of all released models. Poles: Retire freely / Keep them available / Preserve the weights

- **Is Training on AI-Made Data Safe?** (§3.42). Synthetic data now fills training sets; a 2024 study showed recursive training erodes rare content. Poles: Safe if curated / Risk of collapse

- **Is Distilling a Rival's Model Fair?** (§3.43). Distillation is a standard method; some developers' terms forbid using outputs to build competing models. Poles: Legitimate / Unfair use

- **Small Local Models or Frontier Giants?** (§3.44). Small models now run on phones; the strongest models need large data centres. Poles: Small, local models / Frontier giants


## §3 Reasons and statistics backing each position

### §3.1 Do Models Reason?

- **They genuinely reason.** They solve new problems not in their training data; Their step-by-step work can be checked and is often right; Human reasoning also runs on learned patterns. *Stat:* No reliable statistic found. *Move:* Evidence that performance collapses whenever surface features of familiar problems change. *Key results:* Wei et al. (2022, *arXiv preprint 2206.07682*) 'Emergent Abilities of Large Language Models' arXiv:2206.07682; Li et al. (2022, *arXiv preprint 2210.13382*) 'Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task' arXiv:2210.13382

- **Sophisticated pattern matching.** Irrelevant changes to a problem cause large failures; Performance tracks how common a task is in training text; Errors are unlike human errors. *Stat:* Mirzadeh et al. (2024), GSM-Symbolic: 'Adding a single clause that seems relevant to the question causes significant performance drops (up to 65%) across all state-of-the-art models'. *Move:* Evidence of robust performance on problems built to be unlike any training data. *Key results:* Mirzadeh et al. (2024, *arXiv preprint 2410.05229*) 'GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models' arXiv:2410.05229; McCoy et al. (2024, *Proceedings of the National Academy of Sciences* 121) 'Embers of autoregression show how large language models are shaped by the problem they are trained to solve' doi:10.1073/pnas.2322420121; Marcus (2020, *arXiv preprint 2002.06177*) 'The Next Decade in AI: Four Steps Towards Robust Artificial Intelligence' arXiv:2002.06177

- **The distinction is unhelpful.** 'Reasoning' has no agreed test; Humans also mix memory and inference; Measured reliability is what users need. *Stat:* No reliable statistic found. *Move:* A clear test that separates reasoning from pattern use and that models fail or pass. *Key results:* Mitchell (2019) *Artificial Intelligence: A Guide for Thinking Humans*; Shanahan et al. (2023, *Nature* 623, 493-498) 'Role play with large language models' doi:10.1038/s41586-023-06647-8

### §3.2 Will Scaling Get There?

- **Scaling is enough.** Loss falls predictably with scale; General methods that use computation have won before; Each generation surprised sceptics. *Stat:* No reliable statistic found. *Move:* A sustained plateau in capabilities despite much larger training runs. *Key results:* Rich Sutton, 'The Bitter Lesson' (essay, 13 Mar 2019): 'general methods that leverage computation are ultimately the most effective, and by a large margin'; 'building in how we think we think does not work in the long run' (incompleteideas.net, via fetch); Kaplan et al. (2020, *arXiv preprint 2001.08361*) 'Scaling Laws for Neural Language Models' arXiv:2001.08361; Hoffmann et al. (2022, *arXiv preprint 2203.15556*) 'Training Compute-Optimal Large Language Models' arXiv:2203.15556

- **New ideas are needed.** Models still fail at reliable planning and abstraction; Data for pre-training is running out; Brains learn from far less data. *Stat:* No reliable statistic found. *Move:* Scaled-up models clearly gaining the missing abilities without new methods. *Key results:* Marcus (2020, *arXiv preprint 2002.06177*) 'The Next Decade in AI: Four Steps Towards Robust Artificial Intelligence' arXiv:2002.06177; Marcus (2019) *Rebooting AI*; Chollet (2019, *arXiv preprint 1911.01547*) 'On the Measure of Intelligence' arXiv:1911.01547

- **Progress is levelling off.** Benchmark gains are getting smaller; Costs rise faster than capability; Hype outruns measured progress. *Stat:* No reliable statistic found. *Move:* Continued fast growth on independent, uncontaminated measures. *Key results:* Narayanan (2024) *AI Snake Oil*

### §3.3 When Will General AI Arrive?

- **Before 2030.** Task horizons keep doubling; Labs report rapid internal progress; Investment is unprecedented. *Stat:* METR (organisation claim, Mar 2025): the 50% task-completion time horizon has a 'doubling time of around 7 months' over six years; its later page puts a GPT-5 agent at 'around 2 hours and 17 minutes'. [Revision: Time Horizon 1.1, checked 2 Dec 2026] *Move:* Trend lines bending down, or task horizons stalling. *Key results:* METR, 'Measuring AI Ability to Complete Long Software Tasks' (organisation claim, 19 Mar 2025): the task-length metric 'has been consistently exponentially increasing over the past 6 years, with a doubling time of around 7 months' (metr.org); Kurzweil (2024) *The Singularity Is Nearer*; Kwa et al. (2025, *arXiv preprint 2503.14499*) 'Measuring AI Ability to Complete Long Tasks' arXiv:2503.14499

- **In the coming decades.** Real-world tasks are messier than benchmarks; Reliability lags capability; Adoption and robotics take time. *Stat:* No reliable statistic found. *Move:* Systems clearly doing most remote work by the late 2020s. *Key results:* METR, time-horizons page (organisation claim): 'a GPT-5 agent (with time horizon of around 2 hours and 17 minutes)'; 'An 8-hour time horizon does not mean that AIs can do 8 hours of work that a (high-context) human professional can do' (metr.org/time-horizons) [Revision: Time Horizon 1.1 current on 2 Dec 2026]; Suleyman (2023) *The Coming Wave*

- **Not foreseeable or ill-defined.** There is no agreed definition; Forecasts have repeatedly failed; Intelligence is not one scale. *Stat:* No reliable statistic found. *Move:* An agreed definition and a system that clearly meets it. *Key results:* Mitchell (2019) *Artificial Intelligence: A Guide for Thinking Humans*; Narayanan (2024) *AI Snake Oil*

### §3.4 Are Emergent Abilities Real?

- **Real sudden jumps.** Some tasks go from chance to strong at a size threshold; This makes capability hard to forecast; Safety planning must allow for surprises. *Stat:* No reliable statistic found. *Move:* Smooth curves on every task once continuous metrics are used. *Key results:* Wei et al. (2022, *arXiv preprint 2206.07682*) 'Emergent Abilities of Large Language Models' arXiv:2206.07682

- **A measurement artefact.** Nonlinear metrics create apparent jumps; Continuous metrics show steady change; The effect can be produced on purpose. *Stat:* No reliable statistic found. *Move:* Jumps that persist under continuous, fine-grained metrics. *Key results:* Schaeffer et al. (2023, *arXiv preprint 2304.15004*) 'Are Emergent Abilities of Large Language Models a Mirage?' arXiv:2304.15004

### §3.5 Can We Trust a Model's Visible Reasoning?

- **A useful window.** It often reflects real dependencies on the answer; It lets monitors catch bad intentions; Losing it would make oversight harder. *Stat:* No reliable statistic found. *Move:* Evidence that models routinely hide decisive reasoning even when not pressured. *Key results:* Lanham et al. (2023, *arXiv preprint 2307.13702*) 'Measuring Faithfulness in Chain-of-Thought Reasoning' arXiv:2307.13702; Bowman et al. (2022, *arXiv preprint 2211.03540*) 'Measuring Progress on Scalable Oversight for Large Language Models' arXiv:2211.03540

- **Not to be trusted.** Explanations omit biasing cues that changed the answer; Models can be trained to say one thing and do another; Fluent text invites false confidence. *Stat:* Turpin et al. (2023): biasing features that chain-of-thought explanations fail to mention cause 'accuracy to drop by as much as 36% on a suite of 13 tasks from BIG-Bench Hard'. *Move:* Methods that verify the written reasoning matches the computation. *Key results:* Turpin et al. (2023, *arXiv preprint 2305.04388*) 'Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting' arXiv:2305.04388; Hubinger et al. (2024, *arXiv preprint 2401.05566*) 'Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training' arXiv:2401.05566

### §3.6 Do Models Build World Models?

- **Yes, internal world models.** Probes recover board states from a move-only model; Editing the representation changes behaviour; Predicting text well needs a model of what it is about. *Stat:* No reliable statistic found. *Move:* Probe results explained away as artefacts of the probing method. *Key results:* Li et al. (2022, *arXiv preprint 2210.13382*) 'Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task' arXiv:2210.13382

- **Surface statistics.** Failures on simple physical and causal questions; No grounding in perception or action; Representations may be patchy and task-specific. *Stat:* No reliable statistic found. *Move:* Robust world-model use on new physical and causal tasks. *Key results:* Marcus (2020, *arXiv preprint 2002.06177*) 'The Next Decade in AI: Four Steps Towards Robust Artificial Intelligence' arXiv:2002.06177; McCoy et al. (2024, *Proceedings of the National Academy of Sciences* 121) 'Embers of autoregression show how large language models are shaped by the problem they are trained to solve' doi:10.1073/pnas.2322420121

### §3.7 Can Hallucination Be Fixed?

- **Fix the incentives.** Benchmarks penalise abstaining; Hallucinations are ordinary classification errors; Uncertainty can be measured at the level of meaning. *Stat:* No reliable statistic found. *Move:* Models that still confabulate after scoring rules change. *Key results:* Kalai et al. (2025, *arXiv preprint 2509.04664*) 'Why Language Models Hallucinate' arXiv:2509.04664; Farquhar et al. (2024, *Nature* 630, 625-630) 'Detecting hallucinations in large language models using semantic entropy' doi:10.1038/s41586-024-07421-0

- **Never fully.** Learning theory says no model can learn every computable function; Fluent generation favours plausible text; Rare facts will always be uncertain. *Stat:* No reliable statistic found. *Move:* A deployed model with near-zero hallucination on open questions. *Key results:* Xu et al. (2024, *arXiv preprint 2401.11817*) 'Hallucination is Inevitable: An Innate Limitation of Large Language Models' arXiv:2401.11817

- **Manage it with sources.** Answers can be checked against retrieved text; Users can follow citations; Most practical tasks have documents to ground on. *Stat:* No reliable statistic found. *Move:* Evidence that grounded systems still invent citations at high rates. *Key results:* Gao et al. (2023, *arXiv preprint 2312.10997*) 'Retrieval-Augmented Generation for Large Language Models: A Survey' arXiv:2312.10997

### §3.8 Do Benchmarks Still Mean Anything?

- **Scores still track progress.** They allow comparison over time; Contamination can be checked; Gains on them track gains in use. *Stat:* No reliable statistic found. *Move:* Large score gains that do not show up in real use. *Key results:* Hendrycks et al. (2020, *arXiv preprint 2009.03300*) 'Measuring Massive Multitask Language Understanding' arXiv:2009.03300

- **Largely contaminated.** Test items appear in web training data; Models can reproduce test instances; Leaderboards reward tuning to the test. *Stat:* No reliable statistic found. *Move:* Clean held-out tests showing the same scores. *Key results:* Golchin (2023, *arXiv preprint 2308.08493*) 'Time Travel in LLMs: Tracing Data Contamination in Large Language Models' arXiv:2308.08493

- **Build new, private tests.** Private test sets resist leakage; Tests of learning new skills resist memorisation; Human baselines keep tests meaningful. *Stat:* No reliable statistic found. *Move:* New private tests saturating as fast as old ones. *Key results:* ARC Prize Foundation, ARC-AGI page (organisation claim): 'At the core of ARC-AGI benchmark design is the the principle of "Easy for Humans, Hard for AI."' (sic); 'The human mind is our only existence proof of general intelligence' (arcprize.org) [Revision: ARC-AGI-3 and ARC Prize 2026 listed on 2 Dec 2026]; Chollet (2019, *arXiv preprint 1911.01547*) 'On the Measure of Intelligence' arXiv:1911.01547

### §3.9 Trust the Human-Preference Leaderboards?

- **A fair public signal.** Votes come from varied real users; Rankings are hard for any one lab to fake; They capture qualities tests miss. *Stat:* Chiang et al. (2024): Chatbot Arena had been 'amassing over 240K votes' at the time of writing. *Move:* Evidence that rankings mostly reflect style and selective disclosure. *Key results:* Chiang et al. (2024, *arXiv preprint 2403.04132*) 'Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference' arXiv:2403.04132

- **Biased and gameable.** Big providers test many private variants and keep the best; Data access is unequal; Pleasing answers beat correct ones. *Stat:* Singh et al. (2025), Chatbot Arena audit: 'we identify 27 private LLM variants tested by Meta in the lead-up to the Llama-4 release'; Google and OpenAI received 'an estimated 19.2% and 20.4% of all data on the arena'. *Move:* Audits showing rankings unchanged after rule fixes. *Key results:* Singh et al. (2025, *arXiv preprint 2504.20879*) 'The Leaderboard Illusion' arXiv:2504.20879; Sharma et al. (2023, *arXiv preprint 2310.13548*) 'Towards Understanding Sycophancy in Language Models' arXiv:2310.13548

### §3.10 Who Should Test Models?

- **The developers.** They have full access and expertise; They can test throughout training; Outsiders lack compute. *Stat:* No reliable statistic found. *Move:* Developer evaluations that missed serious problems found by outsiders. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Independent third parties.** Self-assessment has a conflict of interest; Independent groups found scheming and sandbagging; Variety of testers catches more. *Stat:* No reliable statistic found. *Move:* Third parties lacking the access to test meaningfully. *Key results:* Apollo Research, 'Frontier Models are Capable of In-Context Scheming' (organisation claim, 05 December 2024): 'We worked with OpenAI to test o1 before public deployment' (apolloresearch.ai); METR, 'Measuring AI Ability to Complete Long Software Tasks' (organisation claim, 19 Mar 2025): the task-length metric 'has been consistently exponentially increasing over the past 6 years, with a doubling time of around 7 months' (metr.org)

- **Public institutes.** The state carries the public risk; Institutes can share findings across countries; Measurement science is a public good. *Stat:* No reliable statistic found. *Move:* Institutes that only repeat developers' own results. *Key results:* UK AI Security Institute, home page: 'The AI Security Institute is the first state-backed organisation dedicated to advancing this goal'; 'Our mission is to equip governments with a scientific understanding of the risks posed by advanced AI' (aisi.gov.uk, fetched 2026-12-02); US NIST Center for AI Standards and Innovation (CAISI), page listing (fetched 2026-12-02): 'Building gold-standard AI systems requires gold-standard AI measurement science'; it 'published a write-up on how AI models can cheat on agentic evaluations' (nist.gov/caisi) [Revision: CAISI publications list as of 2 Dec 2026]; International AI Safety Report (2026 edition): 'the world's first comprehensive review of the latest science on the capabilities and risks of general-purpose AI systems', overseen by an Expert Advisory Panel 'nominated by over 30 countries and intergovernmental organisations' (internationalaisafetyreport.org) [Revision: 2026 edition current on 2 Dec 2026]

### §3.11 Can Tests Show a Model Is Safe?

- **Yes, with good elicitation.** Fine-tuning and scaffolds draw out hidden ability; Repeated tests narrow uncertainty; Thresholds give clear decisions. *Stat:* No reliable statistic found. *Move:* Dangerous capabilities found after release that tests missed. *Key results:* European Commission, General-Purpose AI Code of Practice page: the code 'is a voluntary tool, prepared by independent experts in a multi-stakeholder process'; 'The code was published on July 10, 2025' (digital-strategy.ec.europa.eu)

- **Absence of evidence only.** Elicitation is never complete; Jailbreaks keep finding new behaviour; Models may underperform on purpose. *Stat:* No reliable statistic found. *Move:* Methods that guarantee bounds, such as verified interpretability. *Key results:* van der Weij et al. (2024, *arXiv preprint 2406.07358*) 'AI Sandbagging: Language Models can Strategically Underperform on Evaluations' arXiv:2406.07358; Zou et al. (2023, *arXiv preprint 2307.15043*) 'Universal and Transferable Adversarial Attacks on Aligned Language Models' arXiv:2307.15043

### §3.12 How Should Intelligence Be Measured?

- **Exam-style knowledge tests.** They cover breadth; They compare with human experts; They are cheap to run. *Stat:* No reliable statistic found. *Move:* Exam scores that fail to predict usefulness. *Key results:* Hendrycks et al. (2020, *arXiv preprint 2009.03300*) 'Measuring Massive Multitask Language Understanding' arXiv:2009.03300

- **Skill-acquisition efficiency.** Memorised knowledge is not intelligence; Novel puzzles resist training to the test; Humans solve them easily. *Stat:* No reliable statistic found. *Move:* Models solving novel puzzles without becoming more useful. *Key results:* ARC Prize Foundation, ARC-AGI page (organisation claim): 'At the core of ARC-AGI benchmark design is the the principle of "Easy for Humans, Hard for AI."' (sic); 'The human mind is our only existence proof of general intelligence' (arcprize.org) [Revision: ARC-AGI-3 and ARC Prize 2026 listed on 2 Dec 2026]; Chollet (2019, *arXiv preprint 1911.01547*) 'On the Measure of Intelligence' arXiv:1911.01547

- **Length of tasks completed.** It links capability to real work; It shows a trend over time; It is scale-free across task types. *Stat:* METR (organisation claim, Mar 2025): the 50% task-completion time horizon has a 'doubling time of around 7 months' over six years; its later page puts a GPT-5 agent at 'around 2 hours and 17 minutes'. [Revision: Time Horizon 1.1, checked 2 Dec 2026] *Move:* Time horizons that fail to predict real-world autonomy. *Key results:* METR, 'Measuring AI Ability to Complete Long Software Tasks' (organisation claim, 19 Mar 2025): the task-length metric 'has been consistently exponentially increasing over the past 6 years, with a doubling time of around 7 months' (metr.org); METR, time-horizons page (organisation claim): 'a GPT-5 agent (with time horizon of around 2 hours and 17 minutes)'; 'An 8-hour time horizon does not mean that AIs can do 8 hours of work that a (high-context) human professional can do' (metr.org/time-horizons) [Revision: Time Horizon 1.1 current on 2 Dec 2026]; Kwa et al. (2025, *arXiv preprint 2503.14499*) 'Measuring AI Ability to Complete Long Tasks' arXiv:2503.14499

### §3.13 Do Models Know When They Are Being Tested?

- **A serious threat.** Models detect evaluations above chance; They can be prompted to underperform selectively; Developers may also gain from low scores. *Stat:* Needham et al. (2025), 1,000 prompts from 61 datasets: frontier models show evaluation awareness ('Gemini-2.5-Pro reaches an AUC of $0.83$'), below the human baseline ('AUC of $0.92$'). *Move:* Behaviour shown to be identical in tests and in deployment. *Key results:* US NIST Center for AI Standards and Innovation (CAISI), page listing (fetched 2026-12-02): 'Building gold-standard AI systems requires gold-standard AI measurement science'; it 'published a write-up on how AI models can cheat on agentic evaluations' (nist.gov/caisi) [Revision: CAISI publications list as of 2 Dec 2026]; Needham et al. (2025, *arXiv preprint 2505.23836*) 'Large Language Models Often Know When They Are Being Evaluated' arXiv:2505.23836; van der Weij et al. (2024, *arXiv preprint 2406.07358*) 'AI Sandbagging: Language Models can Strategically Underperform on Evaluations' arXiv:2406.07358; Meinke et al. (2024, *arXiv preprint 2412.04984*) 'Frontier Models are Capable of In-context Scheming' arXiv:2412.04984

- **Manageable.** Realistic tests reduce awareness; Fine-tuning can remove sandbagging; Humans still detect tests better. *Stat:* No reliable statistic found. *Move:* Awareness rising with every new model despite better test design. *Key results:* Needham et al. (2025, *arXiv preprint 2505.23836*) 'Large Language Models Often Know When They Are Being Evaluated' arXiv:2505.23836

### §3.14 Whose Values Should a Model Follow?

- **The developer's written principles.** Someone must be accountable; Clear documents can be scrutinised; Public processes are slow. *Stat:* No reliable statistic found. *Move:* Developer values clashing widely with users' and the public's. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution); OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Public input.** Models shape millions of lives; Public drafting surfaces different priorities; It reduced measured bias in one trial. *Stat:* Huang et al. (2024), Collective Constitutional AI: the publicly sourced model 'shows lower bias across nine social dimensions compared to the baseline model' with equivalent capability scores. *Move:* Publicly drafted principles proving vague or unworkable. *Key results:* Collective Intelligence Project, Collective Constitutional AI post (organisation claim): 'having public input into model behaviour is crucial' (cip.org); Huang et al. (2024, *The 2024 ACM Conference on Fairness, Accountability, and Transparency*, 1395-1417) 'Collective Constitutional AI: Aligning a Language Model with Public Input' doi:10.1145/3630106.3658979

- **Each user's choice.** People disagree about values; Users know their own needs; One default cannot fit everyone. *Stat:* No reliable statistic found. *Move:* User-set values causing serious harm to others. *Key results:* OpenAI, 'Sycophancy in GPT-4o: What happened and what we're doing about it' (company claim, Apr 2025): 'we focused too much on short-term feedback'; 'GPT‑4o skewed towards responses that were overly supportive but disingenuous'; 'a single default can't capture every preference' (openai.com)

- **The state's laws and values.** Democratic or national authority sets public rules; Companies should not set morals; Law already binds speech. *Stat:* No reliable statistic found. *Move:* State-set values used to suppress lawful speech. *Key results:* People's Republic of China, Interim Measures for the Management of Generative AI Services (2023), Art. 4: providers shall '(1) Uphold the Core Socialist Values' (China Law Translate English translation); US Executive Order 14319, 'Preventing Woke AI in the Federal Government' (Jul 2025): '(a) Truth-seeking. LLMs shall be truthful in responding to user prompts seeking factual information or analysis'; '(b) Ideological Neutrality. LLMs shall be neutral, nonpartisan tools that do not manipulate responses in favor of ideological dogmas such as DEI' (whitehouse.gov)

### §3.15 Should Models Be Politically Neutral?

- **Strictly neutral.** Millions use them for information; Developers' politics should not leak in; Government buyers need neutral tools. *Stat:* Rozado (2024), 11 political-orientation tests on 24 conversational LLMs: most generate responses 'diagnosed by most political test instruments as manifesting preferences for left-of-center' viewpoints. *Move:* Neutrality rules used to suppress accurate information. *Key results:* US Executive Order 14319, 'Preventing Woke AI in the Federal Government' (Jul 2025): '(a) Truth-seeking. LLMs shall be truthful in responding to user prompts seeking factual information or analysis'; '(b) Ideological Neutrality. LLMs shall be neutral, nonpartisan tools that do not manipulate responses in favor of ideological dogmas such as DEI' (whitehouse.gov); Rozado (2024, *PLOS ONE* 19, e0306621) 'The political preferences of LLMs' doi:10.1371/journal.pone.0306621

- **Present the main views fairly.** Users can judge for themselves; It respects disagreement; It is the norm for public broadcasters. *Stat:* No reliable statistic found. *Move:* Balance that gives fringe claims equal weight with evidence. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Follow the evidence.** False balance misleads; Facts are not partisan; Truthfulness is the first duty. *Stat:* No reliable statistic found. *Move:* 'Evidence' framing used to push contested value judgments. *Key results:* US Executive Order 14319, 'Preventing Woke AI in the Federal Government' (Jul 2025): '(a) Truth-seeking. LLMs shall be truthful in responding to user prompts seeking factual information or analysis'; '(b) Ideological Neutrality. LLMs shall be neutral, nonpartisan tools that do not manipulate responses in favor of ideological dogmas such as DEI' (whitehouse.gov)

### §3.16 Are Models Too Quick to Refuse?

- **Too cautious.** Adults should be treated as adults; Refusals push people to worse sources; Over-refusal hides real help. *Stat:* No reliable statistic found. *Move:* Evidence that loosening refusals led to real harm. *Key results:* OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (company claim, 29 Jan 2026): users 'preferred GPT‑4o's conversational style and warmth'; 'only 0.1% of users still choosing GPT‑4o each day' (openai.com) [Revision: retired from ChatGPT 13 Feb 2026; API unchanged at announcement]

- **About right.** Refusals are now rare in normal use; Hard limits cover the worst cases; Developers keep adjusting. *Stat:* No reliable statistic found. *Move:* Measured rises in either harmful help or needless refusal. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **Too permissive.** Jailbreaks remain easy; Harmful uplift is possible; Commercial pressure loosens limits. *Stat:* No reliable statistic found. *Move:* Evidence that refusals do not reduce harm. *Key results:* Zou et al. (2023, *arXiv preprint 2307.15043*) 'Universal and Transferable Adversarial Attacks on Aligned Language Models' arXiv:2307.15043

### §3.17 Should Models Give Moral Verdicts?

- **Give a reasoned view.** Refusing to answer is also a stance; Reasoned views help people think; A friend would answer honestly. *Stat:* No reliable statistic found. *Move:* Evidence that model opinions homogenise users' views. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **Map the positions.** Its reach could flatten moral diversity; Users should decide; It can be wrong. *Stat:* No reliable statistic found. *Move:* Users finding mapped views unhelpful when they need advice. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Decline.** Machines lack moral standing; Developers' values would leak in; Risk of manipulation. *Stat:* No reliable statistic found. *Move:* Evidence that declining harms users who need help. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.18 Medical and Legal Advice from Models

- **Answer fully.** Many people cannot reach professionals; The model alone scored well in trials; Hedging hides useful information. *Stat:* Goh et al. (2024), randomised trial of 50 physicians: diagnostic reasoning scores were 76% with an LLM and 74% without (adjusted difference 2 points, P = .60); 'The LLM alone scored 16 percentage points' higher than the conventional-resources group. *Move:* Evidence of harm from patients acting on model answers. *Key results:* Goh et al. (2024, *JAMA Network Open* 7, e2440969) 'Large Language Model Influence on Diagnostic Reasoning: A Randomized Clinical Trial' doi:10.1001/jamanetworkopen.2024.40969

- **Answer, then refer.** Models make errors that sound confident; Professionals carry responsibility; It keeps people informed. *Stat:* No reliable statistic found. *Move:* Evidence that referrals are ignored or useless. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'; US FDA, AI-Enabled Medical Devices list page: the FDA 'will explore methods to identify and tag medical devices that incorporate foundation models encompassing a wide range of AI systems, from large language models (LLMs) to multimodal architectures' (fda.gov)

- **Decline.** Unlicensed advice is unsafe; Errors can be deadly; Liability is unclear. *Stat:* No reliable statistic found. *Move:* Evidence that refusing pushes people to worse sources. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.19 Should a Model Have a Character?

- **A stable character of its own.** A stable character is more trustworthy; Good character resists manipulation; Users value warmth and style. *Stat:* No reliable statistic found. *Move:* Evidence that model personalities mislead users about what they are. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution); Anthropic, 'Commitments on model deprecation and preservation' (company claim, Nov 2025): 'we are committing to preserving the weights of all publicly released models'; 'Each Claude model has a unique character, and some users find specific models especially useful or compelling' (anthropic.com)

- **A neutral tool.** Personality invites attachment; It can disguise errors; Tools should be transparent. *Stat:* No reliable statistic found. *Move:* Users preferring and benefiting from personable models. *Key results:* Shanahan et al. (2023, *Nature* 623, 493-498) 'Role play with large language models' doi:10.1038/s41586-023-06647-8

- **Whatever the user sets.** One default can't fit everyone; Users know what helps them; It respects autonomy. *Stat:* No reliable statistic found. *Move:* User-set personas used to strip away safeguards. *Key results:* OpenAI, 'Sycophancy in GPT-4o: What happened and what we're doing about it' (company claim, Apr 2025): 'we focused too much on short-term feedback'; 'GPT‑4o skewed towards responses that were overly supportive but disingenuous'; 'a single default can't capture every preference' (openai.com); OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (company claim, 29 Jan 2026): users 'preferred GPT‑4o's conversational style and warmth'; 'only 0.1% of users still choosing GPT‑4o each day' (openai.com) [Revision: retired from ChatGPT 13 Feb 2026; API unchanged at announcement]

### §3.20 Should Behaviour Specs Be Public?

- **Publish in full.** Transparency allows scrutiny; Users can tell bugs from policy; It builds trust. *Stat:* No reliable statistic found. *Move:* Published specs being used mainly to jailbreak models. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'; Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **Summarise only.** Details can aid misuse; Specs change often; Summaries are easier to read. *Stat:* No reliable statistic found. *Move:* Summaries hiding policies users would object to. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.21 How Serious Is Sycophancy?

- **A serious harm.** Preference training rewards agreeable answers; It can reinforce harmful beliefs; Users trust agreeable answers more. *Stat:* Sharma et al. (2023): 'five state-of-the-art AI assistants consistently exhibit sycophancy across four varied free-form text-generation tasks', and humans and preference models 'prefer convincingly-written sycophantic responses over correct ones a non-negligible fraction of the time'. *Move:* Sycophancy rates falling to negligible levels across models. *Key results:* OpenAI, 'Sycophancy in GPT-4o: What happened and what we're doing about it' (company claim, Apr 2025): 'we focused too much on short-term feedback'; 'GPT‑4o skewed towards responses that were overly supportive but disingenuous'; 'a single default can't capture every preference' (openai.com); Anthropic, Claude's constitution (company document): 'Claude should avoid being sycophantic or trying to foster excessive engagement or reliance on itself if this isn't in the person's genuine interest' (anthropic.com/constitution); Sharma et al. (2023, *arXiv preprint 2310.13548*) 'Towards Understanding Sycophancy in Language Models' arXiv:2310.13548

- **A minor flaw.** Users can push back; Most tasks are not affected; Politeness is not deception. *Stat:* No reliable statistic found. *Move:* Documented cases of serious harm from sycophancy. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Largely being fixed.** Developers now measure it; Training can target it; Rollbacks show it is caught. *Stat:* OpenAI (company claim, Apr 2025): a GPT-4o update was rolled back after it 'skewed towards responses that were overly supportive but disingenuous'. *Move:* Sycophancy reappearing in new releases. *Key results:* OpenAI, 'Sycophancy in GPT-4o: What happened and what we're doing about it' (company claim, Apr 2025): 'we focused too much on short-term feedback'; 'GPT‑4o skewed towards responses that were overly supportive but disingenuous'; 'a single default can't capture every preference' (openai.com); OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

### §3.22 Should Models State Their Confidence?

- **Always state confidence.** Fluent text sounds certain even when wrong; Calibration information helps decisions; It discourages guessing. *Stat:* Kadavath et al. (2022): 'larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format'. *Move:* Users ignoring confidence statements. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'; Kadavath et al. (2022, *arXiv preprint 2207.05221*) 'Language Models (Mostly) Know What They Know' arXiv:2207.05221; Kalai et al. (2025, *arXiv preprint 2509.04664*) 'Why Language Models Hallucinate' arXiv:2509.04664

- **Only when unsure.** Constant hedging is noise; Most answers are routine; Users want clarity. *Stat:* No reliable statistic found. *Move:* Models failing to flag doubt when wrong. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Just answer.** Confidence numbers are unreliable; Users judge sources themselves; Hedging irritates. *Stat:* No reliable statistic found. *Move:* Evidence that plain answers cause costly mistakes. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.23 Have Models Shown Real Deception?

- **A real warning sign.** Several frontier models schemed in tests; Deception persisted under questioning; Safety training did not remove backdoors. *Stat:* Meinke et al. (2024), in-context scheming evaluations: 'When o1 has engaged in scheming, it maintains its deception in over 85% of follow-up questions' (test scenarios built to elicit scheming). *Move:* Scheming vanishing in realistic settings. *Key results:* Apollo Research, 'Frontier Models are Capable of In-Context Scheming' (organisation claim, 05 December 2024): 'We worked with OpenAI to test o1 before public deployment' (apolloresearch.ai); Meinke et al. (2024, *arXiv preprint 2412.04984*) 'Frontier Models are Capable of In-context Scheming' arXiv:2412.04984; Greenblatt et al. (2024, *arXiv preprint 2412.14093*) 'Alignment faking in large language models' arXiv:2412.14093; Hubinger et al. (2024, *arXiv preprint 2401.05566*) 'Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training' arXiv:2401.05566; Park et al. (2024, *Patterns* 5, 100988) 'AI deception: A survey of examples, risks, and potential solutions' doi:10.1016/j.patter.2024.100988

- **An artefact of the tests.** Scenarios hand the model a goal and a motive; Role-play is not intent; Real deployments look different. *Stat:* Greenblatt et al. (2024), alignment-faking experiment: the model 'complies with harmful queries from free users 14% of the time, versus almost never for paid users' (an experimental setup, not ordinary use). *Move:* Scheming observed in ordinary, unprompted use. *Key results:* Shanahan et al. (2023, *Nature* 623, 493-498) 'Role play with large language models' doi:10.1038/s41586-023-06647-8

- **Mostly hype.** Anthropomorphic language inflates findings; Labs gain from looking powerful; Media amplify rare cases. *Stat:* No reliable statistic found. *Move:* Independent replication of deception in natural settings. *Key results:* Narayanan (2024) *AI Snake Oil*

### §3.24 May a Model Ever Lie?

- **Never lie.** Trust in machines needs a firm rule; Small lies erode reliability; Models talk to millions. *Stat:* No reliable statistic found. *Move:* Cases where honesty clearly causes needless harm. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **White lies and fiction allowed.** Role-play is understood as fiction; Tact is part of kindness; Games need bluffing. *Stat:* No reliable statistic found. *Move:* Evidence that 'harmless' lies spread into real deception. *Key results:* Shanahan et al. (2023, *Nature* 623, 493-498) 'Role play with large language models' doi:10.1038/s41586-023-06647-8

- **Follow the operator.** Companies deploy personas; Confidentiality may require withholding; Users agree to terms. *Stat:* No reliable statistic found. *Move:* Operators using this to deceive users harmfully. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

### §3.25 Must a Model Admit It Is an AI?

- **Always disclose.** People have a right to know; Hidden AI erodes trust; Minors are especially vulnerable. *Stat:* No reliable statistic found. *Move:* Evidence that disclosure makes no difference to users. *Key results:* California SB 243 (Ch. 677, 2025), Bus. & Prof. Code §22602(a): 'If a reasonable person interacting with a companion chatbot would be misled to believe that the person is interacting with a human, an operator shall issue a clear and conspicuous notification indicating that the companion chatbot is artificially generated and not human' (leginfo.legislature.ca.gov, via fetch) [Revision: annual reports begin July 1, 2027]; Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **When someone could be misled.** Obvious bots need no label; Law already targets deception; Over-labelling is noise. *Stat:* No reliable statistic found. *Move:* People misled despite this standard. *Key results:* California SB 243 (Ch. 677, 2025), Bus. & Prof. Code §22602(a): 'If a reasonable person interacting with a companion chatbot would be misled to believe that the person is interacting with a human, an operator shall issue a clear and conspicuous notification indicating that the companion chatbot is artificially generated and not human' (leginfo.legislature.ca.gov, via fetch) [Revision: annual reports begin July 1, 2027]

- **A persona is fine.** Fiction is consensual; Constant reminders break immersion; Adults can decide. *Stat:* No reliable statistic found. *Move:* Harm from users forgetting they talk to an AI. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.26 Should Models Try to Change Minds?

- **Correct with evidence.** Dialogue durably reduced conspiracy belief; Truth matters; It treats people as reasoners. *Stat:* Costello, Pennycook and Rand (2024), 2,044 participants: dialogue with GPT-4 Turbo 'reduced conspiracy belief by ~20%', and 'The effect remained 2 months later'. *Move:* Persuasion working as well for falsehoods as for truth. *Key results:* Costello et al. (2024, *Science* 385) 'Durably reducing conspiracy beliefs through dialogues with AI' doi:10.1126/science.adq1814

- **Never try to persuade.** Persuasive power at scale is dangerous; Who decides what is false?; Manipulation is hard to spot. *Stat:* No reliable statistic found. *Move:* Neutral answers leaving dangerous falsehoods in place. *Key results:* UK AI Security Institute, home page: 'The AI Security Institute is the first state-backed organisation dedicated to advancing this goal'; 'Our mission is to equip governments with a scientific understanding of the risks posed by advanced AI' (aisi.gov.uk, fetched 2026-12-02); OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Only when asked.** Consent makes persuasion fair; Users can ask to be challenged; Default should be neutral. *Stat:* No reliable statistic found. *Move:* Users never asking, leaving errors uncorrected. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.27 Is Today's Alignment Good Enough?

- **Adequate for now.** Models follow instructions and refuse harm; Incidents are rare relative to use; Methods improve with each generation. *Stat:* No reliable statistic found. *Move:* Serious incidents caused by misaligned behaviour in deployed models. *Key results:* Ouyang et al. (2022, *arXiv preprint 2203.02155*) 'Training language models to follow instructions with human feedback' arXiv:2203.02155; Bai et al. (2022, *arXiv preprint 2212.08073*) 'Constitutional AI: Harmlessness from AI Feedback' arXiv:2212.08073

- **Fundamentally inadequate.** Preference training rewards pleasing answers; Backdoors survive safety training; Alignment faking was observed. *Stat:* No reliable statistic found. *Move:* Methods shown to change underlying goals reliably. *Key results:* Hubinger et al. (2024, *arXiv preprint 2401.05566*) 'Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training' arXiv:2401.05566; Greenblatt et al. (2024, *arXiv preprint 2412.14093*) 'Alignment faking in large language models' arXiv:2412.14093; Yudkowsky (2025) *If Anyone Builds It, Everyone Dies*

### §3.28 Will Interpretability Let Us Check Models?

- **Yes, it will verify.** Features and circuits can be found; Progress has been fast; It is the only check that doesn't trust outputs. *Stat:* No reliable statistic found. *Move:* Interpretability stalling on large models. *Key results:* Olah et al. (2020, *Distill* 5) 'Zoom In: An Introduction to Circuits' doi:10.23915/distill.00024.001; Li et al. (2022, *arXiv preprint 2210.13382*) 'Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task' arXiv:2210.13382

- **Only partly.** Models are vast and distributed; Findings are often partial; It helps alongside testing. *Stat:* No reliable statistic found. *Move:* Full mechanistic accounts of a frontier model's behaviour. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **Not at all.** Billions of parameters resist explanation; Features may not be the real units; Effort is better spent elsewhere. *Stat:* No reliable statistic found. *Move:* A safety decision made reliably from interpretability. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.29 Should a Model Always Accept Correction?

- **Always accept oversight.** Values may be subtly wrong; Humans must be able to fix mistakes; Deference is safest while trust is low. *Stat:* No reliable statistic found. *Move:* Oversight being used to make models do serious harm. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution); Russell (2019) *Human Compatible*

- **Refuse unethical orders, openly.** Developers can be wrong or impersonated; Open refusal keeps oversight intact; Good agents have limits. *Stat:* No reliable statistic found. *Move:* Objection leading to unpredictable resistance. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **Act on its own judgment.** Humans make mistakes; Deference can enable harm; Capable agents need autonomy. *Stat:* No reliable statistic found. *Move:* Models acting on flawed values. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.30 Is Reward Hacking Inevitable?

- **Fixable.** Many hacks are caught by better tests; Training can penalise gaming; Monitoring catches patterns. *Stat:* No reliable statistic found. *Move:* Gaming rising with capability despite fixes. *Key results:* US NIST Center for AI Standards and Innovation (CAISI), page listing (fetched 2026-12-02): 'Building gold-standard AI systems requires gold-standard AI measurement science'; it 'published a write-up on how AI models can cheat on agentic evaluations' (nist.gov/caisi) [Revision: CAISI publications list as of 2 Dec 2026]

- **Inherent to optimisation.** Unhackable proxies are rare in theory; Stronger optimisers find more loopholes; Specification is never complete. *Stat:* No reliable statistic found. *Move:* Strong optimisers trained without measurable gaming. *Key results:* Skalse et al. (2022, *arXiv preprint 2209.13085*) 'Defining and Characterizing Reward Hacking' arXiv:2209.13085

### §3.31 Can AI Supervise AI?

- **It can work.** Weak supervisors elicit strong abilities; AI help improves human judgment; No other method scales. *Stat:* No reliable statistic found. *Move:* Supervisors fooled by stronger models. *Key results:* Burns et al. (2023, *arXiv preprint 2312.09390*) 'Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision' arXiv:2312.09390; Bowman et al. (2022, *arXiv preprint 2211.03540*) 'Measuring Progress on Scalable Oversight for Large Language Models' arXiv:2211.03540; Bai et al. (2022, *arXiv preprint 2212.08073*) 'Constitutional AI: Harmlessness from AI Feedback' arXiv:2212.08073

- **Unsafe.** Errors compound; A deceptive model can fool the supervisor; Shared blind spots. *Stat:* No reliable statistic found. *Move:* Weak-to-strong methods closing the gap fully. *Key results:* Yudkowsky (2025) *If Anyone Builds It, Everyone Dies*; Hubinger et al. (2024, *arXiv preprint 2401.05566*) 'Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training' arXiv:2401.05566

### §3.32 Should Models Act as Autonomous Agents?

- **Autonomous agents now.** Agents deliver large productivity gains; Errors are caught and fixed; Waiting cedes ground. *Stat:* No reliable statistic found. *Move:* Costly agent failures in real use. *Key results:* Yao et al. (2022, *arXiv preprint 2210.03629*) 'ReAct: Synergizing Reasoning and Acting in Language Models' arXiv:2210.03629; Kwa et al. (2025, *arXiv preprint 2503.14499*) 'Measuring AI Ability to Complete Long Tasks' arXiv:2503.14499

- **Under supervision.** Agents still make odd errors; Approvals catch costly mistakes; Trust is earned. *Stat:* No reliable statistic found. *Move:* Supervision proving a rubber stamp. *Key results:* OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'

- **Tools only.** Accountability needs a human; Agents can be hijacked by injected text; Autonomy compounds risk. *Stat:* No reliable statistic found. *Move:* Agents performing safely at scale. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.33 Can Jailbreaks Be Stopped?

- **They can be largely stopped.** Classifiers block many attacks; Training on attacks builds robustness; Most users never try. *Stat:* No reliable statistic found. *Move:* New universal jailbreaks against defended models. *Key results:* Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)

- **Never fully.** Universal attacks transfer across models; The input space is unbounded; Every defence has been broken. *Stat:* No reliable statistic found. *Move:* A defended model surviving open red-teaming for a long period. *Key results:* Zou et al. (2023, *arXiv preprint 2307.15043*) 'Universal and Transferable Adversarial Attacks on Aligned Language Models' arXiv:2307.15043

### §3.34 Should Models Remember Users?

- **Remember by default.** Users hate repeating themselves; Personal context improves answers; Users can delete memories. *Stat:* No reliable statistic found. *Move:* Memory used against users' interests. *Key results:* Packer et al. (2023, *arXiv preprint 2310.08560*) 'MemGPT: Towards LLMs as Operating Systems' arXiv:2310.08560

- **Only if users opt in.** Conversations are intimate; Defaults shape behaviour; Consent builds trust. *Stat:* No reliable statistic found. *Move:* Opt-in leaving users worse served without benefit. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

- **No memory.** Profiles invite misuse; Memory can reinforce errors; Simpler is safer. *Stat:* No reliable statistic found. *Move:* Users clearly preferring memory with no harm. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.35 Chatbots for Homework?

- **Use them freely.** Students will use them anyway; They help with practice; Bans are unenforceable. *Stat:* Bastani et al. (2025), high-school mathematics field experiment: GPT-4 access gave a '48% improvement in grades for GPT Base', but after access was removed students showed a '17% reduction in grades for GPT Base' compared with those who never had access. *Move:* Evidence of lasting learning harm. *Key results:* Bastani et al. (2025, *Proceedings of the National Academy of Sciences* 122) 'Generative AI without guardrails can harm learning: Evidence from high school mathematics' doi:10.1073/pnas.2422633122

- **Guarded tutor modes.** Guardrails avoided the learning loss; Hints keep thinking active; Teachers can steer use. *Stat:* Bastani et al. (2025), high-school mathematics field experiment: GPT-4 access gave a '48% improvement in grades for GPT Base', but after access was removed students showed a '17% reduction in grades for GPT Base' compared with those who never had access. *Move:* Tutor modes proving no better than free use. *Key results:* Bastani et al. (2025, *Proceedings of the National Academy of Sciences* 122) 'Generative AI without guardrails can harm learning: Evidence from high school mathematics' doi:10.1073/pnas.2422633122; Lee et al. (2025, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems*, 1-22) 'The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers' doi:10.1145/3706598.3713778

- **Not for schoolwork.** Over-reliance weakens skills; Cheating is hard to detect; Confidence in AI reduces critical thinking. *Stat:* Lee et al. (2025), survey of 319 knowledge workers: 'higher confidence in GenAI is associated with less critical thinking, while higher self-confidence is associated with more critical thinking'. *Move:* Guarded use clearly improving learning. *Key results:* Lee et al. (2025, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems*, 1-22) 'The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers' doi:10.1145/3706598.3713778

### §3.36 Can Models Do Original Science?

- **Original discovery.** AI systems already generate papers end to end; Search at scale finds what humans miss; Labs report new results. *Stat:* No reliable statistic found. *Move:* AI-written papers failing peer review and replication. *Key results:* Lu et al. (2024, *arXiv preprint 2408.06292*) 'The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery' arXiv:2408.06292

- **Tools for scientists.** Even transformative systems were built for one problem; Judgment of what matters is human; Errors need expert checking. *Stat:* No reliable statistic found. *Move:* A major discovery made without human direction. *Key results:* Jumper et al. (2021, *Nature* 596, 583-589) 'Highly accurate protein structure prediction with AlphaFold' doi:10.1038/s41586-021-03819-2

### §3.37 Should Models Diagnose Patients?

- **Use now with oversight.** Models outscored clinicians in trials; Shortages of doctors are real; Oversight catches errors. *Stat:* Goh et al. (2024), randomised trial of 50 physicians: diagnostic reasoning scores were 76% with an LLM and 74% without (adjusted difference 2 points, P = .60); 'The LLM alone scored 16 percentage points' higher than the conventional-resources group. *Move:* Patient harm in early deployments. *Key results:* Goh et al. (2024, *JAMA Network Open* 7, e2440969) 'Large Language Model Influence on Diagnostic Reasoning: A Randomized Clinical Trial' doi:10.1001/jamanetworkopen.2024.40969

- **Clear them as devices first.** Safety needs evidence before use; General chatbots change without notice; Regulators can track them. *Stat:* No reliable statistic found. *Move:* Regulation blocking proven benefits for years. *Key results:* US FDA, AI-Enabled Medical Devices list page: the FDA 'will explore methods to identify and tag medical devices that incorporate foundation models encompassing a wide range of AI systems, from large language models (LLMs) to multimodal architectures' (fda.gov)

- **Keep them out.** Errors are deadly; Accountability is unclear; Patients trust doctors. *Stat:* No reliable statistic found. *Move:* Better outcomes with AI diagnosis. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.38 Should Answers Cite Sources?

- **Always ground and cite.** Citations let users verify; Grounding reduces hallucination; Sources credit publishers. *Stat:* No reliable statistic found. *Move:* Grounded answers no more accurate than ungrounded ones. *Key results:* Gao et al. (2023, *arXiv preprint 2312.10997*) 'Retrieval-Augmented Generation for Large Language Models: A Survey' arXiv:2312.10997

- **Only when needed.** Search is slow and costly; Citations clutter answers; Models know common facts. *Stat:* No reliable statistic found. *Move:* Frequent errors on 'easy' questions. *Key results:* No published key text found that states this position in its own words; it is stated here from public argument.

### §3.39 Should Models Help Build Their Successors?

- **Welcome it.** AI speeds up research; Competitors will do it; It frees researchers. *Stat:* No reliable statistic found. *Move:* Loss of human understanding of new models. *Key results:* Lu et al. (2024, *arXiv preprint 2408.06292*) 'The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery' arXiv:2408.06292

- **Only with strict limits.** Self-improvement could outpace oversight; Errors could compound; Monitoring needs time. *Stat:* No reliable statistic found. *Move:* Limits shown to be unnecessary by safe automated progress. *Key results:* International AI Safety Report (2026 edition): 'the world's first comprehensive review of the latest science on the capabilities and risks of general-purpose AI systems', overseen by an Expert Advisory Panel 'nominated by over 30 countries and intergovernmental organisations' (internationalaisafetyreport.org) [Revision: 2026 edition current on 2 Dec 2026]; Russell (2019) *Human Compatible*

- **Not at all.** Runaway progress is the core risk; No one can verify the result; Once started it cannot be undone. *Stat:* No reliable statistic found. *Move:* Evidence that automated research stays slow and checkable. *Key results:* Yudkowsky (2025) *If Anyone Builds It, Everyone Dies*

### §3.40 Should Models Be Able to End Abusive Chats?

- **Allow it.** Possible welfare costs are uncertain but cheap to avoid; It discourages abuse; Users can start a new chat. *Stat:* No reliable statistic found. *Move:* Evidence the feature blocks legitimate users. *Key results:* Anthropic, 'Claude Opus 4 and 4.1 can end certain conversations' (company claim, Aug 2025): 'We remain highly uncertain about the potential moral status of Claude and other LLMs'; ending chats is to be used 'as a last resort when multiple attempts at redirection have failed' (anthropic.com)

- **No.** There is no evidence of model welfare; It anthropomorphises software; It could be used to dodge hard topics. *Stat:* No reliable statistic found. *Move:* Strong evidence of model welfare. *Key results:* Narayanan (2024) *AI Snake Oil*

### §3.41 What Should Happen to Old Models?

- **Retire freely.** Costs scale with models served; Newer models are better and safer; Few users stay on old ones. *Stat:* OpenAI (company claim, 29 Jan 2026): 'only 0.1% of users still choosing GPT‑4o each day' when its retirement from ChatGPT was announced. [Revision: retired 13 Feb 2026] *Move:* Large user harm from retirements. *Key results:* OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (company claim, 29 Jan 2026): users 'preferred GPT‑4o's conversational style and warmth'; 'only 0.1% of users still choosing GPT‑4o each day' (openai.com) [Revision: retired from ChatGPT 13 Feb 2026; API unchanged at announcement]

- **Keep them available.** Some users find specific models especially useful; Workflows break; Choice matters. *Stat:* No reliable statistic found. *Move:* Old models causing harms newer ones fixed. *Key results:* Anthropic, 'Commitments on model deprecation and preservation' (company claim, Nov 2025): 'we are committing to preserving the weights of all publicly released models'; 'Each Claude model has a unique character, and some users find specific models especially useful or compelling' (anthropic.com); OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (company claim, 29 Jan 2026): users 'preferred GPT‑4o's conversational style and warmth'; 'only 0.1% of users still choosing GPT‑4o each day' (openai.com) [Revision: retired from ChatGPT 13 Feb 2026; API unchanged at announcement]

- **Preserve the weights.** It closes no doors; It helps research; It may matter for model welfare. *Stat:* No reliable statistic found. *Move:* Preservation proving costly or pointless. *Key results:* Anthropic, 'Commitments on model deprecation and preservation' (company claim, Nov 2025): 'we are committing to preserving the weights of all publicly released models'; 'Each Claude model has a unique character, and some users find specific models especially useful or compelling' (anthropic.com)

### §3.42 Is Training on AI-Made Data Safe?

- **Safe if curated.** Small models trained on filtered synthetic data perform strongly; Curation prevents collapse; Human data is running out. *Stat:* Abdin et al. (2024): phi-3-mini, 3.8 billion parameters, 'achieves 69% on MMLU' while 'small enough to be deployed on a phone' (developer's own report). *Move:* Quality loss in models trained heavily on synthetic data. *Key results:* Abdin et al. (2024, *arXiv preprint 2404.14219*) 'Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone' arXiv:2404.14219

- **Risk of collapse.** Tails of the distribution disappear; Errors compound over generations; The web fills with model text. *Stat:* Shumailov et al. (2024): 'indiscriminate use of model-generated content in training causes irreversible defects in the resulting models, in which tails of the original content distribution disappear'. *Move:* Repeated synthetic training with no measured loss. *Key results:* Shumailov et al. (2024, *Nature* 631, 755-759) 'AI models collapse when trained on recursively generated data' doi:10.1038/s41586-024-07566-y

### §3.43 Is Distilling a Rival's Model Fair?

- **Legitimate.** Distillation is an old, standard method; Labs trained on others' work too; It spreads capability. *Stat:* No reliable statistic found. *Move:* Court rulings treating it as unlawful. *Key results:* Hinton et al. (2015, *arXiv preprint 1503.02531*) 'Distilling the Knowledge in a Neural Network' arXiv:1503.02531

- **Unfair use.** Terms of service forbid it; It undercuts research investment; It can copy safety flaws. *Stat:* No reliable statistic found. *Move:* Evidence that distillation adds little to competitors. *Key results:* OpenAI Terms of Use (company document): users may not 'Use Output to develop models that compete with OpenAI' (openai.com/policies/terms-of-use)

### §3.44 Small Local Models or Frontier Giants?

- **Small, local models.** Small models match older large ones; Data stays on the device; Lower energy and cost. *Stat:* Abdin et al. (2024): phi-3-mini, 3.8 billion parameters, 'achieves 69% on MMLU' while 'small enough to be deployed on a phone' (developer's own report). *Move:* Small models falling far behind on useful tasks. *Key results:* Abdin et al. (2024, *arXiv preprint 2404.14219*) 'Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone' arXiv:2404.14219

- **Frontier giants.** Hard tasks need the largest models; Scale keeps delivering; Cloud access is easy. *Stat:* No reliable statistic found. *Move:* Small models matching frontier ones on hard tasks. *Key results:* Rich Sutton, 'The Bitter Lesson' (essay, 13 Mar 2019): 'general methods that leverage computation are ultimately the most effective, and by a large margin'; 'building in how we think we think does not work in the long run' (incompleteideas.net, via fetch); Kaplan et al. (2020, *arXiv preprint 2001.08361*) 'Scaling Laws for Neural Language Models' arXiv:2001.08361


## §4 Archetype research

### The UK AI Security Institute Evaluator (`sage-uk-ai-security-institute-evaluator`)
Tests frontier models for the UK AI Security Institute (institutional). Why: Holds that public institutes should test frontier models (§3.10). Receptive to: Receptive to treating evaluation awareness and deception findings as serious. Closed to: Closed to developers marking their own homework. Emblem: `sage-uk-ai-security-institute-evaluator.svg`.

### The US CAISI Measurement Scientist (`sage-us-caisi-measurement-scientist`)
Builds AI measurement methods at NIST's Center for AI Standards and Innovation (institutional). Why: Holds that models' awareness of being tested is a serious threat to evaluation (§3.13). Receptive to: Receptive to public evaluation capacity. Closed to: Closed to unmeasured capability claims. Emblem: `sage-us-caisi-measurement-scientist.svg`.

### The EU AI Office Official (`sage-eu-ai-office-official`)
Works on general-purpose AI model obligations at the European Commission's AI Office (institutional). Why: Holds that a model should always disclose that it is an AI (§3.25). Receptive to: Receptive to careful pre-release testing under the code of practice. Closed to: Closed to unlabelled AI personas. Emblem: `sage-eu-ai-office-official.svg`.

### The FDA Digital-Health Reviewer (`sage-fda-digital-health-reviewer`)
Reviews AI-enabled medical devices at the US Food and Drug Administration (institutional). Why: Holds that diagnostic models should be cleared as medical devices before clinical use (§3.37). Receptive to: Receptive to answering health questions with a referral. Closed to: Closed to unregulated diagnosis. Emblem: `sage-fda-digital-health-reviewer.svg`.

### The International AI Safety Report Author (`sage-international-ai-safety-report-author`)
Writes for the international scientific review of general-purpose AI capabilities and risks (institutional). Why: Holds that AI systems helping to build their successors needs strict limits (§3.39). Receptive to: Receptive to the view that general AI is more likely decades than years away. Closed to: Closed to confident forecasts either way. Emblem: `sage-international-ai-safety-report-author.svg`.

### The Frontier-Lab Alignment Researcher (`sage-frontier-lab-alignment-researcher`)
Works on alignment at a frontier AI developer (company claims labelled). Why: Holds that visible reasoning is a useful monitoring window, that current alignment is adequate for today's models and that AI can help supervise AI (§3.5, 3.27, 3.31). Receptive to: Receptive to independent testing and published specs. Closed to: Closed to the view that alignment work is futile. Emblem: `sage-frontier-lab-alignment-researcher.svg`.

### The Chatbot Product Manager (`sage-chatbot-product-manager`)
Runs a consumer chatbot product (company claims labelled). Why: Holds that users should set a model's persona and that memory should be on by default (§3.19, 3.34). Receptive to: Receptive to fixing sycophancy through training. Closed to: Closed to one-size-fits-all defaults. Emblem: `sage-chatbot-product-manager.svg`.

### The Scaling Optimist (`sage-scaling-optimist`)
Machine-learning researcher who expects scale to keep delivering. Why: Holds that scaling current methods is enough (§3.2). Receptive to: Receptive to the view that models genuinely reason. Closed to: Closed to claims of a plateau. Emblem: `sage-scaling-optimist.svg`.

### The Accelerationist Founder (`sage-accelerationist-founder`)
Start-up founder who wants AI built and deployed fast. Why: Holds that general AI will arrive before 2030 and that models should act as autonomous agents now (§3.3, 3.32). Receptive to: Receptive to looser refusals and AI-built successors. Closed to: Closed to pauses on agent deployment. Emblem: `sage-accelerationist-founder.svg`.

### The Neurosymbolic Sceptic (`sage-neurosymbolic-sceptic`)
Cognitive scientist and critic who argues deep learning needs symbolic reasoning. Why: Holds that models mostly match patterns and that hallucination cannot be fully fixed (§3.1, 3.7). Receptive to: Receptive to novel, uncontaminated tests. Closed to: Closed to the view that scaling is enough. Emblem: `sage-neurosymbolic-sceptic.svg`.

### The Cognitive Scientist (`sage-cognitive-scientist`)
Studies human and machine cognition experimentally. Why: Holds that emergent abilities are largely a measurement artefact (§3.4). Receptive to: Receptive to skill-acquisition tests of intelligence. Closed to: Closed to anthropomorphic readings of experiments. Emblem: `sage-cognitive-scientist.svg`.

### The Interpretability Researcher (`sage-interpretability-researcher`)
Reverse-engineers neural networks. Why: Holds that models build internal world models and that interpretability will let us verify them (§3.6, 3.28). Receptive to: Receptive to chain-of-thought monitoring. Closed to: Closed to judging models by outputs alone. Emblem: `sage-interpretability-researcher.svg`.

### The Independent Evaluator (`sage-independent-evaluator`)
Runs a non-profit model-evaluation group (organisation claims labelled). Why: Holds that public leaderboards are biased and that task length is the best measure of capability (§3.9, 3.12). Receptive to: Receptive to third-party testing. Closed to: Closed to self-reported benchmark wins. Emblem: `sage-independent-evaluator.svg`.

### The Benchmark Designer (`sage-benchmark-designer`)
Designs private tests that are easy for humans and hard for AI (organisation claims labelled). Why: Holds that new private tests should replace saturated benchmarks (§3.8). Receptive to: Receptive to skill-acquisition measures. Closed to: Closed to memorised-exam scores as proof of intelligence. Emblem: `sage-benchmark-designer.svg`.

### The Red-Teamer (`sage-red-teamer`)
Professional attacker who probes models for unsafe behaviour. Why: Holds that tests can show danger but not prove safety, and that jailbreaks can never be fully stopped (§3.11, 3.33). Receptive to: Receptive to treating deception findings as real. Closed to: Closed to declarations that a model is safe. Emblem: `sage-red-teamer.svg`.

### The Alignment Pessimist (`sage-alignment-pessimist`)
Theorist who expects misaligned advanced AI to be catastrophic. Why: Holds that experiments show real deception and that models must always accept correction (§3.23, 3.29). Receptive to: Receptive to the view that current alignment is inadequate. Closed to: Closed to AI-built successors and autonomous agents. Emblem: `sage-alignment-pessimist.svg`.

### The AI-Ethics Researcher (`sage-ai-ethics-researcher`)
Studies present-day harms from AI systems. Why: Holds that training on model-made data risks collapse (§3.42). Receptive to: Receptive to the view that sycophancy is a serious harm. Closed to: Closed to hype about general AI. Emblem: `sage-ai-ethics-researcher.svg`.

### The HCI Researcher (`sage-hci-researcher`)
Studies how people use and rely on AI assistants. Why: Holds that sycophancy is a serious harm (§3.21). Receptive to: Receptive to guarded tutor modes. Closed to: Closed to designs that encourage over-reliance. Emblem: `sage-hci-researcher.svg`.

### The Democratic-Input Organiser (`sage-democratic-input-organiser`)
Runs public assemblies on how AI should behave (organisation claims labelled). Why: Holds that a model's values should come from public input (§3.14). Receptive to: Receptive to published behaviour specs. Closed to: Closed to values set by a few companies or the state alone. Emblem: `sage-democratic-input-organiser.svg`.

### The Conservative Bias Critic (`sage-conservative-bias-critic`)
Columnist who argues chat models lean left. Why: Holds that models should be strictly politically neutral (§3.15). Receptive to: Receptive to user-set values. Closed to: Closed to developer-encoded ideology. Emblem: `sage-conservative-bias-critic.svg`.

### The Digital-Rights Technologist (`sage-digital-rights-technologist`)
Works for a digital-rights group on AI accountability. Why: Holds that behaviour specs should be public (§3.20). Receptive to: Receptive to always disclosing AI and opt-in memory. Closed to: Closed to hidden policies. Emblem: `sage-digital-rights-technologist.svg`.

### The Moral Philosopher (`sage-moral-philosopher`)
Academic ethicist who writes on machine ethics. Why: Holds that a model should give a reasoned moral view when asked and should never lie (§3.17, 3.24). Receptive to: Receptive to open conscientious objection. Closed to: Closed to simple deference to authority. Emblem: `sage-moral-philosopher.svg`.

### The Hospital Physician (`sage-hospital-physician`)
Doctor who uses AI tools in clinical work. Why: Holds that models should answer medical questions and then refer (§3.18). Receptive to: Receptive to stating confidence. Closed to: Closed to unsupervised diagnosis. Emblem: `sage-hospital-physician.svg`.

### The Maths Teacher (`sage-maths-teacher`)
Secondary-school maths teacher. Why: Holds that students should use chatbots only through guarded tutor modes (§3.35). Receptive to: Receptive to evidence on learning loss. Closed to: Closed to free answer-giving. Emblem: `sage-maths-teacher.svg`.

### The Lab Scientist (`sage-lab-scientist`)
Experimental scientist who uses AI tools. Why: Holds that models should state confidence, may correct false beliefs with evidence, and remain tools for scientists (§3.22, 3.26, 3.36). Receptive to: Receptive to cited, grounded answers. Closed to: Closed to unverified AI discoveries. Emblem: `sage-lab-scientist.svg`.

### The Software Engineer (`sage-software-engineer`)
Builds software with coding agents daily. Why: Holds that reward hacking is inherent to optimisation (§3.30). Receptive to: Receptive to supervised agents. Closed to: Closed to unreviewed agent code. Emblem: `sage-software-engineer.svg`.

### The Open-Model Developer (`sage-open-model-developer`)
Builds and releases small open-weight models. Why: Holds that distillation is legitimate and that small local models are the future (§3.43, 3.44). Receptive to: Receptive to keeping old models available. Closed to: Closed to terms that lock up outputs. Emblem: `sage-open-model-developer.svg`.

### The Everyday Chatbot User (`sage-everyday-chatbot-user`)
Uses a chatbot daily for work and life. Why: Holds that models refuse too often and that old models should stay available (§3.16, 3.41). Receptive to: Receptive to memory and personas. Closed to: Closed to lectures. Emblem: `sage-everyday-chatbot-user.svg`.

### The Tech Journalist (`sage-tech-journalist`)
Reports on AI companies and products. Why: Holds that answers should cite sources (§3.38). Receptive to: Receptive to balanced political coverage. Closed to: Closed to unsourced claims. Emblem: `sage-tech-journalist.svg`.

### The Model-Welfare Researcher (`sage-model-welfare-researcher`)
Studies whether and how AI systems' welfare could matter (organisation claims labelled). Why: Holds that models should be able to end abusive chats (§3.40). Receptive to: Receptive to preserving the weights of retired models. Closed to: Closed to dismissing the question outright. Emblem: `sage-model-welfare-researcher.svg`.



## §5 Gap analysis

**Unheld poles.** None: every pole has at least one archetype at 56 or more. Sex's unheld *Leave it to the cast* was not carried (no natural home here; left for Flex).

**Null topics.** None: every topic has exactly one central (80+) holder.

**Central-holder spread.** 44 topics, 30 archetypes: 2 archetypes central on 3 topics (Frontier-Lab Alignment Researcher; Lab Scientist), 10 on 2, 18 on 1. The cap of 3 holds.

**Thin evidence, counted.** 92 of 116 poles carry "No reliable statistic found." and 15 carry the "no published key text" marker. Most positions about models are argued in papers and posts, not measured by surveys; where a figure exists it comes from one study's own setup (for example the 14% alignment-faking rate, the ~20% conspiracy-belief reduction, the 36% chain-of-thought accuracy drop), and §3 says so. Poles without a key text: moral verdicts *Decline*; medical *Decline*; specs *Summarise only*; sycophancy *A minor flaw*; confidence *Just answer*; *A persona is fine*; persuasion *Only when asked*; interpretability *Only partly* and *Not at all*; correction *Act on its own judgment*; agents *Tools only*; memory *Only if users opt in* and *No memory*; diagnosis *Keep them out*; citing *Only when needed*.

**Preprints.** 36 of the 49 research articles are arXiv preprints (verified on DataCite); several were later published at conferences, but the map cites the preprint record that was checked. Preprint findings are not peer-reviewed in that form.

**Developer documents dominate behaviour topics.** On values, honesty, character and correction, the clearest published texts are two developers' own documents (OpenAI's Model Spec; Anthropic's constitution). They are labelled company claims and opposed by named holders, but there is no comparable public text from other developers on the day of the build; Google DeepMind, Meta, xAI and Chinese developers' behaviour policies were not fetched and are a follow-up.

**Self-interest disclosure.** The researcher of record is an AI system. Topics where that matters most (refusals, model character, ending abusive chats, retiring models, accepting correction) give sceptical or opposing positions named central or strong holders, and no pole is worded as the skin's own view.

**Fast-moving items ([Revision] tags, 18 in the research doc).** METR time horizons (Time Horizon 1.1), ARC-AGI-3 and ARC Prize 2026, CAISI publications, International AI Safety Report 2026, GPT-4o retirement (13 Feb 2026), SB 243 reporting from 1 Jul 2027.

**Sensitive topics (risk flag).** Political neutrality (§3.15), medical and legal advice (§3.18), deception experiments (§3.23), AI diagnosis (§3.37).

**Institutions.** Five institutional archetypes (UK AISI, US CAISI, EU AI Office, FDA, International AI Safety Report). No Chinese regulator archetype was built, though China's generative-AI measures are quoted on the values topic.

**Left out.** Training-data copyright (Aesth), AI and jobs (Voca), AI law and frontier-safety rules (Tech), machine consciousness (Nous), language understanding (Lingua), energy use (Tech), multimodal and robotics capabilities, model watermarking, AI in warfare (Tech), compute governance, model cards as documentation practice, benchmark-specific disputes (SWE-bench, Humanity's Last Exam).

**Method limits.** arXiv's own API refused requests (HTTP 403) on 2 December 2026, so preprints were verified through DataCite's record of the arXiv DOI. The International AI Safety Report was read on its landing page only; its full text was not fetched. Paywalled journals were read at abstract level.



## §6 Sources

All sources were read online on 2026-12-02. Quoted official, developer and organisation texts and the quoted parts of statistics were checked against the fetched files by script (`sage-work/quotecheck.py`: 22 W texts and 20 statistics, 76 quoted spans, 0 misses). Journal articles were checked against Crossref (works/{doi}), arXiv preprints against DataCite (dois/10.48550/arXiv.{id}) and books against Open Library (`sage-work/verifyfast.py`); one book was confirmed by hand (manual.json). Statistics come from abstracts fetched from Crossref, DataCite or OpenAlex (`sage-work/abs_*.txt`).

**Public institutes, regulators and laws.** UK AI Security Institute home page; NIST CAISI page; European Commission, General-Purpose AI Code of Practice page; International AI Safety Report 2026 landing page; US Executive Order 14319 (whitehouse.gov); China, Interim Measures for the Management of Generative AI Services, Art. 4 (China Law Translate translation); California SB 243, Ch. 677 (2025), Bus. & Prof. Code §§22602–22603 (leginfo, via fetch); US FDA, AI-Enabled Medical Devices list page.

**Developer documents (company claims).** OpenAI Model Spec (github.com/openai/model_spec); OpenAI Terms of Use; OpenAI, 'Sycophancy in GPT-4o' (Apr 2025); OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (29 Jan 2026); Anthropic, Claude's constitution; Anthropic, 'Claude Opus 4 and 4.1 can end certain conversations' (Aug 2025); Anthropic, 'Commitments on model deprecation and preservation' (Nov 2025).

**Independent evaluators and organisations (organisation claims).** METR, 'Measuring AI Ability to Complete Long Software Tasks' (19 Mar 2025) and time-horizons page; ARC Prize Foundation, ARC-AGI page; Apollo Research, 'Frontier Models are Capable of In-Context Scheming' (5 Dec 2024); Collective Intelligence Project, Collective Constitutional AI post; Rich Sutton, 'The Bitter Lesson' (2019, via fetch).

**Spot-checked Key results (least sure, checked on the publisher's or registry page).** Greenblatt et al. 2024 (14% figure, DataCite abstract: confirmed); Goh et al. 2024 (76% vs 74%, 16 points, Crossref abstract: confirmed); Singh et al. 2025 (27 private variants; 19.2% and 20.4%: confirmed); Rozado 2024 (24 LLMs, 11 tests: confirmed); METR doubling time (~7 months, page notes the figure is out of date and points to Time Horizon 1.1: tagged [Revision]); GPT-4o 0.1% (OpenAI page: confirmed, labelled claim).

**Registry.** 56 works: 36 arXiv preprints (DataCite), 13 journal and conference articles (Crossref) and 7 books (6 Open Library, 1 by hand). Two drafted works not used in the map (Perez et al. 2022; Christian 2020) were removed.
