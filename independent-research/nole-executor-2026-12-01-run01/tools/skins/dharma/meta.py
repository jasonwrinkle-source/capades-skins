# Dharma skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
import os
META = dict(name="Dharmacapades", skin="dharmacapades", file_prefix="dharma", id_prefix="dha", date="2026", title="Dharmacapades",
 key_results=True,
 domain="Eastern religions, Dharmic and Taoic: faith-internal questions across Hindu, Buddhist, Jain, Sikh, Daoist, Confucian and Shinto traditions — self and rebirth, ultimate reality, scripture and lineage, duty and ethics, the boundaries of traditions, religion and the state, and ritual and modernity",
 meter="devotion",
 about="A map of the disagreements inside and between the Dharmic and Taoic traditions: whether there is a self that is reborn, whether rebirth is literal, how karma works, what liberation is, whether awakening is sudden, whether the deity is present in the image, who is the Sikh Guru today, who will recognise the next Dalai Lama, whether caste must be abolished, whether the faithful must be vegetarian, whether Shinto is a religion, what Hindutva means for Hinduism, whether conversion is a right, and whether ancestor rites help the dead. Rate your devotion to each view and meet those who see it differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Traditions are treated even-handedly and quoted in their own words: the Dalai Lama's 2011 and 2025 statements and the PRC Foreign Ministry's reply, the SGPC's Sikh Rehat Maryada, the constitutions of India, Sri Lanka and Japan, Indian and Japanese Supreme Court judgments, Ambedkar's 1956 vows, the 1928 Thai Sangha announcement and the UN's International Day of Yoga resolution. Survey figures come from Pew Research Center (India 2021, China 2023, global landscape 2025, US 2023) and Japan's Agency for Cultural Affairs; fast-moving items carry a *[Revision: …]* tag. Every Key-results citation was verified online (Crossref, Open Library, or by hand on library and publisher records); none is from memory. Sensitive topics — caste, Hindutva, conversion, cow protection, Sabarimala and the Dalai Lama's succession — set the official or primary wording of each side next to its published critics.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of the Dharmic and Taoic traditions: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the survey or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Quote each tradition, government and court in its own published words rather than inventing or paraphrasing its teaching; treat every tradition with equal respect and do not rank them.",
            "On caste, Hindutva, conversion, cow protection, temple entry and the Dalai Lama's succession, give each side's official or primary wording and its critics, and do not take a side.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what text, practice or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in religious studies: state each position precisely in the tradition's own terms, cite the numbers and their sources, give its strongest objection from within or outside the tradition, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: an interfaith gathering at a pilgrimage town, a monastery's council on ordination, a temple board hearing, a university seminar on Asian religions, a diaspora community centre's committee, or a shrine festival. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral and respectful of every tradition: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete text, rite, court case, statement or custom at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Eastern religions, Dharmic and Taoic: faith-internal questions across Hindu, Buddhist, Jain, Sikh, Daoist, Confucian and Shinto traditions, in seven areas — self, rebirth and liberation; ultimate reality and the sacred; scripture, lineage and authority; dharma, duty and ethics; where traditions begin and end; religion, state and nation; practice, ritual and modernity.

**Meter.** *Devotion*: how strongly a holder is committed to or rejects each position. Positive is for, negative is against.

**What counts as a position.** A stance that teachers, monastics, priests, scholars, reformers, community bodies or governments actually hold and publish within or about these traditions. Survey figures (Pew, the Agency for Cultural Affairs) and court rulings are evidence about positions, not positions.

**Stance of the skin.** The traditions seen from the monastery, the temple, the gurdwara, the shrine, the seminar room and the state office. No tradition, school or government is assumed to be right, and no tradition is ranked above another. Each is quoted in its own words.

**Boundaries with neighbouring skins.**
- Philos keeps general philosophy of religion: whether God exists, the arguments for God, the problem of evil, religious experience as evidence, faith and evidence, morality and God, and the general debate on religious pluralism. Dharma asks the faith-internal versions (for example, which Vedānta school is right about Brahman; how karma works).
- Nous keeps consciousness (*The Hard Problem*) and *Personal Identity*. Meditation as neuroscience and near-death experiences were dropped from Nous in its 2026-12-02 redo, and no skin now holds them as topics. Dharma keeps the doctrinal dispute over self and no-self.
- Fast keeps fasting, including religious fasts and the Jain practice of fasting unto death (sallekhanā).
- Fores keeps the Abrahamic faiths.
- Polis keeps law and electoral politics as policy; Dharma keeps the religious questions in court cases and state religious policy.
- Aesth keeps religious art as art.

**Carried over from Philos.** Philos had two unheld poles, and both are taken up here:
- *Coming into existence is a harm*, through the Buddhist and Jain diagnosis of birth as suffering (§3.6), held by the Theravāda Monk;
- *Never*, through Abhidharma Buddhism's claim that wholes never truly exist (§3.12, pole *Never (only parts are real)*), also held by the Theravāda Monk.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The Gurdwara Committee Official (following the SGPC's Rehat Maryada), The State Religious Affairs Official (following published PRC statements), The Shrine Association Priest and The Temple Board Trustee.

**Official and primary statements first.** On the Dalai Lama's succession, both the Dalai Lama's statements and the PRC Foreign Ministry are quoted. On caste, conversion, cow protection and temple entry, the Indian Constitution and Supreme Court are quoted. On Shinto, the Japanese Constitution and Supreme Court are quoted. On Buddhism in the state, the Sri Lankan Constitution is quoted. On women's ordination, the 1928 Thai Sangha announcement is quoted.

**Headline claims and their critiques.** Each headline claim is paired with a published critique, for example: rebirth research (Stevenson, Tucker) with Edwards; Hindutva's founding texts with Jaffrelot; the cow-protection directive with Jha's history; birth-based varṇa with Ambedkar and Dirks; modern yoga's claimed antiquity with Singleton; universalist pluralism with Malhotra; the Golden Urn with the Dalai Lama's own history of its use; astrology with Carlson's double-blind test.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "dha-advaita-teacher":f'<circle cx="32" cy="32" r="22" {F}/><circle cx="32" cy="32" r="4" {F}/>',
 "dha-vaishnava-devotee":f'<path d="M22 54V24c0-8 20-8 20 0v30M32 24v30" {F}/>',
 "dha-traditionalist-priest":f'<path d="M12 50h40M20 50l12-32 12 32M32 10v8" {F}/><circle cx="32" cy="8" r="3" {F}/>',
 "dha-hindu-reformer":f'<path d="M32 8v48M8 32h48M15 15l34 34M49 15L15 49" {F}/>',
 "dha-hindu-nationalist-organiser":f'<path d="M16 8v48M16 10l32 10-32 10" {F}/>',
 "dha-ambedkarite-buddhist":f'<circle cx="32" cy="32" r="22" {F}/><path d="M32 10v44M10 32h44M17 17l30 30M47 17L17 47" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "dha-theravada-monk":f'<path d="M14 46c4-14 32-14 36 0z" {F}/><path d="M24 46l-4 10h24l-4-10" {F}/>',
 "dha-tibetan-lama":f'<path d="M32 6l6 14h-12zM26 20h12l4 30H22z" {F}/><path d="M18 56h28" {F}/>',
 "dha-zen-teacher":f'<path d="M50 32a18 18 0 1 1-6-13" {F}/>',
 "dha-pure-land-priest":f'<path d="M10 40c8-10 14-10 22 0s14 10 22 0" {F}/><circle cx="32" cy="22" r="8" {F}/>',
 "dha-buddhist-modernist":f'<rect x="14" y="14" width="36" height="36" rx="18" {F}/><path d="M24 32h16" {F}/>',
 "dha-jain-ascetic":f'<path d="M32 56V28M20 28h24M32 8a10 10 0 0 1 0 20 10 10 0 0 1 0-20z" {F}/><path d="M24 40h16" {F}/>',
 "dha-gurdwara-committee-official":f'<circle cx="32" cy="32" r="12" {F}/><path d="M32 6v52M18 18c-8 8-8 20 0 28M46 18c8 8 8 20 0 28" {F}/>',
 "dha-confucian-scholar":f'<rect x="16" y="10" width="32" height="44" {F}/><path d="M22 20h20M22 30h20M22 40h20" {F}/>',
 "dha-daoist-priest":f'<circle cx="32" cy="32" r="22" {F}/><path d="M32 10a11 11 0 0 1 0 22 11 11 0 0 0 0 22" {F}/><circle cx="32" cy="21" r="2" {F}/><circle cx="32" cy="43" r="2" {F}/>',
 "dha-shrine-association-priest":f'<path d="M8 16h48M12 24h40M20 16v40M44 16v40" {F}/>',
 "dha-state-religious-affairs-official":f'<rect x="12" y="20" width="40" height="32" {F}/><path d="M8 20l24-12 24 12M22 30v14M32 30v14M42 30v14" {F}/>',
 "dha-temple-board-trustee":f'<path d="M32 6l14 18v32H18V24z" {F}/><path d="M26 56V40h12v16" {F}/>',
 "dha-rationalist-critic":f'<circle cx="28" cy="28" r="14" {F}/><path d="M38 38l16 16" {F}/>',
 "dha-historian-of-religion":f'<path d="M10 14h18c4 0 4 4 4 4v36c0-4-4-4-4-4H10zM54 14H36c-4 0-4 4-4 4v36c0-4 4-4 4-4h18z" {F}/>',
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
