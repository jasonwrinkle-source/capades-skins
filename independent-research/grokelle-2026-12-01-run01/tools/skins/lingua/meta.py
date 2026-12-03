# Lingua skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Linguacapades", skin="linguacapades", file_prefix="lingua", id_prefix="lingua", date="2026", title="Linguacapades",
 key_results=True,
 domain="language and linguistics: language, mind and origins, meaning, grammar and theory, correctness and change, language policy and rights, translation and technology, and identity, power and speech",
 meter="usage",
 about="A map of the live disagreements about language: whether grammar is innate, whether language shapes thought, whether language models understand, whether usage should be prescribed or described, whether singular they and gender-inclusive forms belong in standard usage, whether countries should have official languages and language tests, how endangered and minority languages should be protected, whether deaf children should sign from birth, whether machines will replace translators, and who owns English. Rate your usage and meet people who speak differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time, preferring official and organiser sources (Ethnologue, the Federal Register, the Home Office, the Department for Education, Statistics Canada, UNESCO, the Académie française, the Council for German Orthography) over company claims, which are labelled. Each pole carries a *Key results* line naming the works, papers or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6). Linguistics is partly a humanities field: many poles have no reliable statistic, and say so.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the stances recorded on this map of language and linguistics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date or report each figure reflects, and name the key works, rulings or reports it rests on; say plainly when no reliable statistic exists.",
            "Where an institution has an official position (an academy, a language-policy office, a government, a court), quote or paraphrase it faithfully rather than inventing one.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what study, corpus, ruling, policy or community decision would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in linguistics: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what evidence would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real language occasion — a language academy's dictionary session, a national language-policy consultation, a school curriculum review, a translation-industry conference, a revitalisation summit or a style-guide editorial meeting — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete word, ruling, law, test, dataset or teaching decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Language and linguistics: language, mind and origins; meaning, grammar and theory; correctness and change; language policy and rights; translation and technology; and identity, power and speech.

**Meter.** *Usage*: how strongly a holder favours or rejects each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that linguists, psycholinguists, philosophers of language, computational linguists, lexicographers, academies, language-policy officials, translators, teachers, Deaf and Indigenous advocates or integration officials actually hold and argue for. Facts (a census figure, an error rate, a ruling) are not positions; what they mean and what should be done are.

**Stance of the skin.** Language seen from the field site, the lab, the classroom, the dictionary office, the translation desk and the community: disputes are mapped evenly, without assuming that any school, variety, technology or policy is right.

**Boundaries with neighbouring skins.** Lingua owns meaning, reference, grammar, language change, translation, language policy and language technology as a language question. The interpretation of artworks and literary value (intention, the death of the author) stay in Aesth; AI art and copyright stay in Aesth. Mind and consciousness in general, including whether machines are conscious, go to Nous; Lingua asks only whether language models understand language. Metaphor as cognition is here; metaphor in art criticism stays in Aesth. General philosophy (realism, value theory) goes to Philos; free speech and hate-speech law go to Polis; AI in daily life goes to Tech. Statistical method stays in Praxi.

**Carried over from Aesth.** Aesth had no unheld pole, so nothing is carried over. Lingua has no unheld pole either.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The Language Academy Member, The National Language-Policy Officer, The Dictionary Editor and The Integration Policy Adviser.

**Official and organiser statements first.** On the sensitive topics (gender-inclusive language, an official national language, sign language and deaf children, language tests, technology for small languages, slurs) the bodies involved are given in their own words: the Académie française, the Council for German Orthography, Executive Order 14224, the Home Office, the World Federation of the Deaf and the CARE Principles. Meta's NLLB figures are labelled as company claims.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the works, papers, reports or rulings that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "lin-generative":f'<path d="M32 8v14M32 22L16 40M32 22l16 18M16 40l-8 14M16 40l8 14M48 40l-8 14M48 40l8 14" {F}/>',
 "lin-usage-based":f'<path d="M8 48c8-20 16-20 24 0s16 20 24 0" {F}/><path d="M8 24c8-10 16-10 24 0s16 10 24 0" {F}/>',
 "lin-field-typologist":f'<circle cx="32" cy="32" r="22" {F}/><path d="M10 32h44M32 10c-10 12-10 32 0 44M32 10c10 12 10 32 0 44" {F}/>',
 "lin-psycholinguist":f'<path d="M24 8h16M28 8v16L14 52h36L36 24V8" {F}/><path d="M20 40h24" {F}/>',
 "lin-nlp-researcher":f'<rect x="14" y="14" width="36" height="36" rx="4" {F}/><path d="M22 26h20M22 32h14M22 38h18" {F}/>',
 "lin-philosopher":f'<path d="M10 40c0-12 10-20 22-20s22 8 22 20H10z" {F}/><path d="M32 20V8M24 50h16" {F}/>',
 "lin-sociolinguist":f'<circle cx="20" cy="24" r="8" {F}/><circle cx="44" cy="24" r="8" {F}/><path d="M8 54c2-10 22-10 24 0M32 54c2-10 22-10 24 0" {F}/>',
 "lin-academy":f'<path d="M6 22L32 8l26 14zM12 22v26M24 22v26M40 22v26M52 22v26M6 54h52" {F}/>',
 "lin-language-policy":f'<path d="M14 8v48M14 10h34l-8 10 8 10H14" {F}/>',
 "lin-dictionary-editor":f'<path d="M12 10h30a6 6 0 0 1 6 6v38H18a6 6 0 0 1-6-6z" {F}/><path d="M18 46h30M22 20h18M22 28h14" {F}/>',
 "lin-usage-columnist":f'<path d="M12 52l6-18 26-26 12 12-26 26zM18 34l12 12" {F}/><path d="M8 58h20" {F}/>',
 "lin-translator":f'<path d="M8 14h22v16H18l-6 6v-6H8zM34 30h22v16h-4v6l-6-6H34z" {F}/>',
 "lin-revitaliser":f'<path d="M32 58V30M32 30c-14 0-20-10-20-20 12 0 20 8 20 20zM32 36c12 0 18-8 18-18-10 0-18 6-18 18z" {F}/>',
 "lin-deaf-advocate":f'<path d="M22 54V26a4 4 0 0 1 8 0v14V16a4 4 0 0 1 8 0v24V22a4 4 0 0 1 8 0v18c0 10-6 14-14 14z" {F}/>',
 "lin-language-teacher":f'<rect x="8" y="10" width="48" height="32" {F}/><path d="M16 22h20M16 30h28M24 42l-6 14M40 42l6 14" {F}/>',
 "lin-localisation":f'<circle cx="32" cy="32" r="22" {F}/><path d="M18 26l8 6-8 6M34 40h12" {F}/>',
 "lin-integration":f'<path d="M10 54V30l22-18 22 18v24z" {F}/><path d="M26 54V38h12v16" {F}/>',
}
GLYPH_EXTRA = {
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "speech":"M4 4h16v11H9l-5 4z",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
}
