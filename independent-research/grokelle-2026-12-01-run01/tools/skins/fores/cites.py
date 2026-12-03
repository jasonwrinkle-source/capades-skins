# Fores: formats Key-results citations from the registry verified online (cites_verified.json: Crossref for articles,
# Open Library then Crossref for books; produced 2026-12-02 by fores-work/verify2.py). Web/official sources in W were fetched directly.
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
"nicene":"Nicene–Constantinopolitan Creed (381): Christ is 'true God from true God, begotten, not made, consubstantial with the Father' (USCCB text)",
"chalcedon":"Council of Chalcedon, Definition (451): Christ is 'acknowledged in two natures which undergo no confusion, no change, no division, no separation' (papalencyclicals.net)",
"shema":"Deuteronomy 6:4: 'Hear, O Israel! The ETERNAL is our God, the ETERNAL alone' (Sefaria)",
"q112":"Qur'an 112:1–3: 'He is Allah—One and Indivisible ... He has never had offspring, nor was He born' (Khattab, quran.com)",
"q4_171":"Qur'an 4:171: 'The Messiah, Jesus, son of Mary, was no more than a messenger of Allah ... do not say, \"Trinity.\" ... Allah is only One God' (Khattab, quran.com)",
"dc130":"Doctrine and Covenants 130:22: 'The Father has a body of flesh and bones as tangible as man's; the Son also; but the Holy Ghost ... is a personage of Spirit' (churchofjesuschrist.org)",
"bahai_mof":"Bahá'í International Community: God 'has sent Divine Messengers known as Manifestations of God—among them Abraham, Krishna, Zoroaster, Moses, Buddha, Jesus Christ, Muḥammad, and ... the Báb and Bahá'u'lláh' (bahai.org)",
"q33_40":"Qur'an 33:40: 'Muḥammad ... is the Messenger of Allah and the seal of the prophets' (Khattab, quran.com)",
"aof9":"Articles of Faith 9 (Latter-day Saints): 'We believe all that God has revealed, all that He does now reveal, and we believe that He will yet reveal many great and important things' (churchofjesuschrist.org)",
"ahm_seal":"Ahmadiyya Muslim Community: 'The word Khatam means seal ... Our opponents contend' that prophethood is closed in every sense; 'This interpretation is not correct' (alislam.org, 'Finality of Prophethood')",
"chicago":"Chicago Statement on Biblical Inerrancy (1978), Art. XII: 'Scripture in its entirety is inerrant, being free from all falsehood, fraud, or deceit' and inerrancy is not 'limited to spiritual, religious, or redemptive themes, exclusive of assertions in the fields of history and science' (reformed.org)",
"dv11":"Vatican II, *Dei Verbum* 11 (1965): the books of Scripture teach 'solidly, faithfully and without error that truth which God wanted put into sacred writings for the sake of salvation' (vatican.va)",
"dv10":"Vatican II, *Dei Verbum* 9–10: 'it is not from Sacred Scripture alone that the Church draws her certainty'; 'Sacred tradition and Sacred Scripture form one sacred deposit of the word of God' (vatican.va)",
"wcf1":"Westminster Confession (1646) I.9: 'The infallible rule of interpretation of Scripture, is the Scripture itself' (ligonier.org)",
"q3_7":"Qur'an 3:7: some verses 'are precise—they are the foundation of the Book—while others are elusive' (Khattab, quran.com)",
"avot":"Mishnah Avot 1:1: 'Moses received the Torah at Sinai and transmitted it to Joshua, Joshua to the elders, and the elders to the prophets, and the prophets to the Men of the Great Assembly' (Sefaria)",
"ccar99":"CCAR, *A Statement of Principles for Reform Judaism* (Pittsburgh, 1999): 'We cherish the truths revealed in Torah, God's ongoing revelation to our people and the record of our people's ongoing relationship with God' (ccarnet.org)",
"amman":"Amman Message (2004–05), second point: whoever follows the four Sunni schools, the Ja'fari and Zaydi Shi'i schools, the Ibadi or the Thahiri school 'is a Muslim. Declaring that person an apostate is impossible and impermissible' (ammanmessage.com)",
"pastor":"Vatican I, *Pastor Aeternus* (1870): the Roman pontiff has 'the full and supreme power of jurisdiction over the whole church', and when he speaks ex cathedra on faith or morals he possesses 'that infallibility which the divine Redeemer willed his church to enjoy' (papalencyclicals.net)",
"iran5":"Constitution of the Islamic Republic of Iran, Art. 5: 'During the Occultation ... the wilayah and leadership of the Ummah devolve upon the just and pious faqih, who is fully aware of the circumstances of his age' (constituteproject.org)",
"tc":"Francis, *Traditionis custodes* (16 July 2021), Art. 1: the books of Paul VI and John Paul II 'are the unique expression of the lex orandi of the Roman Rite'; Art. 2: the bishop has 'exclusive competence to authorize the use of the 1962 Roman Missal' (vatican.va)",
"ccc956":"Catechism of the Catholic Church 969 (quoting *Lumen Gentium* 62): Mary 'by her manifold intercession continues to bring us the gifts of eternal salvation' (vatican.va)",
"lg16":"Vatican II, *Lumen Gentium* 16: 'Those also can attain to salvation who through no fault of their own do not know the Gospel of Christ or His Church, yet sincerely seek God' (vatican.va)",
"na2":"Vatican II, *Nostra Aetate* 2: 'The Catholic Church rejects nothing that is true and holy in these religions' (vatican.va)",
"q2_62":"Qur'an 2:62: 'the believers, Jews, Christians, and Sabians—whoever truly believes in Allah and the Last Day and does good will have their reward with their Lord' (Khattab, quran.com)",
"q3_85":"Qur'an 3:85: 'Whoever seeks a way other than Islam, it will never be accepted from them' (Khattab, quran.com)",
"lausanne":"Lausanne Covenant (1974), §3: 'We ... reject as derogatory to Christ and the gospel every kind of syncretism and dialogue which implies that Christ speaks equally through all religions and ideologies' (lausanne.org)",
"ccc1035":"Catechism of the Catholic Church 1035: 'The teaching of the Church affirms the existence of hell and its eternity' (vatican.va)",
"na4":"Vatican II, *Nostra Aetate* 4: 'the Jews should not be presented as rejected or accursed by God, as if this followed from the Holy Scriptures' (vatican.va)",
"gifts":"Commission for Religious Relations with the Jews, 'The Gifts and the Calling of God are Irrevocable' (10 December 2015), §40: 'the Catholic Church neither conducts nor supports any specific institutional mission work directed towards Jews', yet Christians 'are nonetheless called to bear witness to their faith in Jesus Christ also to Jews' (christianunity.va; ccjr.us)",
"wcf3":"Westminster Confession III.3: 'some men and angels are predestinated unto everlasting life, and others foreordained to everlasting death' (ligonier.org)",
"os":"John Paul II, *Ordinatio Sacerdotalis* (1994): 'the Church has no authority whatsoever to confer priestly ordination on women and ... this judgment is to be definitively held by all the Church's faithful' (vatican.va)",
"bfm6":"Southern Baptist Convention, *Baptist Faith and Message* 2000, Art. VI: 'While both men and women are gifted for service in the church, the office of pastor/elder/overseer is limited to men as qualified by Scripture' (bfm.sbc.net)",
"ou":"Orthodox Union, statement on its Rabbinic Panel's responses (2017): 'women serving in clergy roles or holding clergy titles is at odds with halacha and our mesorah', while women 'must be encouraged to share their Torah knowledge' (ou.org)",
"uhj":"Universal House of Justice (31 May 1988): 'membership of the Universal House of Justice is confined to men', a provision for 'a wisdom of the Lord God's, which will erelong be made manifest' (bahai.org)",
"fs":"Dicastery for the Doctrine of the Faith, *Fiducia Supplicans* (18 December 2023): the 'possibility of blessing couples in irregular situations and same-sex couples without officially validating their status or changing in any way the Church's perennial teaching on marriage'; their form 'should not be fixed ritually' (vatican.va)",
"bfm18":"*Baptist Faith and Message* 2000, Art. XVIII: 'Marriage is the uniting of one man and one woman in covenant commitment for a lifetime' (bfm.sbc.net)",
"q24_31":"Qur'an 24:31: believing women should 'not reveal their adornments except what normally appears. Let them draw their veils over their chests' (Khattab, quran.com)",
"ifta_hijab":"Egypt's Dar al-Ifta, fatwa 7272 (2014): 'Hijab is fard ‘ayn (individual obligation) upon every adult Muslim female'; fatwa 6813 (2013): 'According to the majority of scholars and the position we adopt, the niqab is a custom and not part of religion' (dar-alifta.org)",
"fc84":"John Paul II, *Familiaris Consortio* 84 (1981): 'the Church reaffirms her practice ... of not admitting to Eucharistic Communion divorced persons who have remarried' (vatican.va)",
"al305":"Francis, *Amoris Laetitia* 305 and note 351 (2016): a person in an objective situation of sin that may not be fully culpable can grow in grace 'while receiving the Church's help to this end'; note 351: 'In certain cases, this can include the help of the sacraments' (theofons.net text)",
"q2_221":"Qur'an 2:221: 'Do not marry polytheistic women until they believe ... And do not marry your women to polytheistic men until they believe'; 5:5 permits men to marry 'chaste women of those given the Scripture before you' (Khattab, quran.com)",
"ccar83":"CCAR, 'The Status of Children of Mixed Marriages' (15 March 1983): 'the child of one Jewish parent is under the presumption of Jewish descent', to be established 'through appropriate and timely public and formal acts of identification with the Jewish faith and people' (ccarnet.org)",
"lor4a":"Israel, Law of Return, s. 4A (1970): rights are 'vested in a child and a grandchild of a Jew, the spouse of a Jew ... except for a person who has been a Jew and has voluntarily changed his religion' (jewishvirtuallibrary.org)",
"q2_256":"Qur'an 2:256: 'Let there be no compulsion in religion, for the truth stands out clearly from falsehood' (Khattab, quran.com)",
"bukhari":"Ṣaḥīḥ al-Bukhārī 6922 (Book of Apostates): Ibn ʿAbbās cites the hadith 'Whoever changed his Islamic religion, then kill him' (sunnah.com)",
"dh2":"Vatican II, *Dignitatis Humanae* 2 (1965): 'the human person has a right to religious freedom ... no one is to be forced to act in a manner contrary to his own beliefs' (vatican.va)",
"marrakesh":"Marrakesh Declaration (27 January 2016): the Charter of Medina is 'the best framework which guarantees the rights of religious minorities in the Muslim world', and 'religion must not be manipulated to justify any infringement or denial of the rights of religious minorities' (fm6oa.org)",
"ppc295c":"Pakistan Penal Code s. 295-C: whoever 'defiles the sacred name of the Holy Prophet Muhammad ... shall be punished with death, or imprisonment for life' (pakistani.org)",
"q16_125":"Qur'an 16:125: 'Invite all to the Way of your Lord with wisdom and kind advice, and only debate with them in the best manner' (Khattab, quran.com)",
"pk260":"Constitution of Pakistan, Art. 260(3)(b): 'non-Muslim' includes 'a person of the Quadiani Group or the Lahori Group who call themselves \"Ahmadis\" or by any other name or a Bahai' (pakistani.org)",
"cdf2001":"Congregation for the Doctrine of the Faith, response to a dubium (5 June 2001): whether baptism conferred by the Church of Jesus Christ of Latter-day Saints is valid — 'Response: Negative' (vatican.va)",
"rabbinate":"Ashkenazi Chief Rabbi Kalman Ber (31 May 2026): 'The act of ascending the Temple Mount itself is strictly forbidden according to the opinion of all the leading Torah giants of Israel' (Times of Israel)",
"jordan":"Jordanian Foreign Ministry spokesman (Petra, 2026): 'Al-Aqsa Mosque, in its entirety, covering an area of 144 dunums, is an exclusive place of worship for Muslims', under the Jerusalem Endowment Administration of Jordan's Ministry of Awqaf (petra.gov.jo)",
"ketubot":"Babylonian Talmud, Ketubot 111a: the 'three oaths' — that Israel 'should not ascend to Eretz Yisrael as a wall' and 'should not rebel against the rule of the nations' (Sefaria)",
"kairos":"Kairos Palestine (2009), §2.5: 'the Israeli occupation of Palestinian land is a sin against God and humanity'; any theology that legitimates it 'is far from Christian teachings' (kairospalestine.ps)",
"ihra":"IHRA working definition (26 May 2016): 'Antisemitism is a certain perception of Jews, which may be expressed as hatred toward Jews'; examples include 'Denying the Jewish people their right to self-determination', while 'criticism of Israel similar to that leveled against any other country cannot be regarded as antisemitic' (holocaustremembrance.com)",
"jda":"Jerusalem Declaration on Antisemitism (2021): 'Antisemitism is discrimination, prejudice, hostility or violence against Jews as Jews (or Jewish institutions as Jewish)' (jerusalemdeclaration.org)",
"appg":"APPG on British Muslims, *Islamophobia Defined* (2018): 'Islamophobia is rooted in racism and is a type of racism that targets expressions of Muslimness or perceived Muslimness' (mcb.org.uk)",
"amh":"UK Government, 'A Definition of Anti-Muslim Hostility' (9 March 2026) covers criminal acts, discrimination and treating Muslims as a group with fixed negative traits 'with the intention to encourage hatred against them'; ministers say it 'squarely focuses on Muslims as individuals rather than Islam as a religion' (gov.uk; HL2157, 29 July 2026)",
"rc74":"Royal Commission into Institutional Responses to Child Sexual Abuse (Australia), rec. 7.4: mandatory-reporting laws 'should not exempt persons in religious ministry from being required to report ... information disclosed in or in connection with a religious confession' (vic.gov.au)",
"hg36":"Pius XII, *Humani Generis* 36 (1950): the Church 'does not forbid' research on 'the doctrine of evolution, in as far as it inquires into the origin of the human body', 'for the Catholic faith obliges us to hold that souls are immediately created by God' (vatican.va)",
"q2_275":"Qur'an 2:275: 'Allah has permitted trading and forbidden interest' (Khattab, quran.com)",
"iifa":"OIC International Islamic Fiqh Academy, Resolution 10 (10/2) (28 December 1985): any increase on a matured debt for deferral, and stipulated interest on a loan, 'is prohibited riba' (muamalat.org summary)",
"azhar02":"Al-Azhar Islamic Research Institute fatwa (December 2002): 'investing funds with banks that predetermine profits … is Islamic-Legally permissible, and there is no harm therein' (islamicfinance.com translation)",
"ctc":"Cape Town Commitment (Lausanne, 2010), II-E-5: prosperity gospel is 'the teaching that believers have a right to the blessings of health and wealth and that they can obtain these blessings through positive confessions of faith and the \"sowing of seeds\"' (lausanne.org)",
}
