# Fores skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
import os
META = dict(name="Forescapades", skin="forescapades", file_prefix="fores", id_prefix="for", date="2026", title="Forescapades",
 key_results=True,
 domain="Abrahamic faiths: faith-internal questions across Jewish, Christian, Muslim, Bahá'í, Druze and Samaritan traditions — God, prophecy and scripture; authority, leadership and worship; salvation and the last things; gender, sexuality and family; membership and boundaries; land, holy places and public life; and institutions and modern life",
 meter="fidelity",
 about="A map of the disagreements inside and between the Abrahamic faiths: whether God is triune, who Jesus was, whether prophecy has ended, whether the Bible is inerrant and the Qur'an created, whether the Oral Torah is from Sinai, who succeeded the Prophet, whether jurists should rule, whether outsiders can be saved, whether hell is eternal, who may be ordained, how to treat same-sex couples, who is a Jew, a Christian or a Muslim, what to do about apostasy and blasphemy, who may pray on the Temple Mount, how to define antisemitism and hostility to Muslims, how to handle clergy abuse and whether bank interest is riba. Rate your fidelity to each view and meet those who see it differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Traditions are treated even-handedly and quoted in their own words: Vatican II and later Holy See documents, the Catechism, the Westminster Confession, the Chicago Statement, the Lausanne Covenant and Cape Town Commitment, the Baptist Faith and Message, Latter-day Saint scripture, the Qur'an (Khattab translation) and Bukhari, the Amman Message and Marrakesh Declaration, Al-Azhar, Egypt's Dar al-Ifta and the OIC Fiqh Academy, the constitutions of Iran and Pakistan, the Mishnah, Talmud and CCAR resolutions, the Orthodox Union, the Universal House of Justice, Kairos Palestine, Israel's Chief Rabbinate and Jordan's Foreign Ministry on the holy sites, the IHRA and Jerusalem Declaration definitions, the APPG and UK government definitions, and Australia's Royal Commission. Survey figures come from Pew Research Center (Muslims 2012–13, Israel 2016, US Jews 2021, afterlife 2021, Religious Landscape Study 2025, blasphemy laws 2022) and Gallup; fast-moving items carry a *[Revision: …]* tag. Every Key-results citation was verified online (Crossref, Open Library, or by hand on library and publisher records); none is from memory. Sensitive topics — the Temple Mount, Israel and Christian Zionism, apostasy and blasphemy, LGBTQ rulings, women's ordination, the antisemitism and anti-Muslim hostility definitions, and clergy abuse — set the official or primary wording of each side next to its published critics.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of the Abrahamic faiths: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the survey or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Quote each tradition, religious body, government and court in its own published words rather than inventing or paraphrasing its teaching; treat every tradition and every community within it with equal respect and do not rank them.",
            "On the Temple Mount and al-Aqṣā, Israel and Christian Zionism, apostasy and blasphemy, same-sex couples, women's ordination, the definitions of antisemitism and anti-Muslim hostility, and clergy abuse, give each side's official or primary wording and its critics, and do not take a side.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what text, practice or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in religious studies: state each position precisely in the tradition's own terms, cite the numbers and their sources, give its strongest objection from within or outside the tradition, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: an interfaith council in Jerusalem, a synod or general conference, a seminary or yeshiva study day, a university seminar on Abrahamic religions, a community safeguarding review, or a chaplaincy meeting. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral and respectful of every tradition: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete text, rite, ruling, statement or holy place at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Abrahamic faiths: faith-internal questions across Jewish, Christian, Muslim, Bahá'í, Druze and Samaritan traditions (with Latter-day Saints and the Ahmadiyya where their own teaching is at issue), in seven areas — God, prophecy and scripture; authority, leadership and worship; salvation and the last things; gender, sexuality and family; membership and boundaries; land, holy places and public life; institutions and modern life.

**Meter.** *Fidelity*: how strongly a holder is committed to or rejects each position. Positive is for, negative is against.

**What counts as a position.** A stance that rabbis, priests, pastors, imams, jurists, scholars, survivors' advocates, community bodies or governments actually hold and publish within or about these traditions. Survey figures (Pew, Gallup, John Jay) and court rulings are evidence about positions, not positions.

**Stance of the skin.** The traditions seen from the yeshiva, the curia, the parish, the mosque, the seminary, the assembly and the survivors' office. No tradition, denomination, school or government is assumed to be right, and no tradition is ranked above another. Each is quoted in its own words, and where a tradition is internally divided its rival bodies are quoted side by side (for example the CCAR and the Orthodox Union, Al-Azhar and the OIC Fiqh Academy, the SBC and the United Methodist General Conference, the Vatican and Kairos Palestine).

**Boundaries with neighbouring skins.**
- Philos keeps general philosophy of religion: whether God exists, the arguments for God, the problem of evil, religious experience as evidence, faith and evidence, and morality and God (including *Dei Filius*, *Fides et Ratio* and CCC 2373 as used there). Fores asks the faith-internal versions (for example, whether God is triune; whether outsiders can be saved).
- Nous keeps free will, consciousness and personal identity; Fores keeps the doctrinal dispute over predestination and grace (§3.17).
- Dharma keeps the Dharmic and Taoic traditions and Asian state religion policy; Fores reuses no Pew report Dharma used.
- Fast keeps fasting, including Ramadan, Yom Kippur, Lent and other religious fasts.
- Polis keeps law and electoral politics as policy; Fores keeps the religious questions in apostasy and blasphemy law, conscription of yeshiva students, the holy sites and definitions of antisemitism and anti-Muslim hostility.
- Bio keeps the science of evolution; Fores keeps how Genesis is read (§3.40).

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The Vatican Doctrinal Official (following the Holy See's published texts and the Catechism), The Al-Azhar Scholar (following Al-Azhar, Egypt's Dar al-Ifta and the Amman Message), The Guardianship-of-the-Jurist Cleric (following Article 5 of Iran's Constitution) and The Bahá'í Spiritual Assembly Member (following the Universal House of Justice).

**Official and primary statements first.** On the Temple Mount, Jordan's Foreign Ministry, Israel's Chief Rabbi and Israeli police practice are all given. On Israel, Ketubot's 'three oaths', Pew's Israeli data and Kairos Palestine are given. On apostasy and blasphemy, Bukhari, the Qur'an, the Marrakesh Declaration, Pakistan's Penal Code and *Dignitatis Humanae* are given. On same-sex couples, *Fiducia Supplicans*, the Baptist Faith and Message and the United Methodist 2024 decision are given. On women's ordination, *Ordinatio Sacerdotalis*, the SBC, the Orthodox Union and the Universal House of Justice are given. On antisemitism, IHRA and the JDA are given; on hostility to Muslims, the APPG and the UK government's 2026 definition. On abuse, the John Jay study, the Australian Royal Commission and the Church of England's 2025 Synod vote are given.

**Headline claims and their critiques.** Each headline claim is paired with a published critique, for example: inerrancy (Warfield, Chicago) with Smith and Enns; papal primacy (Tierney, Schatz) with Meyendorff; wilāyat al-faqīh (Khomeini) with Najaf's limited view (Walbridge); the 'closed gate of ijtihād' with Hallaq; Christian Zionism (Spector) with Sizer and Burge; IHRA with Stern; Islamic finance with Kuran and El-Gamal; the prosperity gospel with the Cape Town Commitment; the eternity of hell with Ramelli and Hart.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "for-haredi-rosh-yeshiva":f'<path d="M16 54V14h32v40M16 24h32M24 34h16M24 44h16" {F}/>',
 "for-religious-zionist-rabbi":f'<path d="M32 8l20 34H12zM32 56L12 22h40z" {F}/>',
 "for-masorti-rabbi":f'<path d="M14 12h36v40H14zM32 12v40M20 22h6M38 22h6" {F}/>',
 "for-reform-rabbi":f'<path d="M32 8v48M20 20c0-8 24-8 24 0M20 44c0 8 24 8 24 0" {F}/>',
 "for-vatican-doctrinal-official":f'<path d="M32 6v52M20 18h24M24 30h16" {F}/><circle cx="32" cy="46" r="6" {F}/>',
 "for-traditionalist-catholic":f'<path d="M32 6v52M20 20h24" {F}/><path d="M22 50c4-8 16-8 20 0" {F}/>',
 "for-orthodox-archpriest":f'<path d="M32 6v52M22 16h20M18 26h28M24 44l16-6" {F}/>',
 "for-reformed-evangelical-pastor":f'<path d="M10 14h18c4 0 4 4 4 4v36c0-4-4-4-4-4H10zM54 14H36c-4 0-4 4-4 4v36c0-4 4-4 4-4h18z" {F}/>',
 "for-mainline-progressive-minister":f'<path d="M12 44c6-14 14-14 20 0s14 14 20 0M32 8v20M24 16h16" {F}/>',
 "for-pentecostal-preacher":f'<path d="M32 54c-12 0-16-10-10-20 2 6 6 6 6 0 0-8 6-14 10-20 0 10 12 14 12 26 0 8-6 14-18 14z" {F}/>',
 "for-palestinian-christian-pastor":f'<path d="M32 6v24M24 14h16" {F}/><path d="M12 56c4-14 12-20 20-20s16 6 20 20" {F}/>',
 "for-latter-day-saint-elder":f'<path d="M14 56V28l18-18 18 18v28zM26 56V40h12v16M32 4v6" {F}/>',
 "for-al-azhar-scholar":f'<path d="M12 56V30h40v26M20 30V18h24v12M32 6v12M26 56V44h12v12" {F}/>',
 "for-salafi-preacher":f'<path d="M14 12h36v40H14zM22 22h20M22 32h20M22 42h12" {F}/>',
 "for-sufi-shaykh":f'<circle cx="32" cy="32" r="22" {F}/><circle cx="32" cy="32" r="12" {F}/><circle cx="32" cy="32" r="3" {F}/>',
 "for-najaf-marja-representative":f'<path d="M12 56h40M18 56V30a14 14 0 0 1 28 0v26M32 6v10" {F}/>',
 "for-guardianship-jurist-cleric":f'<path d="M14 54h36M18 54V26h28v28M14 26l18-16 18 16M32 34v12" {F}/>',
 "for-progressive-muslim-scholar":f'<path d="M44 14a18 18 0 1 0 0 36 14 14 0 1 1 0-36zM50 26l3 6 6 1-4 4 1 6-6-3" {F}/>',
 "for-ahmadi-missionary":f'<path d="M32 8l6 12 14 2-10 10 2 14-12-6-12 6 2-14-10-10 14-2z" {F}/>',
 "for-bahai-assembly-member":f'<path d="M32 6l6 16h16l-13 10 5 16-14-10-14 10 5-16-13-10h16z" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "for-druze-religious-sheikh":f'<path d="M32 6l22 13v26L32 58 10 45V19z" {F}/><path d="M32 6v52M10 19l44 26M54 19L10 45" {F}/>',
 "for-samaritan-priest":f'<path d="M8 52l18-30 10 14 8-10 12 26z" {F}/><path d="M32 10v8" {F}/>',
 "for-historical-critical-scholar":f'<circle cx="28" cy="28" r="14" {F}/><path d="M38 38l16 16M22 28h12" {F}/>',
 "for-survivor-advocate":f'<path d="M32 56s-20-12-20-28a10 10 0 0 1 20-4 10 10 0 0 1 20 4c0 16-20 28-20 28z" {F}/><path d="M24 32h16M32 24v16" {F}/>',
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
