# Tech archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 44-entry "a,b[,c]|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["saf","eth","acc","osd","lab","civ","pri","cop","sec","par","dev","hed","yth","fsp","tns","fct","css","adv","rep","grn","inc","btc","nat","ant","cat","eu","us","uk","aus","icrc"]
ID={k:"tec-"+v for k,v in dict(saf="ai-safety-researcher",eth="ai-ethics-researcher",acc="accelerationist-founder",osd="open-source-ai-developer",
    lab="frontier-lab-policy-lead",civ="civil-liberties-lawyer",pri="privacy-campaigner",cop="police-digital-lead",sec="security-cryptographer",
    par="smartphone-free-parent",dev="developmental-psychologist",hed="head-teacher",yth="teen-online-rights-advocate",fsp="free-speech-platform-founder",
    tns="trust-and-safety-lead",fct="fact-checker",css="computational-social-scientist",adv="small-business-marketer",rep="independent-repair-technician",
    grn="data-centre-climate-campaigner",inc="digital-inclusion-librarian",btc="bitcoin-advocate",nat="national-security-official",ant="antitrust-scholar",
    cat="catholic-technology-ethicist",eu="eu-digital-policy-officer",us="us-federal-technology-official",uk="uk-online-safety-official",
    aus="australian-esafety-official",icrc="icrc-weapons-adviser").items()}
DEF={2:((0,0),50),3:((0,0,0),50),4:((0,0,0,0),50)}
M=[
 {"eu":((88,30,-60),45),"eth":((75,-20,-70),50),"saf":((70,20,-50),55),"acc":((-70,10,79),35),"us":((-60,40,78),40),"lab":((30,70,20),60),"osd":((-30,60,50),55),"cat":((60,30,-40),55)}, #1 regulate
 {"saf":((90,10,-80),45),"eth":((-40,79,40),50),"acc":((-70,0,72),35),"lab":((60,50,-40),55),"css":((-10,60,40),70),"cat":((40,60,-10),60),"osd":((-40,50,60),55)}, #2 x-risk
 {"saf":((84,-60),45),"acc":((-79,78),35),"lab":((-30,70),55),"eth":((40,-10),55),"cat":((58,-20),55),"us":((-70,75),40),"grn":((50,0),55)}, #3 pause
 {"osd":((90,-60,20),50),"saf":((-50,75,40),50),"lab":((-10,60,74),60),"acc":((76,-40,10),45),"us":((60,0,30),55),"nat":((-30,70,30),45),"eth":((40,-10,50),60)}, #4 open weights
 {"lab":((82,-20),55),"saf":((78,-50),50),"us":((-50,79),40),"acc":((-60,70),35),"eth":((70,-30),55),"eu":((70,-40),50)}, #5 frontier laws
 {"eth":((82,40,-60),50),"eu":((40,75,-50),50),"acc":((-70,10,70),35),"us":((-40,40,66),45),"lab":((-30,65,20),55),"civ":((60,50,-30),55)}, #6 liability
 {"icrc":((88,30,-70),40),"cat":((79,20,-60),45),"nat":((-50,72,60),40),"us":((-40,65,58),40),"saf":((70,30,-50),50),"eth":((72,10,-60),50)}, #7 autonomous weapons
 {"pri":((90,-60),40),"eu":((79,-50),45),"adv":((-40,72),50),"us":((-30,65),45),"civ":((70,-20),55),"acc":((-50,60),40),"rep":((60,-20),55)}, #8 privacy law
 {"pri":((84,30,-70),40),"civ":((70,40,-50),50),"eu":((40,70,-30),50),"adv":((-60,40,75),45),"us":((-20,60,40),50),"inc":((50,60,-20),55)}, #9 data brokers
 {"sec":((92,-70,-50),40),"cop":((-50,79,40),45),"uk":((-30,72,65),45),"civ":((79,-60,-60),40),"par":((-10,40,74),50),"pri":((78,-60,-40),45),"eu":((20,60,40),50),"nat":((-20,70,30),45)}, #10 encryption
 {"civ":((79,20,-80),40),"pri":((75,30,-70),40),"cop":((-50,84,40),45),"uk":((-40,76,-10),50),"eu":((60,50,-60),50),"nat":((-40,60,50),45),"eth":((70,30,-60),50)}, #11 facial recognition
 {"pri":((79,40,-60),40),"adv":((-60,40,84),45),"eu":((30,76,-30),50),"civ":((60,50,-40),55),"acc":((-40,20,70),45),"css":((20,50,30),65)}, #12 behavioural ads
 {"civ":((90,-70),40),"pri":((79,-60),45),"sec":((75,-50),50),"cop":((10,62),50),"nat":((0,60),45),"yth":((70,-30),55)}, #13 nothing to hide
 {"fsp":((84,-40),45),"civ":((79,-30),50),"tns":((20,66),60),"par":((-20,65),50),"yth":((70,-10),55),"cop":((-30,60),50),"pri":((75,-20),50)}, #14 anonymity
 {"eu":((86,20,-50),45),"tns":((60,75,-30),60),"fsp":((-60,40,79),40),"us":((-50,60,70),40),"civ":((20,70,30),55),"par":((76,-10,-50),50),"uk":((79,0,-40),50)}, #15 moderation
 {"tns":((84,30,-60),55),"fsp":((79,-20,-60),45),"ant":((-10,75,40),55),"par":((-30,70,62),50),"civ":((76,10,-50),50),"eth":((20,66,20),55),"osd":((70,0,-40),55)}, #16 section 230
 {"fct":((90,20,-50),50),"fsp":((-50,72,60),45),"tns":((60,66,-20),60),"css":((40,60,0),70),"acc":((-40,40,60),45),"us":((-50,50,58),40)}, #17 fact-checks
 {"fsp":((-60,86),40),"tns":((72,-20),55),"eth":((68,-20),55),"civ":((30,40),60),"us":((-50,70),40),"fct":((60,-10),55)}, #18 deplatforming
 {"yth":((82,-20),55),"tns":((20,62),60),"adv":((-20,66),55),"css":((30,50),70),"par":((70,-20),55),"eu":((60,10),55)}, #19 feeds
 {"ant":((90,40,-60),50),"eu":((30,78,-40),50),"acc":((-60,-20,76),40),"us":((40,40,20),50),"adv":((-20,50,40),55),"osd":((60,40,-20),55)}, #20 big tech
 {"nat":((88,-60),40),"us":((79,-40),45),"yth":((-50,72),50),"fsp":((-40,70),45),"civ":((-40,68),50),"adv":((-30,60),50)}, #21 foreign apps
 {"par":((90,-60,70),40),"dev":((-40,79,20),60),"css":((-30,72,30),70),"hed":((60,-10,72),55),"uk":((40,-10,74),50),"aus":((70,-20,75),45),"yth":((-30,60,20),55)}, #22 teen mental health
 {"aus":((92,30,-60),40),"par":((79,20,-50),45),"dev":((-30,72,40),60),"uk":((30,74,-20),50),"yth":((-60,60,70),55),"fsp":((-60,20,64),45),"civ":((-50,50,60),50),"tns":((10,70,10),60)}, #23 minimum age
 {"uk":((88,-40),45),"aus":((78,-20),45),"par":((76,-30),50),"civ":((-50,79),45),"pri":((-40,76),45),"fsp":((-50,70),45),"us":((60,10),50)}, #24 age verification
 {"hed":((86,30,-60),45),"dev":((10,70,30),60),"par":((79,10,-60),45),"yth":((-50,50,70),55),"uk":((78,20,-50),50),"css":((20,60,20),70)}, #25 phones in schools
 {"dev":((40,84),60),"par":((78,-20),50),"hed":((60,20),55),"inc":((20,60),60),"yth":((-20,62),55)}, #26 screen time
 {"hed":((-20,82),50),"par":((-30,74),50),"acc":((66,-40),45),"osd":((60,-20),55),"inc":((62,-10),55),"dev":((10,60),60)}, #27 laptops
 {"par":((88,-60),40),"eth":((72,-20),55),"fsp":((-40,66),45),"acc":((-50,62),40),"yth":((50,10),55),"dev":((20,40),65),"tns":((30,50),55)}, #28 addictive design
 {"us":((88,-20),45),"par":((79,-20),50),"civ":((30,74),50),"fsp":((10,70),45),"eu":((76,-20),50),"pri":((60,40),55)}, #29 sexual deepfakes
 {"eu":((84,40,-50),50),"lab":((20,74,10),60),"osd":((-30,60,62),55),"acc":((-40,40,66),45),"fct":((70,50,-30),55),"saf":((65,40,-20),55)}, #30 AI labels
 {"fsp":((-60,88),40),"civ":((-40,79),45),"fct":((70,-10),55),"eth":((62,-10),55),"us":((-50,75),40),"eu":((60,-20),50)}, #31 gov pressure
 {"css":((-30,82),70),"par":((72,-20),50),"eth":((66,0),55),"dev":((-10,60),65),"fct":((60,20),55)}, #32 polarisation
 {"css":((82,40),70),"fct":((50,70),60),"eth":((30,72),55),"fsp":((70,-30),50),"eu":((40,66),55),"inc":((70,30),60)}, #33 misinformation
 {"civ":((-60,30,86),40),"eu":((79,20,-50),50),"uk":((30,70,-20),50),"pri":((-50,40,75),45),"inc":((60,30,-30),55),"adv":((10,60,0),55),"btc":((-50,20,70),45)}, #34 digital ID
 {"btc":((-70,20,90),40),"eu":((76,40,-60),50),"civ":((-40,72,10),50),"inc":((40,66,-40),55),"us":((-60,40,60),45),"acc":((-30,-10,66),45)}, #35 digital euro
 {"us":((82,-30),45),"btc":((79,-60),40),"eu":((-60,70),45),"grn":((-40,60),50),"acc":((60,-10),50)}, #36 bitcoin reserve
 {"uk":((82,-20),50),"sec":((40,62),55),"cop":((74,-10),50),"inc":((-20,62),55),"tns":((20,58),55)}, #37 ransom ban
 {"sec":((84,-20),50),"eu":((78,-30),50),"osd":((-20,66),55),"acc":((-40,70),45),"us":((20,50),50),"rep":((60,-10),55)}, #38 security duties
 {"eth":((-30,86),50),"civ":((-40,76),50),"inc":((-10,70),55),"us":((66,-10),45),"acc":((70,-30),45),"uk":((50,40),50)}, #39 algorithms public services
 {"rep":((92,-70),40),"pri":((60,-10),55),"grn":((78,-20),50),"eu":((76,-30),50),"acc":((-30,60),50),"nat":((-10,40),50),"inc":((70,-20),55)}, #40 repair
 {"grn":((-60,86,70),45),"acc":((79,-30,-70),35),"us":((78,-40,-70),40),"eth":((-20,60,62),55),"eu":((20,70,-20),55),"lab":((70,40,-50),50)}, #41 data centres
 {"inc":((90,-40),50),"eu":((75,-10),55),"acc":((-20,64),45),"btc":((-10,60),50),"cat":((70,-20),55),"rep":((66,-10),55)}, #42 digital divide
 {"acc":((84,-50),45),"eth":((-30,70),55),"saf":((20,60),60),"us":((70,-10),50),"css":((40,40),70)}, #43 self-driving
 {"cat":((-20,88,30),55),"acc":((79,-30,-70),35),"saf":((-40,50,72),50),"grn":((-50,40,66),50),"eth":((-30,60,60),55),"us":((76,10,-60),40),"eu":((10,70,0),55)}, #44 techno-optimism
]
assert len(M)==len(T),(len(M),len(T))
def a(k,name,about,me,why,openv,closed):
    r=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v,o=M[i].get(k,DEF[n]); assert len(v)==n,(k,i); r.append(",".join(str(x) for x in v)+f"|{o}")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
a("saf","The AI Safety Researcher","Works on alignment and evaluations of frontier models at a nonprofit lab.",
 "Get this right once; there may be no second try.",
 "Holds that extinction risk from AI is a global priority and that frontier training should pause until safety is shown (§3.2, 3.3).",
 "Receptive to safety-disclosure laws, keeping frontier weights closed and a treaty on autonomous weapons.",
 "Closed to racing ahead because rivals might.")
a("eth","The AI Ethics Researcher","Studies bias and accountability in deployed AI systems at a university.",
 "The harms are already here.",
 "Holds that AI developers should be strictly liable for harm and that humans must keep deciding in public services (§3.6, 3.39).",
 "Receptive to binding risk-based law, bans on police facial recognition and conditions on data centres.",
 "Closed to treating doom scenarios as the main AI problem.")
a("acc","The Accelerationist Founder","Venture-backed founder of an AI start-up and an advocate of rapid growth.",
 "Build, ship, scale.",
 "Holds that robotaxis should expand now (§3.43).",
 "Receptive to light-touch AI rules, building data centres fast, open weights and embracing technological acceleration.",
 "Closed to pausing frontier AI.")
a("osd","The Open-Source AI Developer","Maintains popular open-weight models and tools in a volunteer community.",
 "Code you can read is code you can trust.",
 "Holds that AI model weights should be released openly (§3.4).",
 "Receptive to voluntary standards, keeping Section 230 and labelling left to users.",
 "Closed to licensing that only large firms can meet.")
a("lab","The Frontier Lab Policy Lead","Heads public policy at a frontier AI developer; speaks for the company's published positions.",
 "Safety and capability together.",
 "Holds that large developers should publish safety frameworks and report incidents (§3.5).",
 "Receptive to staged model release, voluntary provenance labels and building compute quickly.",
 "Closed to strict developer liability.")
a("civ","The Civil Liberties Lawyer","Litigates privacy and free-speech cases for a civil-liberties organisation.",
 "Rights are not suspended online.",
 "Holds that privacy matters even with nothing to hide and opposes national digital ID (§3.13, 3.34).",
 "Receptive to banning police facial recognition, strong encryption, anonymity and narrow deepfake rules.",
 "Closed to government pressure on platforms.")
a("pri","The Privacy Campaigner","Files complaints against data-hungry firms under data-protection law.",
 "Your data, your rules.",
 "Holds that every country needs a comprehensive privacy law and that sales of personal data should be banned (§3.8, 3.9).",
 "Receptive to bans on surveillance ads, strong encryption and opposition to national digital ID.",
 "Closed to 'consent or pay'.")
a("cop","The Police Digital Lead","A senior officer responsible for digital investigations and facial recognition.",
 "Find the wanted, protect the public.",
 "Holds that police should use facial recognition under strict rules (§3.11).",
 "Receptive to lawful access to encrypted data and bans on ransom payments.",
 "Closed to an outright ban on biometric tools.")
a("sec","The Security Cryptographer","A cryptographer and security engineer who audits messaging systems.",
 "There is no door only the good guys can use.",
 "Holds that encryption must have no backdoors and that software makers need legal security duties (§3.10, 3.38).",
 "Receptive to privacy over surveillance and to paying ransoms only as a last resort.",
 "Closed to client-side scanning.")
a("par","The Smartphone-Free Parent","Organises local parents to delay smartphones and social media for their children.",
 "Childhood is not a product.",
 "Holds that social media is a major cause of teen mental-health decline and that platforms should be liable for addictive design (§3.22, 3.28).",
 "Receptive to under-16 bans, phone-free schools, age checks and strict screen limits.",
 "Closed to 'it is just a moral panic'.")
a("dev","The Developmental Psychologist","Researches children's media use and wellbeing with large datasets.",
 "Measure before you panic.",
 "Holds that for young children what they watch and with whom matters more than minutes (§3.26).",
 "Receptive to safe-by-design rules and to treating social-media effects as small.",
 "Closed to policy built on headlines.")
a("hed","The Head Teacher","Runs a state secondary school that went phone-free.",
 "Let children be present.",
 "Holds that phones should be banned for the whole school day and that classes should return to paper (§3.25, 3.27).",
 "Receptive to precaution on social media and to limits on screen time.",
 "Closed to more devices in class without evidence.")
a("yth","The Teen Online-Rights Advocate","A youth campaigner for young people's voice in online-safety law.",
 "Nothing about us without us.",
 "Holds that users should get chronological feeds by default (§3.19).",
 "Receptive to anonymity, leaving family choices to families and keeping access to popular apps.",
 "Closed to blanket bans that ignore young people's views.")
a("fsp","The Free-Speech Platform Founder","Runs a lightly moderated social platform.",
 "More speech, not less.",
 "Holds that anonymity must be protected, that leaders should never be deplatformed and that government pressure on platforms is censorship (§3.14, 3.18, 3.31).",
 "Receptive to minimal moderation, community notes and keeping Section 230.",
 "Closed to fact-check labels.")
a("tns","The Trust and Safety Lead","Directs content policy and enforcement at a large platform.",
 "Rules people can trust, enforced at scale.",
 "Holds that Section 230 should be kept because it protects moderation (§3.16).",
 "Receptive to platform-set rules, legal duties with due process and safer design for teens.",
 "Closed to repealing the liability shield.")
a("fct","The Fact-Checker","Edits a signatory fact-checking organisation.",
 "Check it before you share it.",
 "Holds that professional fact-checkers should label false claims (§3.17).",
 "Receptive to labelling AI content and to platform design changes against misinformation.",
 "Closed to platforms abandoning truth labels.")
a("css","The Computational Social Scientist","Runs large experiments on social media and political behaviour.",
 "Effects are smaller than the headlines.",
 "Holds that social media has little effect on polarisation and that misinformation is best fought by building people's reasoning (§3.32, 3.33).",
 "Receptive to treating teen-harm effects as small and to rigorous evaluation of policies.",
 "Closed to claims without experiments.")
a("adv","The Small-Business Marketer","Runs online advertising for a small retail business.",
 "Ads that find the right customer.",
 "Holds that targeted advertising should be kept (§3.12).",
 "Receptive to sector-based privacy rules, market-based data trade and ranked feeds.",
 "Closed to bans on targeting.")
a("rep","The Independent Repair Technician","Runs a phone and farm-equipment repair shop.",
 "If you can't fix it, you don't own it.",
 "Holds that the right to repair should be law (§3.40).",
 "Receptive to comprehensive privacy law, security duties for device makers and digital inclusion.",
 "Closed to software locks on parts.")
a("grn","The Data-Centre Climate Campaigner","Campaigns on the energy and water use of data centres.",
 "No compute without clean power.",
 "Holds that data centres should be built only with clean power and local consent (§3.41).",
 "Receptive to a pause on new projects, right to repair and slowing technology.",
 "Closed to 'build, baby, build'.")
a("inc","The Digital Inclusion Librarian","Runs digital-skills sessions at a public library.",
 "Nobody left offline.",
 "Holds that internet access should be an essential service (§3.42).",
 "Receptive to protecting cash, media literacy and human decisions in public services.",
 "Closed to digital-only services.")
a("btc","The Bitcoin Advocate","A long-time bitcoin holder and educator.",
 "Fix the money.",
 "Holds that private crypto should replace central bank money (§3.35).",
 "Receptive to a strategic bitcoin reserve and to avoiding digital ID.",
 "Closed to a central bank digital currency.")
a("nat","The National Security Official","A former intelligence official focused on technology competition.",
 "Data is a strategic asset.",
 "Holds that apps controlled by rival states should be sold or banned (§3.21).",
 "Receptive to regulated autonomous weapons, lawful access and keeping frontier weights closed.",
 "Closed to naive openness toward rival states.")
a("ant","The Antitrust Scholar","Law professor in the tradition that sees concentrated corporate power as a political problem.",
 "Curse of bigness.",
 "Holds that the largest tech firms should be broken up (§3.20).",
 "Receptive to reforming Section 230.",
 "Closed to 'scale is efficiency'.")
a("cat","The Catholic Technology Ethicist","Teaches Catholic social thought on technology; follows the Vatican's *Antiqua et Nova*.",
 "Technology at the service of the person.",
 "Holds that technology should be steered by human dignity and the common good (§3.44).",
 "Receptive to a ban on autonomous weapons, binding AI law and closing the digital divide.",
 "Closed to growth as the measure of progress.")
a("eu","The EU Digital Policy Officer","An official in the European Commission's digital directorate. Institutional archetype: follows the AI Act and AI Omnibus, the GDPR, the Digital Services and Digital Markets Acts, the Cyber Resilience Act, the Product Liability and Repair Directives, and the ECB's digital-euro plans.",
 "Trustworthy technology, one rulebook.",
 "Holds that AI should be governed by binding risk-based law, that platforms have legal moderation duties and that AI-made content must be labelled (§3.1, 3.15, 3.30).",
 "Receptive to comprehensive privacy law, gatekeeper rules, security duties, right to repair and a digital euro.",
 "Closed to self-regulation alone.")
a("us","The US Federal Technology Official","A career official applying current US federal technology policy. Institutional archetype: follows Executive Orders 14179 and 14365, America's AI Action Plan, the TAKE IT DOWN Act, the TikTok divestiture law and the Strategic Bitcoin Reserve.",
 "Lead the world in AI; protect Americans.",
 "Holds that sexual deepfakes should be crimes with 48-hour takedown and that the government should hold a bitcoin reserve (§3.29, 3.36).",
 "Receptive to light-touch AI rules, one national standard, building data centres fast and forcing the sale of rival-state apps.",
 "Closed to a patchwork of state AI laws.")
a("uk","The UK Online Safety Official","A UK government and regulator official. Institutional archetype: follows the Online Safety Act and Ofcom's age-assurance guidance, the Department for Education's statutory phone guidance, the Home Office facial-recognition framework and the ransomware proposals.",
 "Safer online, by design.",
 "Holds that adult sites must verify age and that public bodies should be barred from paying ransoms (§3.24, 3.37).",
 "Receptive to phone-free schools, safe-by-design duties, regulated facial recognition and lawful access.",
 "Closed to self-declaration as an age check.")
a("aus","The Australian eSafety Official","An official at Australia's eSafety Commissioner. Institutional archetype: follows the Online Safety Amendment (Social Media Minimum Age) Act and eSafety's published guidance.",
 "A delay, not a ban.",
 "Holds that under-16s should be kept off social media accounts (§3.23).",
 "Receptive to age checks and to precaution on teen mental health.",
 "Closed to leaving it all to parents.")
a("icrc","The ICRC Weapons Adviser","A legal adviser at the International Committee of the Red Cross. Institutional archetype: follows the ICRC's published position on autonomous weapon systems and international humanitarian law.",
 "Even wars have rules.",
 "Holds that States should adopt new legally binding rules on autonomous weapons (§3.7).",
 "Receptive to human control as a minimum.",
 "Closed to unpredictable weapons that target people.")
assert list(A)==[ID[k] for k in ORDER]
