# Tech skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="Techcapades", skin="techcapades", file_prefix="tech", id_prefix="tec", date="2026", title="Techcapades",
 key_results=True,
 domain="Technology and digital life: AI rules and risks; privacy and data; platforms and speech; children, screens and wellbeing; truth, fakes and elections; the digital state and security; and living with machines",
 meter="conviction",
 about="A map of the arguments about technology and digital life: how to regulate AI, extinction risk, pausing frontier AI, open or closed models, frontier safety laws, liability and autonomous weapons; privacy law, data brokers, encryption, police facial recognition, targeted ads, 'nothing to hide' and anonymity; content moderation, Section 230, fact-checks, deplatforming, feeds, breaking up Big Tech and foreign-owned apps; social media and teen mental health, minimum ages, age checks, phones in schools, screen time, laptops in class and addictive design; sexual deepfakes, AI labels, government pressure on platforms, polarisation and misinformation; digital ID, the digital euro and cash, bitcoin reserves, ransom payments, software security and algorithms in public services; right to repair, data-centre energy, the digital divide, self-driving cars and techno-optimism. Rate your conviction on each view and meet those who see it differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the bodies that set the rules of digital life: the European Commission on the AI Act and AI Omnibus, the GDPR, DSA, DMA, Cyber Resilience Act and repair and product-liability directives; the European Data Protection Board; the ECB; US executive orders 14179 and 14365, America's AI Action Plan, NIST, Section 230, the TAKE IT DOWN Act and Supreme Court opinions (*Moody*, *Murthy*, *TikTok*, *Free Speech Coalition*); the US Surgeon General; California's SB 53 and DROP; Ofcom, the Department for Education and the Home Office; Australia's eSafety Commissioner; ISO, UNESCO, WHO, ITU, IEA and the ICRC; and the Vatican's *Antiqua et Nova*. Company and organisation claims (Meta, Apple, Waymo, a16z, the Future of Life Institute, the Center for AI Safety, C2PA, Smartphone Free Childhood) are labelled as claims. Research is cited from works verified online.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of technology and digital life: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study, survey or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Quote laws, regulators, courts, standards bodies and international bodies in their own published words, and label company and organisation figures as claims.",
            "On encryption and child protection, autonomous weapons, social media and teen mental health, minimum ages and age checks, addictive design, sexual deepfakes, deplatforming, government pressure on platforms, foreign-owned apps, digital ID and algorithms in public services, give each side's official or primary wording and its critics, and do not take a side.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, rule or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in technology policy: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a parliamentary committee on online safety, a school governors' meeting on phones, a regulator's public hearing on AI rules, a town meeting on a proposed data centre, a UN side event on autonomous weapons, or a platform's policy council. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete law, ruling, guidance, consultation or project at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Technology and digital life: how AI should be governed and how dangerous it is, who controls personal data, how platforms handle speech, what screens and social media do to children, how societies defend truth against fakes, how states use digital identity, money and automation and defend against cyber attack, and how people live with machines day to day (repair, energy, access, driverless cars, and attitudes to technological progress).

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance that researchers, engineers, companies, campaigners, parents, teachers, police, regulators, courts, governments, standards bodies, international bodies or churches actually hold and publish about technology. Survey, trial and usage figures are evidence about positions, not positions.

**Stance of the skin.** Technology seen from the lab, the start-up, the platform's policy team, the courtroom, the regulator's desk, the classroom, the kitchen table and the repair bench. No side is assumed right. Rules are quoted in their own words, and where official texts conflict they are given side by side (for example the EU AI Act beside US Executive Orders 14179 and 14365; the EU's lawful-access roadmap beside Apple's statement on Advanced Data Protection; the US Surgeon General beside Orben and Przybylski). Company and organisation figures are labelled as claims. Fast-moving rules and figures carry [Revision] tags.

**Boundaries with neighbouring skins.**
- Voca keeps AI as it meets jobs (will AI take jobs, using AI at work, algorithmic hiring and NYC Local Law 144, responding to automation) and workplace monitoring. Tech has no topic on employment.
- Nous keeps AI consciousness and welfare (*Could AI Be Conscious?*, *AI Welfare*). Chatbots' feeling-claims, AI companions, brain-computer interfaces, neurorights and mental health as a field were dropped from Nous in its 2026-12-02 redo, and no skin now holds them as topics. Tech's teen-mental-health topic asks only about social media as a cause.
- Lingua keeps whether LLMs understand language and machine translation; Aesth keeps AI art and training-data copyright; Theori keeps AI proving theorems; Quest keeps AI in tabletop games.
- Praxi keeps statistics and modelling as methods (including census differential privacy, voting methods and post-quantum cryptography as statistics); Tech's encryption topic is about lawful access, not cryptographic method.
- Matter keeps applied physics and devices (including RF exposure); Simul keeps simulation and HPC as methods; Chem keeps batteries and e-waste chemistry.
- Polis (later) keeps elections, hate-speech law, tax and welfare as macro policy; Tech keeps the digital tools and platforms through which these are argued.

**Carry-over.** Voca had no unheld poles; nothing was carried.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (2 at 3, 10 at 2, 18 at 1).

**Institutional archetypes.** Five: The EU Digital Policy Officer (AI Act and AI Omnibus, GDPR, DSA, DMA, Cyber Resilience Act, Product Liability and Repair Directives, ECB digital-euro plans), The US Federal Technology Official (Executive Orders 14179 and 14365, America's AI Action Plan, the TAKE IT DOWN Act, the TikTok divestiture law, the Strategic Bitcoin Reserve), The UK Online Safety Official (Online Safety Act and Ofcom guidance, DfE statutory phone guidance, Home Office facial-recognition framework, ransomware proposals), The Australian eSafety Official (social media minimum age) and The ICRC Weapons Adviser (ICRC position on autonomous weapons).

**Official statements first; company claims labelled.** Where an official body has spoken it is quoted. Meta's open-source and fact-checking posts, Apple's ADP note, Waymo's safety hub, a16z's manifesto, the Future of Life Institute's pause letter, the Center for AI Safety statement, C2PA and Smartphone Free Childhood are labelled as company or organisation claims. Where no official text states a position, the Key results line says so.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "tec-ai-safety-researcher":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "tec-ai-ethics-researcher":f'<path d="M32 8v48M14 18h36M14 18l-8 16h16zM50 18l-8 16h16z" {F}/>',
 "tec-accelerationist-founder":f'<path d="M32 6c10 8 12 22 8 34H24c-4-12-2-26 8-34zM24 40l-8 10h8M40 40l8 10h-8M28 50l4 8 4-8" {F}/>',
 "tec-open-source-ai-developer":f'<path d="M22 20l-12 12 12 12M42 20l12 12-12 12M36 14l-8 36" {F}/>',
 "tec-frontier-lab-policy-lead":f'<rect x="14" y="14" width="36" height="36" {F}/><path d="M22 6v8M32 6v8M42 6v8M22 50v8M32 50v8M42 50v8M24 32h16" {F}/>',
 "tec-civil-liberties-lawyer":f'<path d="M32 8l6 14 16 2-12 10 4 16-14-8-14 8 4-16-12-10 16-2z" {F}/>',
 "tec-privacy-campaigner":f'<path d="M18 30h28v24H18zM22 30v-8a10 10 0 0 1 20 0v8M32 40v6" {F}/>',
 "tec-police-digital-lead":f'<path d="M32 6l22 8-4 22c-2 10-10 16-18 20-8-4-16-10-18-20l-4-22z" {F}/><circle cx="32" cy="30" r="6" {F}/>',
 "tec-security-cryptographer":f'<circle cx="22" cy="32" r="10" {F}/><path d="M32 32h24M48 32v8M54 32v6" {F}/>',
 "tec-smartphone-free-parent":f'<rect x="22" y="10" width="20" height="36" rx="3" {F}/><path d="M12 52L52 12" {F}/>',
 "tec-developmental-psychologist":f'<circle cx="32" cy="20" r="8" {F}/><path d="M18 56c0-12 6-22 14-22s14 10 14 22M10 42h8M46 42h8" {F}/>',
 "tec-head-teacher":f'<path d="M8 24l24-12 24 12-24 12zM18 30v12c8 6 20 6 28 0V30" {F}/>',
 "tec-teen-online-rights-advocate":f'<path d="M12 28h10l20-14v36L22 36H12zM48 24c4 4 4 12 0 16" {F}/>',
 "tec-free-speech-platform-founder":f'<path d="M10 10h44v30H26l-12 10V40h-4z" {F}/><path d="M20 22h24M20 30h16" {F}/>',
 "tec-trust-and-safety-lead":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M22 30h20" {F}/>',
 "tec-fact-checker":f'<circle cx="26" cy="26" r="14" {F}/><path d="M36 36l18 18M20 26l4 4 8-8" {F}/>',
 "tec-computational-social-scientist":f'<circle cx="16" cy="44" r="5" {F}/><circle cx="32" cy="20" r="5" {F}/><circle cx="48" cy="40" r="5" {F}/><path d="M20 40l9-16M36 22l9 14M21 44h22" {F}/>',
 "tec-small-business-marketer":f'<path d="M10 54V26l22-14 22 14v28zM24 54V38h16v16" {F}/>',
 "tec-independent-repair-technician":f'<path d="M44 8a12 12 0 0 0-12 16L10 46l8 8 22-22a12 12 0 0 0 16-12l-8 4-6-6z" {F}/>',
 "tec-data-centre-climate-campaigner":f'<path d="M14 54C14 30 28 16 52 12c-2 24-14 40-38 42zM14 54l20-20" {F}/>',
 "tec-digital-inclusion-librarian":f'<path d="M8 12h20v40H8zM36 12h20v40H36zM28 52h8" {F}/>',
 "tec-bitcoin-advocate":f'<circle cx="32" cy="32" r="22" {F}/><path d="M26 18v28M26 20h10a6 6 0 0 1 0 12H26M26 32h12a7 7 0 0 1 0 14H26M30 14v6M30 46v6" {F}/>',
 "tec-national-security-official":f'<circle cx="32" cy="32" r="22" {F}/><path d="M10 32h44M32 10c-8 8-8 36 0 44M32 10c8 8 8 36 0 44" {F}/>',
 "tec-antitrust-scholar":f'<path d="M8 56h48M12 50h40M16 50V26M26 50V26M38 50V26M48 50V26M8 26h48L32 10z" {F}/>',
 "tec-catholic-technology-ethicist":f'<path d="M32 6v24M22 14h20" {F}/><path d="M14 56c0-12 8-20 18-20s18 8 18 20M24 46h16" {F}/>',
 "tec-eu-digital-policy-officer":f'<circle cx="32" cy="32" r="20" {F}/><path d="M32 14l2 4h4l-3 3 1 4-4-2-4 2 1-4-3-3h4zM32 40l2 4h4l-3 3 1 4-4-2-4 2 1-4-3-3h4z" {F}/>',
 "tec-us-federal-technology-official":f'<path d="M8 10h48v34H8zM8 20h48M8 30h48M18 44v12M46 44v12" {F}/>',
 "tec-uk-online-safety-official":f'<rect x="10" y="12" width="44" height="30" {F}/><path d="M4 50h56M26 26l4 4 8-8" {F}/>',
 "tec-australian-esafety-official":f'<path d="M32 8l20 8v14c0 12-8 20-20 26-12-6-20-14-20-26V16z" {F}/><path d="M32 20v16M32 42v2" {F}/>',
 "tec-icrc-weapons-adviser":f'<path d="M26 10h12v16h16v12H38v16H26V38H10V26h16z" {F}/>',
}
GLYPH_EXTRA = {
 "check":"M4 12l5 5L20 6",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "column":"M4 6l8-3 8 3zM6 6v13M10 6v13M14 6v13M18 6v13M3 21h18",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "dna":"M7 3c0 6 10 6 10 12S7 21 7 21M17 3c0 6-10 6-10 12s10 6 10 6M8 7h8M8 17h8",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "hole":"M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0M3 12c2-5 16-5 18 0M3 12c2 5 16 5 18 0",
 "infinity":"M12 12c-2-3-6-4-8-2s0 6 3 5 3-2 5-3 3-4 6-5 5 3 3 5-6 1-8-2",
 "lambda":"M7 4l10 16M12 11l-5 9",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "speech":"M4 4h16v11H9l-5 4z",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "venn":"M9 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0M15 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0",
 "vote":"M4 12l5 5L20 6M3 21h18",
}
