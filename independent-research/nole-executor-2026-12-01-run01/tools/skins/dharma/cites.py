# Formats Key-results citations from the registry verified online (cites_verified.json: Crossref for articles,
# Open Library then Crossref for books; produced 2026-12-02 by dharma-work/verify2.py). Web/official sources in W were fetched directly.
import json, os, html
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
# Items where Crossref matched only a reprint or nothing: original publication confirmed by hand on JSTOR/DOI/publisher/
# publisher records or a Crossref DOI lookup (2026-12-02); source of each confirmation kept in manual.json.
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        m=dict(MAN[k]); m["title"]=(A.get(k) or B.get(k))[2]; m["authors"]=[]; r=m
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=html.unescape(r["venue"]); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}'"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    y=yr if yr>0 else None
    return f"{au} ({y}) *{ti}*" if y else f"{au}, *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)
W={
"dl2025":"Dalai Lama, 'Statement Affirming the Continuation of the Institution of Dalai Lama' (released 2 July 2025): 'I am affirming that the institution of the Dalai Lama will continue' and 'the Gaden Phodrang Trust has sole authority to recognize the future reincarnation; no one else has any such authority to interfere in this matter' (dalailama.com)",
"dl2011":"Dalai Lama, 'Reincarnation' statement (24 September 2011): 'the person who reincarnates has sole legitimate authority over where and how he or she takes rebirth and how that reincarnation is to be recognized' (dalailama.com)",
"prc2025":"PRC Ministry of Foreign Affairs, spokesperson Mao Ning (2 July 2025): 'The reincarnation of the Dalai Lama, the Panchen Lama, and other Grand Living Buddhas must go through the golden urn lot-drawing procedure and be subject to approval by the central government', following searches within Chinese territory, under the *Measures on the Management of the Reincarnation of Living Buddhas* (2007) (China Daily; Anadolu Agency)",
"rehat":"SGPC, *Sikh Rehat Maryada*, Art. I: 'Any human being who faithfully believes in: One Immortal Being; Ten Gurus, from Guru Nanak Dev to Guru Gobind Singh; The Guru Granth Sahib; The utterances and teachings of the ten Gurus; The baptism bequeathed by the tenth Guru, and who does not owe allegiance to any other religion, is a Sikh' (sgpc.net)",
"lk9":"Constitution of Sri Lanka, Art. 9: 'The Republic of Sri Lanka shall give to Buddhism the foremost place and accordingly it shall be the duty of the State to protect and foster the Buddha Sasana, while assuring to all religions the rights granted by Articles 10 and 14(1)(e)' (parliament.lk)",
"jp20":"Constitution of Japan, Art. 20: 'No religious organization shall receive any privileges from the State, nor exercise any political authority ... The State and its organs shall refrain from religious education or any other religious activity'; Art. 89 bars public money for religious institutions (japaneselawtranslation.go.jp)",
"ehime":"Supreme Court of Japan, Grand Bench, Ehime Tamagushi case (2 April 1997): prefectural offerings to Yasukuni and Gokoku shrine rites held unconstitutional under Arts. 20(3) and 89",
"un_yoga":"UN General Assembly, A/RES/69/131 (11 December 2014), proclaiming 21 June the International Day of Yoga and 'Recognizing that yoga provides a holistic approach to health and well-being'",
"in17":"Constitution of India, Art. 17: ''Untouchability' is abolished and its practice in any form is forbidden' (indiacode.nic.in)",
"in25":"Constitution of India, Art. 25(1): all persons are 'equally entitled to freedom of conscience and the right freely to profess, practise and propagate religion', subject to public order, morality and health (indiacode.nic.in)",
"in48":"Constitution of India, Art. 48 (Directive Principle): the State shall take steps for 'prohibiting the slaughter, of cows and calves and other milch and draught cattle' (indiacode.nic.in)",
"stain":"Supreme Court of India, *Rev. Stainislaus v. State of Madhya Pradesh* (17 January 1977): the right to 'propagate' religion does not include a right to convert another person (indiankanoon.org/doc/1308071)",
"prabhoo":"Supreme Court of India, *Ramesh Yeshwant Prabhoo v. Prabhakar Kashinath Kunte* (11 December 1995): 'Hindutva' ordinarily describes a way of life of the people of the subcontinent",
"sabari":"Supreme Court of India, *Indian Young Lawyers Association v. State of Kerala* (28 September 2018, 4:1); review reference reserved by a nine-judge bench on 14 May 2026",
"amb5":"B. R. Ambedkar, 22 vows (Nagpur, 14 October 1956), vow 5: 'I do not and shall not believe that Lord Buddha was the incarnation of Vishnu. I believe this to be sheer madness and false propaganda' (baws.in/vows)",
"thai1928":"Thai Supreme Patriarch's announcement of 18 June 1928 forbidding monks and novices of both Nikāyas to ordain women as bhikkhunī, sikkhamānā or sāmaṇerī (Thai Wikisource text; discussed in Seeger, *JIABS* 2006)",
"mfa_sinic":"PRC Ministry of Foreign Affairs (2 July 2025): 'the principle that religions in China must be Chinese in orientation is not to restrict religion'; Tibetan Buddhism 'is an example of religion adapting to Chinese culture' (China Daily)",
}
