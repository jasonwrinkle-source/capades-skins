# Sex skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion"; explicitness none.
import os
META = dict(name="Sexcapades", skin="sexcapades", file_prefix="sex", id_prefix="sex", date="2026", title="Sexcapades",
 key_results=True,
 domain="Intimacy, eroticism, BDSM and power exchange, as positions people hold: intimacy and desire; consent and negotiation; kink and BDSM; power exchange; relationship structures; sexual health as a practice; sex in culture; and positions and preferences (added 2026-12-02 as a directed correction). Non-explicit and adult-framed; mapped, never advised.",
 meter="conviction",
 about="A non-explicit, adult-framed map of the arguments about intimacy and erotic life: how desire works, mismatched desire, frequency and fantasy, pornography and compulsive sexual behaviour; consent law, enthusiastic and advance consent, consent as a defence to injury, condom removal and intimacy coordinators; whether kink is a disorder, safety frameworks, choking, kink at Pride, its origins and protection from discrimination; erotic power exchange, coercive control, feminism and submission, gendered scripts, professional domination and age gaps; monogamy, multi-partner recognition, hierarchy, opening relationships, asexuality and adultery; HPV, PrEP, HIV law, doxycycline and testing talk; sex education, sex-work law, dating apps, the sex recession, sexual grievance and sex-positive versus sex-critical feminism.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02), scoped to the guide registry's entry 'Intimacy, eroticism, BDSM, and power exchange'. Health bodies (WHO, NHS), UK statute (Domestic Abuse Act 2021, Serious Crime Act 2015), Spain's consent law and Crown Prosecution Service guidance are quoted in their own words; organisation and company views are labelled claims. Nothing here is health or sexual advice.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed, non-explicit round-table conversation among the holders on this map of intimacy, eroticism, kink and power exchange: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map; keep all language non-explicit and adult-framed.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study, ruling or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly where no reliable statistic exists.",
            "Quote health bodies, courts and legislatures in their own published words, label campaign-group and company statements as claims, and give no medical or personal health advice.",
            "On consent as a defence to injury, choking, coercive control, pornography, sex work and HIV law, give each side's own published wording and reach no verdict; never describe sexual acts or techniques.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, rule or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review in sexuality research, ethics and law: state each position precisely, cite the rulings, guidance and studies, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a non-explicit scene where the holders on this map meet over a real occasion: a sexuality-research conference panel, a kink community's consent workshop, a law-reform consultation on 'rough sex', a couples-therapy training day, or a film set's intimacy briefing.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral and non-explicit: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete bill, ruling, guideline or trial at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Intimacy, eroticism, BDSM and power exchange (guide registry entry, treated as authoritative): how desire works, consent and negotiation, kink and BDSM practice as an ethical and legal question, erotic power exchange, relationship structures, sexual health as a practice, and sex in culture. Non-explicit and adult-framed: no pole describes a sexual act or technique.

**Scope change.** A first draft built from the run's own notes/03 brief centred abortion, gender medicine and fertility. After the guide registry's scope was relayed (2026-12-02, 04:52 CST) those topics were removed; Polis and Tech hold most of that ground. Sixteen topics were kept from the first draft (pornography harm, compulsive sexual behaviour, consent-based rape law, monogamy, multi-partner recognition, asexuality, adultery, HPV, PrEP, HIV law, doxycycline, sex education, sex-work law, dating apps, the sex recession, sexual grievance); 25 are new. Sex-work law is the one peripheral law-and-politics topic kept.

**Mode: stance, and why.** The brief leaves the mode to the builder. Stance mode is used because every topic is a contested position on ethics, law, evidence or practice norms held with varying conviction. An activity mode (practices rated by how much a holder does or enjoys them) would need explicit content and would turn the map into a profile of sexual behaviour, so it was ruled out.

**Medical and health rule.** Health topics are mapped, never advised on. No pole is an instruction, dose or treatment recommendation. Health bodies are quoted in their own words.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**Stance of the skin.** No side is assumed right. Sensitive topics (consent as a defence to injury, choking, coercive control, pornography, sex work, HIV law, advance consent) are mapped with each side's wording and no verdict.

**Boundaries with neighbouring skins.**
- Polis keeps abortion, sex in equality law and hate-speech law; Tech keeps age verification, sexual deepfakes and platform speech; Bio keeps embryo and fertility science.
- Sex keeps compulsive sexual behaviour and whether kink is a disorder only. (When this skin was built, Nous held AI companions, mental disorder as a concept and psychedelic therapy. The 2026-12-02 Nous redo dropped them, so this run now leaves them unmodelled; see FIXES-2026-12-02.md.)
- Fores and Dharma keep religious teaching on sex and marriage; Quest keeps sexual content in games; Lingua keeps gender-inclusive language; Philos keeps the general philosophy of consent and autonomy.

**Carry-over.** Polis had no unheld poles; nothing was carried.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Three: The WHO Sexual Health Officer, The NHS Sexual-Health Commissioner and The Crown Prosecutor.

**Official statements first; claims labelled.** Where a health body, legislature or prosecutor has spoken it is quoted. Amnesty International is labelled as a claim; the Professional Dominatrix, Dating-App Product Lead, Sex-Worker Organiser, Nordic-Model Abolitionist and Domestic-Abuse Campaigner speak as labelled business or organisation claims.

**Directed correction, not blind (2026-12-02).** The category *Positions and Preferences* (§3.42–§3.47) was added after the owner approved a reviewer's ruling, relayed in FlexCapades docs/collaboration/INBOX/Grok.md and read at 05:37 CST on 2026-12-02. That entry said production Sex has a positions category. The six topics were then designed from the run's own research, without opening any production skin file. They are directed corrections, not blind work (INDEPENDENT-AUDIT, PROVENANCE). They are non-explicit: they map attitudes and preferences about positions, roles, talk and adaptation, and no pole describes how to do any act. Two archetypes were added for them: The Sex-Advice Columnist and The Pelvic-Health Physiotherapist.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
from archetypes import ID, ORDER
_O=['<circle cx="32" cy="32" r="22" {F}/>', '<rect x="12" y="12" width="40" height="40" rx="4" {F}/>', '<path d="M32 8l24 44H8z" {F}/>', '<path d="M32 56C10 40 8 22 20 14c6-4 12 0 12 6 0-6 6-10 12-6 12 8 10 26-12 42z" {F}/>', '<path d="M8 32h48M32 8v48" {F}/>']
_I=['<circle cx="32" cy="32" r="6" {F}/>', '<path d="M22 32h20" {F}/>', '<path d="M24 24l16 16M40 24L24 40" {F}/>', '<path d="M20 40l12-16 12 16" {F}/>', '<path d="M24 32l6 6 10-12" {F}/>', '<rect x="26" y="26" width="12" height="12" {F}/>']
SHAPES={ID[k]:(_O[i%5]+_I[i//5]).format(F=F) for i,k in enumerate(ORDER)}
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
