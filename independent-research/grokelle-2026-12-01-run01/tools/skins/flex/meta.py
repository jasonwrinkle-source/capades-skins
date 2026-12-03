# Flex skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
# NOT fully blind: built after reading the FlexCapades app docs (owner access order 2026-12-02 05:06 CST). No Flex skin file read.
import os
META = dict(name="Flexcapades", skin="flexcapades", file_prefix="flex", id_prefix="flx", date="2026", title="Flexcapades",
 key_results=True,
 domain="The Flexcapades app itself: its features, flows and growth. How a new user starts; how ratings are asked and shown; how two people or a group compare; what the app's AI writes and how; how ratings and visits are stored, counted and shared; how the adult map is gated and how safety and limits are handled; and how the app is built, licensed, funded and grown.",
 meter="conviction",
 about="A map of the product arguments about Flexcapades: list or map first, the length of the first pass, hiding power tools, which topics come first, celebrations and accounts; fine sliders or labelled steps, one score or two, three- and four-sided questions, types or dimensions, flattering write-ups, imports and how a hard limit works; blind or full comparison, compatibility scores, similar or complementary matching, group profiles, whose limit governs a pair and links to outside communities; AI writing as core or add-on, own API keys, explicitness defaults, AI labels, AI-drafted negotiations and an AI-built app; device-only storage, anonymous counting, data inside shared images, sexual data as special, hiding by default, research surveys and one-tap delete; age checks, a separate adult app, app stores or the web, risk flags, a built-in safety check and hard limits in fiction; and funding, referral codes, open source, community skins, many maps or one, growth or depth, accessibility and translation.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). NOT fully blind: built last, after reading the app's own public docs (quick start, glossary, FAQ and guide) under the owner's access order; no Flex skin file (production JSON, samples, bibliography or earlier reconstruction) was opened. Positions are quoted in the words of the texts that set rules for apps like this one: the GDPR and the ePrivacy Directive, the UK Online Safety Act 2023 and Ofcom, the EU AI Act, W3C's WCAG 2.2, the US FTC Endorsement Guides, the Open Source Definition, SAG-AFTRA's intimacy-coordinator standards and Apple's App Review Guidelines (company rules, labelled). The app's own docs are quoted as the app's claims, labelled. Research works were verified online (Crossref, OpenAlex abstracts, DataCite, Open Library).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of product decisions for the Flexcapades app: bring them together and let them show where they agree and where they do not.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study or document each figure reflects, and name the key texts it rests on; say plainly when no reliable statistic exists.",
            "Quote regulators, standards bodies, unions and organisations in their own published words; label company rules, advocacy claims and the app's own docs as claims; treat experimental results as results of their stated setups.",
            "On age checks, a separate adult app, sexual data, hard limits, explicitness defaults, risk flags and built-in safety checks, give each side's own published wording where it exists, say where a side has no published text, and reach no verdict.",
            "Do not assume the app's current choices are right: every current feature described in its docs is one pole on the map, with holders against it.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, test or shared experience would it take for these holders to agree on the next product decision?"],
   "rigor":"At maximum depth, write at the standard of a careful product-research review: state each position precisely, cite the studies and documents, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real product decision: a design review of the first-run flow, a privacy review before adding sync, a store submission that was rejected, a planning call about funding, or a user-research session on comparison.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the decision, it does not make it."],
   "rigor":"At maximum depth, ground the setting in a concrete rule, text, study or app feature at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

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
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
from archetypes import ID, ORDER
_O=['<circle cx="32" cy="32" r="22" {F}/>', '<rect x="12" y="12" width="40" height="40" rx="4" {F}/>', '<path d="M32 8l24 44H8z" {F}/>', '<path d="M32 6l24 14v24L32 58 8 44V20z" {F}/>', '<path d="M8 32h48M32 8v48" {F}/>']
_I=['<circle cx="32" cy="32" r="6" {F}/>', '<path d="M22 32h20" {F}/>', '<path d="M24 24l16 16M40 24L24 40" {F}/>', '<path d="M20 40l12-16 12 16" {F}/>', '<path d="M24 32l6 6 10-12" {F}/>', '<rect x="26" y="26" width="12" height="12" {F}/>']
SHAPES={ID[k]:(_O[i%5]+_I[i//5]).format(F=F) for i,k in enumerate(ORDER)}
GLYPH_EXTRA = {}
