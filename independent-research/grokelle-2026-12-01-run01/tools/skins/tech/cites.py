# Tech: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by tech-work/verifyfast.py; 2 confirmed by hand in manual.json).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by tech-work/quotecheck.py).
import json, os, html, re
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        r=dict(MAN[k]); r["authors"]=[]
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti,doi=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",html.unescape(r.get("venue") or r.get("publisher") or ""))).strip(); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)

W={
# European Union
"aiact":"European Commission, AI Act page: 'The AI Act sets out a risk-based rules for AI developers and deployers regarding specific uses of AI' (sic); banned practices include 'social scoring' and 'real-time remote biometric identification for law enforcement purposes in publicly accessible spaces' (digital-strategy.ec.europa.eu)",
"aiomni":"European Commission, 'AI Omnibus enters into force' (27 Jul 2026): 'High-risk AI systems in Annex III : Rules apply starting 2 December 2027' (digital-strategy.ec.europa.eu) [Revision: AI Act timetable changed by Regulation (EU) 2026/1744]",
"aitime":"AI Act Service Desk (European Commission): 'The transparency requirements (Article 50) as well as the measures in support of innovation will apply as of 2 August 2026' (ai-act-service-desk.ec.europa.eu) [Revision: Omnibus grace period for marking AI-generated content]",
"gdpr5":"GDPR Art. 5(1) (legislation.gov.uk copy of Regulation (EU) 2016/679 as retained in UK law; EU wording of these clauses): personal data shall be 'processed lawfully, fairly and in a transparent manner' and 'limited to what is necessary in relation to the purposes for which they are processed'",
"edpbpay":"European Data Protection Board, Opinion on 'consent or pay' (Apr 2024): 'in most cases, it will not be possible for them to comply with the requirements for valid consent, if they confront users only with a choice between consenting to processing of personal data for behavioural advertising purposes and paying a fee' (edpb.europa.eu)",
"lawacc":"European Commission, roadmap on lawful access to data (24 Jun 2025): 'In 2026, the Commission will present a Technology Roadmap on encryption to identify and evaluate solutions that enable lawful access to encrypted data by law enforcement, while safeguarding cybersecurity and fundamental rights' (home-affairs.ec.europa.eu) [Revision: encryption roadmap due 2026]",
"dsa":"European Commission, Digital Services Act page: 'Platforms must respond to your reports and offer options to appeal their decisions' (digital-strategy.ec.europa.eu)",
"xfine":"European Commission (5 Dec 2025), first DSA fine, €120 million on X: the blue checkmark 'deceives users. This violates the DSA obligation for online platforms to prohibit deceptive design practices' (digital-strategy.ec.europa.eu)",
"dma":"European Commission, Digital Markets Act: 'Gatekeepers are large digital platforms providing so called core platform services, such as online search engines, app stores, messenger services' (digital-markets-act.ec.europa.eu)",
"pld":"European Commission, new Product Liability Directive (EU) 2024/2853: 'software is covered by the new directive, including applications, operating systems and AI-systems'; 'By 9 December 2026, EU Member States must transpose Directive (EU) 2024/2853' (single-market-economy.ec.europa.eu) [Revision: transposition deadline 9 Dec 2026]",
"cra":"European Commission, Cyber Resilience Act: 'The CRA addresses the inadequate level of cybersecurity in many products, and the lack of timely security updates' (digital-strategy.ec.europa.eu)",
"r2r":"European Commission, Directive on repair of goods (EU) 2024/1799: Member States had to 'apply from 31 July 2026'; it 'aims at promoting more sustainable consumption by increasing repair both within and outside the legal guarantee' (commission.europa.eu) [Revision: applies from 31 Jul 2026]",
"eudi":"European Commission, EU Digital Identity Wallet: 'Member States will make wallets available to every citizen, resident and business by the end of 2026' (commission.europa.eu) [Revision: wallet roll-out deadline end-2026]",
"ecbde":"European Central Bank: 'The digital euro would be a digital form of cash, issued by the central bank and available to everyone in the euro area'; 'potential first issuance of the digital euro during 2029, assuming the necessary EU legislation is adopted in the course of 2026' (ecb.europa.eu) [Revision: legislation pending]",
# United States
"eo14179":"Executive Order 14179 (23 Jan 2025): 'It is the policy of the United States to sustain and enhance America's global AI dominance in order to promote human flourishing, economic competitiveness, and national security' (whitehouse.gov)",
"eo14365":"Executive Order 14365, 'Ensuring a National Policy Framework for Artificial Intelligence' (11 Dec 2025): 'a minimally burdensome national standard — not 50 discordant State ones' (whitehouse.gov) [Revision: no federal preemption statute enacted as of Dec 2026]",
"aiplan":"White House, *America's AI Action Plan* (Jul 2025): 'we will continue to reject radical climate dogma and bureaucratic red tape'; 'While the decision of whether and how to release an open or closed model is fundamentally up to the developer, the Federal government should create a supportive environment for open models' (whitehouse.gov PDF)",
"nistrmf":"NIST, AI Risk Management Framework: 'intended for voluntary use and to improve the ability to incorporate trustworthiness considerations into the design, development, use, and evaluation of AI products, services, and systems' (nist.gov)",
"ntiaopen":"NTIA (Jul 2024), report on open-weight models: recommends the government 'refrain from immediately restricting the wide availability of open model weights in the largest AI systems' (ntia.gov)",
"s230":"47 U.S.C. §230(c)(1): 'No provider or user of an interactive computer service shall be treated as the publisher or speaker of any information provided by another information content provider' (law.cornell.edu)",
"moody":"US Supreme Court, *Moody v. NetChoice* (2024), syllabus: the First Amendment applies to compelled access 'if, though only if, the regulated party is engaged in its own expressive activity, which the mandated access would alter or disrupt' (supremecourt.gov)",
"murthy":"US Supreme Court, *Murthy v. Missouri* (2024), syllabus: 'Neither the individual nor the state plaintiffs have established Ar- ticle III standing' (sic, line-break hyphen) to enjoin government contacts with platforms (supremecourt.gov)",
"tiktok":"US Supreme Court, *TikTok Inc. v. Garland* (17 Jan 2025), per curiam: 'the challenged provisions do not violate petitioners' First Amendment rights' (supremecourt.gov)",
"fscpaxton":"US Supreme Court, *Free Speech Coalition v. Paxton* (2025), syllabus: Texas's age-verification law 'triggers, and survives, review under intermediate scru- tiny because it only incidentally burdens the protected speech of adults' (supremecourt.gov)",
"tida":"TAKE IT DOWN Act, Public Law 119-12 (2025), CRS summary: it 'prohibits the nonconsensual online publication of intimate visual depictions of individuals, both authentic and computer-generated'; 'Covered platforms must remove such depictions within 48 hours of notification' (uscodex.org copy; via fetch) [Revision: platform duties enforced from 19 May 2026]",
"sgadv":"US Surgeon General's Advisory (2023): 'there are ample indicators that social media can also have a profound risk of harm to the mental health and well-being of children and adolescents'; 'we do not yet have enough evidence to determine if social media is sufficiently safe for children and adolescents' (hhs.gov PDF; via fetch)",
"googrem":"US Department of Justice (Sep 2025): the court 'prohibited Google from entering or maintaining exclusive contracts relating to the distribution of Google Search, Chrome, Google Assistant, and the Gemini app' (justice.gov) [Revision: cross-appeals pending in 2026]",
"btcres":"White House fact sheet, Strategic Bitcoin Reserve (Mar 2025): 'Bitcoin, the original cryptocurrency, is referred to as “digital gold” because of its scarcity and security' (whitehouse.gov)",
"sb53":"Governor of California, signing SB 53 (29 Sep 2025): 'first-in-the-nation frontier AI safety legislation'; 'California has proven that we can establish regulations to protect our communities while also ensuring that the growing AI industry continues to thrive' (gov.ca.gov)",
"drop":"California Privacy Protection Agency, Delete Request and Opt-out Platform (DROP): 'You can tell data brokers to delete and not sell your personal information' (privacy.ca.gov)",
# United Kingdom and Australia
"ofcomage":"Ofcom (16 Jan 2025): 'Robust age checks are a cornerstone of the Online Safety Act'; 'methods including self-declaration of age and online payments which don't require a person to be 18 are not highly effective' (ofcom.org.uk; via fetch)",
"dfephones":"Department for Education, *Mobile phones in schools*: 'This guidance became statutory on 29 June 2026'; 'All schools should be mobile phone-free environments by default' (gov.uk) [Revision: statutory from 1 Sep 2026]",
"frtresp":"Home Office, 'Stronger laws for police using facial recognition technology' (2026): 'police use of facial recognition must be intelligence led and proportionate'; 'An independent watchdog will be created' (gov.uk) [Revision: framework to be legislated]",
"ransom":"UK Government response on ransomware (2025): proposal for 'A targeted ban on ransomware payments for all public sector bodies, including local government, and for owners and operators of critical national infrastructure'; 'The Government intends to continue to develop these measures' (gov.uk) [Revision: not yet legislated]",
"ukdid":"House of Commons Library, *Digital ID in the UK* (4 Sep 2026): 'The government has cancelled plans for a national digital ID scheme'; privacy groups cite 'data breaches, user profiling, surveillance, exclusion and function creep' (commonslibrary.parliament.uk; via fetch) [Revision: programme cancelled 21 Jul 2026]",
"esafety":"eSafety Commissioner (Australia): 'As of 10 December 2025, age-restricted social media platforms need to take reasonable steps to prevent Australians under the age of 16 from creating or keeping an account'; 'It's not a ban, it's a delay to having accounts' (esafety.gov.au; via fetch) [Revision: compliance investigations 2026]",
"robopm":"Prime Minister of Australia, on the Robodebt Royal Commission (2023): 'Robodebt was a crude and cruel mechanism, neither fair nor legal, and it made many people feel like criminals' (pm.gov.au)",
# International and standards bodies, declarations
"bletch":"Bletchley Declaration (Nov 2023): 'There is potential for serious, even catastrophic, harm, either deliberate or unintentional, stemming from the most significant capabilities of these AI models' (gov.uk)",
"iso42001":"ISO, ISO/IEC 42001: 'ISO/IEC 42001 is the world's first AI management system standard' (iso.org)",
"icrc":"International Committee of the Red Cross, position on autonomous weapons: 'ICRC recommends that States adopt new legally binding rules'; such systems 'select and apply force to targets without human intervention' (icrc.org)",
"armsctl":"Arms Control Today (Dec 2026, independent journal): 'A UN conference on autonomous weapons failed to adopt plans to negotiate binding restraints on such munitions during a meeting in Geneva Nov. 16-20' (armscontrol.org) [Revision: CCW talks continue]",
"unescophone":"UNESCO Global Education Monitoring Report: technology should be 'used in class only when it supports learning outcomes'; by end-2024 'bringing the total to 79 (or 40%)' of education systems with school smartphone bans (unesco.org)",
"whoscreen":"WHO (2019) guidelines for under-5s: 'For those aged 2 years, sedentary screen time should be no more than 1 hour; less is better' (who.int)",
"itu":"ITU, Facts and Figures 2025 (Nov 2025): '2.2 billion people remain offline' (itu.int) [Revision: annual]",
"iea":"IEA, *Energy and AI* (2025): data centres used 'around 415 terawatt hours (TWh), or about 1.5% of global electricity consumption in 2024'; IEA 2026 update: 'roughly doubling from 485 TWh in 2025 to 950 TWh in 2030' (iea.org) [Revision: IEA updates annually]",
"antiqua":"Dicastery for the Doctrine of the Faith, *Antiqua et Nova* (Jan 2025), on AI: guidelines 'to ensure that the development and use of AI uphold human dignity'; quoting the Holy See on autonomous weapons: 'LAWS can never be morally responsible subjects capable of complying with international humanitarian law' (vatican.va)",
# Companies and organisations (labelled claims)
"cais":"Organisation claim — Center for AI Safety statement (2023), signed by AI scientists and lab leaders: 'Mitigating the risk of extinction from AI should be a global priority alongside other societal-scale risks such as pandemics and nuclear war' (safe.ai)",
"flipause":"Organisation claim — Future of Life Institute open letter (22 Mar 2023): 'we call on all AI labs to immediately pause for at least 6 months the training of AI systems more powerful than GPT-4'; 'Such decisions must not be delegated to unelected tech leaders' (futureoflife.org)",
"metaopen":"Company claim — Meta CEO Mark Zuckerberg, 'Open Source AI Is the Path Forward' (Jul 2024): 'my view is that open source AI will be safer than the alternatives' (about.fb.com)",
"metams":"Company claim — Meta, 'More Speech and Fewer Mistakes' (Jan 2025): 'in the US, we are ending our third party fact-checking program and moving to a Community Notes model' (about.fb.com)",
"obtrump":"Oversight Board (Meta-funded, independent) decision on Donald Trump (May 2021): upheld the suspension but rejected 'the indeterminate and standardless penalty of indefinite suspension' (oversightboard.com)",
"appleadp":"Company claim — Apple support note: 'We are deeply disappointed that our customers in the UK will no longer have the option to enable Advanced Data Protection' (support.apple.com) [Revision: UK ADP status]",
"c2pa":"Organisation claim — C2PA: 'Content Credentials function like a nutrition label for digital content' (c2pa.org)",
"waymo":"Company claim — Waymo Safety Impact hub: 'Through June 2026, Waymo has driven 271.3M rider-only miles without a human driver' (waymo.com) [Revision: updated quarterly]",
"a16z":"Company claim — Marc Andreessen, 'The Techno-Optimist Manifesto' (a16z, 2023): 'We believe growth is progress'; 'We believe not growing is stagnation' (a16z.com)",
"sfc":"Organisation claim — Smartphone Free Childhood: families 'delaying smartphones until 14 and social media until 16, together' (smartphonefreechildhood.co.uk)",
"laverdict":"BBC News report (Mar 2026) on the Los Angeles verdict: 'Jurors found that Meta, which owns Instagram, Facebook and WhatsApp, and Google, owner of YouTube, intentionally built addictive social media platforms that harmed the 20-year old's mental health'; 'Meta and Google said they disagreed with the verdict and intended to appeal' (bbc.com) [Revision: on appeal]",
"tiktokjv":"CNN Business report (22 Jan 2026) on the closed TikTok deal: '19.9% will be retained by ByteDance' (cnn.com) [Revision: joint venture]",
}
