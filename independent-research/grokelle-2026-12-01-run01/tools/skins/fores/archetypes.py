# Fores archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["hrd","rzr","mas","ref","cur","trd","ort","evg","mlp","pen","pal","lds","azh","sal","suf","naj","vel","prg","ahm","bah","drz","sam","crit","sur"]
ID={k:"for-"+v for k,v in dict(hrd="haredi-rosh-yeshiva",rzr="religious-zionist-rabbi",mas="masorti-rabbi",ref="reform-rabbi",
    cur="vatican-doctrinal-official",trd="traditionalist-catholic",ort="orthodox-archpriest",evg="reformed-evangelical-pastor",
    mlp="mainline-progressive-minister",pen="pentecostal-preacher",pal="palestinian-christian-pastor",lds="latter-day-saint-elder",
    azh="al-azhar-scholar",sal="salafi-preacher",suf="sufi-shaykh",naj="najaf-marja-representative",vel="guardianship-jurist-cleric",
    prg="progressive-muslim-scholar",ahm="ahmadi-missionary",bah="bahai-assembly-member",drz="druze-religious-sheikh",
    sam="samaritan-priest",crit="historical-critical-scholar",sur="survivor-advocate").items()}
DEF={2:((0,0),50),3:((0,0,0),50),4:((0,0,0,0),50)}
M=[
 {"ort":((85,-60,-70),35),"cur":((79,-60,-70),40),"trd":((78,-70,-80),30),"evg":((78,-50,-70),35),"pen":((70,-30,-60),45),"mlp":((55,-10,-30),70),"pal":((70,-40,-60),50),"lds":((-40,-50,78),45),"hrd":((-80,78,-70),30),"mas":((-70,70,-60),50),"ref":((-50,60,-40),70),"azh":((-70,78,-60),40),"sal":((-90,79,-80),25),"ahm":((-70,75,-60),40),"bah":((-30,65,-20),60),"drz":((-50,60,-50),40),"sam":((-80,75,-70),30),"crit":((-10,10,0),80)}, #1 trinity
 {"bah":((-30,-20,-40,85),60),"cur":((79,-60,-60,-50),40),"ort":((78,-60,-60,-50),35),"evg":((78,-60,-60,-60),35),"lds":((75,-50,-60,-40),45),"azh":((-60,78,-30,-60),40),"sal":((-70,79,-40,-80),25),"ahm":((-50,75,-40,-50),40),"hrd":((-80,-30,78,-50),30),"mas":((-60,-10,72,-30),50),"ref":((-40,0,65,-10),70),"crit":((-20,30,40,0),80),"prg":((-40,65,-20,10),70)}, #2 jesus
 {"lds":((-60,10,85),45),"sal":((79,-80,-80),25),"azh":((78,-70,-70),40),"naj":((75,-70,-70),40),"bah":((-50,79,-20),60),"ahm":((-40,40,70),40),"evg":((60,-60,-70),35),"pen":((20,-30,40),50)}, #3 prophecy
 {"evg":((88,-20,-60),35),"pen":((75,0,-50),45),"cur":((-20,79,-30),45),"ort":((0,65,-30),45),"mlp":((-40,30,75),75),"crit":((-60,0,78),80),"lds":((20,40,30),50)}, #4 inerrancy
 {"sal":((85,-70,-60),25),"azh":((78,-50,-30),40),"suf":((65,-30,0),55),"naj":((-30,75,10),45),"vel":((-20,65,0),40),"prg":((-20,30,79),75),"crit":((0,20,70),80)}, #5 quran
 {"sam":((-80,-60,-60,85),30),"hrd":((79,-50,-80,-70),30),"rzr":((75,-20,-60,-60),40),"mas":((10,78,-10,-50),60),"ref":((-40,40,79,-30),75),"crit":((-60,40,50,20),80)}, #6 oral torah
 {"cur":((-60,88,20),40),"trd":((-70,79,10),30),"evg":((79,-50,-40),35),"mlp":((40,0,10),70),"pen":((70,-40,-40),45),"ort":((-40,-20,79),40)}, #7 scripture
 {"azh":((85,40,-40),45),"suf":((70,0,-60),55),"naj":((60,50,-40),45),"sal":((-50,-20,79),25),"prg":((-40,79,-30),75),"vel":((40,60,-40),40)}, #8 islamic law
 {"naj":((-50,85,0),45),"vel":((-60,79,-20),35),"azh":((75,-40,40),45),"sal":((79,-80,-40),25),"suf":((50,30,40),60),"prg":((0,0,78),75),"ahm":((60,-30,20),40)}, #9 succession
 {"ort":((-60,85,-20),40),"cur":((79,-30,-80),40),"trd":((78,-40,-80),30),"evg":((-70,-20,79),35),"mlp":((-40,40,50),70),"pen":((-60,-20,75),45)}, #10 papal
 {"vel":((88,-30,-70),30),"naj":((-40,79,-20),45),"prg":((-70,-20,78),75),"azh":((-50,10,60),45),"sal":((-30,20,40),30)}, #11 jurists
 {"trd":((-80,88),30),"cur":((75,-20),45),"mlp":((60,-30),70)}, #12 latin mass
 {"suf":((85,-60,10),55),"cur":((78,-50,0),40),"trd":((79,-60,0),30),"ort":((79,-50,0),40),"sal":((-70,79,0),25),"evg":((-50,75,40),35),"hrd":((40,-20,60),30),"mas":((-10,20,70),60),"azh":((60,-10,30),45)}, #13 saints
 {"cur":((85,-40,-50),50),"evg":((-40,79,-70),35),"sal":((-50,78,-70),25),"mlp":((60,-50,65),75),"bah":((40,-50,79),70),"ref":((50,-60,72),75),"azh":((40,50,-30),45),"trd":((20,70,-80),30),"suf":((60,-20,50),65)}, #14 outsiders
 {"mlp":((-50,30,80),75),"evg":((79,40,-50),35),"cur":((79,-30,-30),40),"trd":((78,-50,-60),30),"ort":((40,-20,60),50),"pen":((75,10,-60),45),"sal":((78,-60,-70),25),"azh":((70,-40,-40),40),"mas":((-30,62,30),60),"ref":((-60,30,50),75)}, #15 hell
 {"cur":((-80,85,30),45),"trd":((65,-20,30),30),"ort":((60,-10,20),40),"evg":((-20,40,79),35),"pen":((-40,50,75),45),"mlp":((-70,79,-50),75),"pal":((40,-20,30),55)}, #16 covenant
 {"evg":((86,-50,20),35),"ort":((-60,79,-20),40),"pen":((-50,78,-20),45),"mlp":((-30,60,0),70),"cur":((-20,70,30),45),"azh":((20,-30,78),45),"sal":((40,-30,70),25),"naj":((-30,70,-10),45)}, #17 predestination
 {"pen":((88,-50,-20),45),"evg":((60,20,40),35),"lds":((70,0,20),45),"rzr":((60,-20,10),40),"mlp":((-70,79,20),75),"cur":((-40,70,50),45),"ort":((-40,70,40),45),"sal":((20,-30,75),25),"azh":((0,0,75),45),"hrd":((-20,10,79),30),"crit":((-60,60,20),80)}, #18 end times
 {"mlp":((85,-40,-60),80),"ref":((79,-50,-70),80),"mas":((78,-40,-60),70),"prg":((72,-20,-50),75),"pen":((60,40,-40),50),"evg":((-50,79,40),35),"hrd":((-80,60,70),25),"rzr":((-30,70,40),45),"bah":((40,72,-50),65),"cur":((-70,40,79),40),"trd":((-80,20,79),25),"ort":((-70,30,78),35),"azh":((-40,60,70),40)}, #19 women clergy
 {"ref":((85,20,-70),85),"mlp":((79,30,-70),80),"mas":((70,30,-50),70),"prg":((65,30,-40),75),"cur":((-60,78,40),45),"trd":((-80,-40,79),25),"evg":((-80,-50,79),30),"pen":((-80,-50,78),35),"ort":((-80,-40,79),35),"hrd":((-90,-60,79),25),"sal":((-90,-70,79),20),"azh":((-80,-50,78),35),"lds":((-70,-30,75),40),"bah":((-60,-20,70),50)}, #20 same-sex couples
 {"azh":((86,20,-50),45),"sal":((79,-40,-70),25),"hrd":((78,-30,-50),25),"vel":((78,-60,-60),30),"naj":((75,10,-40),40),"prg":((-30,79,60),75),"suf":((40,60,0),60),"crit":((-20,40,65),80),"ref":((-40,40,70),80)}, #21 head-covering
 {"trd":((88,-60,-40),25),"cur":((40,75,-10),45),"ort":((-10,30,79),40),"mlp":((-50,60,50),75)}, #22 communion
 {"mas":((-20,85,50),65),"hrd":((78,40,-60),25),"sal":((79,-20,-70),25),"azh":((40,75,-20),45),"rzr":((40,72,-30),45),"vel":((60,40,-40),35),"ref":((-40,20,79),80),"prg":((-50,40,79),75)}, #23 divorce
 {"hrd":((88,-40,-70),25),"drz":((79,-60,-60),25),"rzr":((78,-30,-60),40),"sam":((60,50,-40),30),"azh":((30,78,-40),45),"sal":((40,70,-60),25),"cur":((20,60,-10),45),"ref":((-20,30,79),80),"mlp":((-30,40,75),75),"prg":((-20,40,70),75)}, #24 interfaith marriage
 {"ref":((-30,85,50),80),"hrd":((79,-80,-70),25),"rzr":((79,-70,-50),35),"mas":((78,-40,-20),60),"crit":((-20,30,70),80)}, #25 who is a jew
 {"prg":((-70,60,82),75),"sal":((79,20,-60),20),"vel":((78,10,-70),25),"azh":((30,70,-20),40),"naj":((40,60,-30),40),"suf":((-20,70,30),60),"cur":((-80,20,79),50),"ahm":((-70,60,78),50),"bah":((-60,40,75),60),"crit":((-80,0,78),80),"mlp":((-80,20,78),80)}, #26 apostasy
 {"crit":((-80,-10,80),85),"sal":((79,20,-60),20),"vel":((78,20,-70),25),"azh":((50,70,-40),40),"suf":((20,60,-10),55),"cur":((-40,60,30),50),"ahm":((-70,30,78),50),"prg":((-60,50,70),75),"evg":((-60,10,75),40),"ref":((-60,50,60),80)}, #27 blasphemy
 {"pen":((88,10,-70),40),"evg":((79,30,-70),35),"lds":((79,30,-60),45),"ahm":((70,60,-40),50),"sal":((70,40,-60),25),"azh":((30,75,-30),45),"cur":((40,72,-20),50),"suf":((10,70,-10),60),"mlp":((-30,60,40),75),"hrd":((-60,-20,78),25),"mas":((-50,20,70),60),"ref":((-40,40,60),80),"drz":((-80,-60,79),20),"sam":((-60,-30,75),30)}, #28 evangelism
 {"ahm":((-20,-80,86),50),"azh":((79,40,-30),45),"naj":((78,40,-30),45),"vel":((70,50,-30),35),"suf":((70,20,30),60),"sal":((-30,79,-60),20),"prg":((40,-50,75),75)}, #29 who is a muslim
 {"lds":((-60,-30,85),45),"cur":((60,79,-40),45),"ort":((79,40,-50),35),"evg":((78,20,-50),35),"trd":((78,50,-60),25),"pen":((40,60,30),50),"mlp":((20,40,65),80),"crit":((-20,0,70),80)}, #30 who is a christian
 {"drz":((86,-40,-70),20),"sam":((30,79,-40),30),"hrd":((-30,20,60),30),"mas":((-40,20,70),60),"ref":((-60,30,79),80)}, #31 closed community
 {"rzr":((-60,84,-60),35),"hrd":((30,-70,79),25),"azh":((79,-80,-20),40),"sal":((78,-80,-20),20),"vel":((75,-80,-10),25),"suf":((65,-60,0),50),"pal":((70,-60,0),55),"cur":((60,-20,0),50),"mas":((40,20,30),60),"ref":((60,-10,20),70)}, #32 temple mount
 {"hrd":((-60,80,30),25),"rzr":((79,-60,-50),40),"evg":((75,-40,-40),35),"pen":((70,-40,-30),40),"mas":((20,-30,60),60),"ref":((10,-40,72),75),"crit":((-40,-20,75),80)}, #33 state of israel
 {"pal":((-80,86,20),55),"evg":((79,-50,-10),35),"pen":((79,-40,-20),40),"mlp":((-50,70,40),75),"cur":((-40,30,75),45),"ort":((-30,40,65),40),"azh":((-70,75,0),40)}, #34 christian zionism
 {"rzr":((-50,60,82),45),"hrd":((79,-70,-30),20),"mas":((-40,78,30),60),"ref":((-50,78,20),75),"crit":((-40,70,20),80)}, #35 draft
 {"rzr":((81,-60,-30),40),"evg":((75,-40,-20),35),"hrd":((60,-30,20),30),"mas":((60,20,10),55),"ref":((50,40,20),65),"cur":((40,20,30),45),"pal":((-60,75,40),55),"prg":((-30,60,50),70),"crit":((-40,62,70),80)}, #36 antisemitism
 {"prg":((82,30,-40),75),"azh":((75,20,-60),45),"suf":((70,30,-40),55),"ahm":((40,60,10),55),"mas":((20,60,20),60),"cur":((30,60,0),50),"evg":((-40,30,60),40),"crit":((-20,40,70),80)}, #37 anti-muslim
 {"sur":((-80,70,88),70),"cur":((65,50,10),40),"trd":((78,-30,-20),25),"hrd":((75,-40,-40),20),"evg":((20,60,30),40),"mlp":((-30,79,50),75),"ref":((-30,70,60),80),"crit":((-60,60,75),80)}, #38 abuse
 {"sur":((-80,90),70),"cur":((79,-60),40),"trd":((79,-80),25),"ort":((78,-60),35),"crit":((-50,70),80),"mlp":((-30,65),75)}, #39 seal
 {"evg":((82,-30,-40),30),"pen":((75,-20,-30),40),"sal":((60,-50,-30),20),"hrd":((60,-40,20),25),"cur":((-50,79,40),45),"mlp":((-70,72,60),75),"prg":((-60,70,50),75),"azh":((20,40,0),45),"lds":((20,50,30),50),"ref":((-70,50,70),80),"crit":((-80,40,78),80)}, #40 genesis
 {"sal":((85,-70,40),25),"azh":((40,70,-20),45),"naj":((70,20,0),45),"vel":((75,-30,20),35),"prg":((-30,60,70),75),"crit":((0,20,78),80)}, #41 riba
 {"pen":((85,-40),45),"evg":((-80,79),35),"mlp":((-80,78),75),"pal":((-50,70),55),"cur":((-60,70),45)}, #42 prosperity
]
def val(i,k):
    v=M[i].get(k,DEF[len(T[i]["poles"])]); assert len(v[0])==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k)[0]))+f"|{val(i,k)[1]}" for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)[0]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("hrd","The Haredi Rosh Yeshiva","Head of a Haredi (ultra-Orthodox) yeshiva in Israel.",
 "The Torah is our defence.",
 "Holds that Jews should marry only Jews and that a Jewish state before the Messiah forces the End (§3.24, 3.33).",
 "Receptive to the Oral Torah from Sinai, matrilineal descent, full-time Torah study instead of army service and the Chief Rabbinate's ban on ascending the Temple Mount.",
 "Closed to women rabbis, patrilineal descent and any religious meaning in secular Zionism.")
a("rzr","The Religious Zionist Rabbi","A rabbi in the Religious Zionist (Dati Leumi) movement who heads a hesder yeshiva.",
 "Torah and the land of Israel belong together.",
 "Holds that Jews should be allowed to pray on the Temple Mount, that Torah study and army service go together, and that the IHRA definition should be used (§3.32, 3.35, 3.36).",
 "Receptive to the state as the beginning of redemption, matrilineal descent and settling the land.",
 "Closed to Haredi blanket exemptions and to reading the state as forbidden.")
a("mas","The Masorti Rabbi","A rabbi in the Masorti/Conservative movement who follows halakha as a developing tradition.",
 "Tradition and change belong together.",
 "Holds that the law should give wives strong divorce remedies through prenuptial agreements and courts (§3.23).",
 "Receptive to a developing Oral Torah, women rabbis, egalitarian prayer and Jewish status through the mother.",
 "Closed to the claim that halakha cannot change and to dropping halakha altogether.")
a("ref","The Reform Rabbi","A rabbi in the Reform movement, ordained through the CCAR's tradition.",
 "Torah is God's ongoing revelation.",
 "Holds that same-sex couples should be married and that a child of one Jewish parent raised as a Jew is Jewish (§3.20, 3.25).",
 "Receptive to women rabbis, interfaith families, open conversion and ongoing revelation.",
 "Closed to the Chief Rabbinate's monopoly on Jewish status and to binding ritual law.")
a("cur","The Vatican Doctrinal Official","A theologian on the staff of the Dicastery for the Doctrine of the Faith. Institutional archetype: follows the published texts of the Holy See and the Catechism.",
 "The Church teaches what it has received.",
 "Holds that Scripture and Tradition form one deposit interpreted by the Magisterium, that outsiders can be saved through grace, and that God's covenant with the Jews is unrevoked (§3.7, 3.14, 3.16).",
 "Receptive to blessing same-sex couples without marrying them, papal jurisdiction, evolution of the body, restricting the old Mass and the inviolable seal.",
 "Closed to ordaining women priests and to communion after remarriage as a general rule.")
a("trd","The Traditionalist Catholic Priest","A priest who celebrates the pre-1970 Roman Rite and defends classical Catholic teaching.",
 "What earlier generations held sacred remains sacred.",
 "Holds that the old Latin Mass should be freely available and that the divorced and remarried should not receive communion (§3.12, 3.22).",
 "Receptive to papal primacy, the eternity of hell, the intercession of saints and the inviolable seal.",
 "Closed to Fiducia Supplicans and to case-by-case communion.")
a("ort","The Orthodox Archpriest","A senior priest of an Eastern Orthodox church.",
 "We keep the faith of the Fathers.",
 "Holds that God is one in three persons and that Rome has a primacy of honour, not jurisdiction (§3.1, 3.10).",
 "Receptive to Holy Tradition and the councils, second marriages by oikonomia, synergy and the intercession of saints.",
 "Closed to universal papal jurisdiction, women priests and Scripture alone.")
a("evg","The Reformed Evangelical Pastor","A pastor in a confessional Reformed evangelical church.",
 "Scripture alone, grace alone.",
 "Holds that the Bible is inerrant in all it affirms, that God predestines the elect, and that Genesis describes a recent creation (§3.4, 3.17, 3.40).",
 "Receptive to Scripture alone, active evangelism, exclusive salvation through Christ and reserving the pastorate to men.",
 "Closed to the prosperity gospel, intercession of saints and the papacy.")
a("mlp","The Mainline Progressive Minister","An ordained minister in a mainline Protestant church that affirms LGBTQ members.",
 "God is still speaking.",
 "Holds that God will restore all and that women should be ordained fully (§3.15, 3.19).",
 "Receptive to marrying same-sex couples, Scripture as human witness, the unrevoked covenant with the Jews and freedom to change religion.",
 "Closed to the prosperity gospel, inerrancy and Christian Zionism.")
a("pen","The Pentecostal Preacher","A preacher in a Pentecostal church in the Global South.",
 "The Spirit is moving now.",
 "Holds that prophecy should be read as a literal timetable, that believers must evangelise, and that God promises prosperity (§3.18, 3.28, 3.42).",
 "Receptive to inerrancy, Christian Zionism and a literal reading of Genesis.",
 "Closed to universal salvation and to a Bible that can err.")
a("pal","The Palestinian Christian Pastor","A Lutheran pastor in Bethlehem in the tradition of Kairos Palestine.",
 "The Bible is good news for all who live in this land.",
 "Holds that theology that justifies occupation should be rejected (§3.34).",
 "Receptive to the status quo at the holy sites, the Jerusalem Declaration and rejecting the prosperity gospel.",
 "Closed to Christian Zionism and to reading the land promises as political maps.")
a("lds","The Latter-day Saint Elder","A member of the Church of Jesus Christ of Latter-day Saints serving as an elder.",
 "God still speaks through prophets.",
 "Holds that God calls living prophets today and that anyone who follows Christ is Christian (§3.3, 3.30).",
 "Receptive to a Godhead of three distinct beings, active missionary work and the literal return of Christ.",
 "Closed to the Nicene definition as a test of being Christian.")
a("azh","The Al-Azhar Scholar","A scholar of Al-Azhar's Islamic Research Academy. Institutional archetype: follows Al-Azhar, Egypt's Dar al-Ifta and the Amman Message.",
 "The middle way of the schools.",
 "Holds that Muslims should follow the schools of law and that the hijab is obligatory (§3.8, 3.21).",
 "Receptive to the Amman Message, the 2002 Al-Azhar fatwa on fixed-return investments, kasb and the status quo at al-Aqṣā.",
 "Closed to Salafi rejection of the schools and to takfīr within the eight schools.")
a("sal","The Salafi Preacher","A preacher in the quietist Salafi movement.",
 "Return to the Qur'an and the Sunna as the first generations understood them.",
 "Holds that the Qur'an is uncreated and that all bank interest is riba (§3.5, 3.41).",
 "Receptive to the finality of prophethood as a boundary, apostasy penalties, prayer to God alone and the obligation of hijab.",
 "Closed to intercession through saints, to the schools as binding and to progressive reinterpretation.")
a("suf","The Sufi Shaykh","The shaykh of a Sufi order (ṭarīqa) in North Africa.",
 "The heart is the house of God.",
 "Holds that the faithful may seek the intercession of saints (§3.13).",
 "Receptive to the schools, the Amman Message, invitation without pressure and inclusive salvation.",
 "Closed to takfīr and to Salafi rejection of shrine visits.")
a("naj","The Najaf Marjaʿ's Representative","A senior cleric representing a grand marjaʿ in the Najaf seminary.",
 "The jurist guards, the people govern.",
 "Holds that leadership passed to designated Imams from the Prophet's family (§3.9).",
 "Receptive to limited jurist authority (ḥisbiyya), the created Qur'an, the Amman Message and free cooperation with grace.",
 "Closed to absolute guardianship of the jurist and to Salafi takfīr.")
a("vel","The Guardianship-of-the-Jurist Cleric","A cleric in Qom aligned with Iran's constitution. Institutional archetype: follows Article 5 of Iran's Constitution.",
 "The just jurist governs in the Imam's absence.",
 "Holds that the jurist governs (§3.11).",
 "Receptive to designated Imams, the obligation of hijab, apostasy and blasphemy penalties, and the status quo at al-Aqṣā.",
 "Closed to clerics staying out of government.")
a("prg","The Progressive Muslim Scholar","A Muslim academic who works on gender and human rights from within the Islamic tradition.",
 "The Qur'an's aims are justice and mercy.",
 "Holds that everyone should be free to change religion and that the APPG definition of Islamophobia should be adopted (§3.26, 3.37).",
 "Receptive to renewed ijtihād, a contextual reading of the Qur'an, women's choice on hijab and equal divorce rights.",
 "Closed to apostasy penalties, blasphemy law and clerical rule.")
a("ahm","The Ahmadi Missionary","A missionary of the Ahmadiyya Muslim Community.",
 "Love for all, hatred for none.",
 "Holds that whoever says the shahāda is a Muslim (§3.29).",
 "Receptive to non-law-bearing prophecy after Muḥammad, freedom of religion, invitation to Islam and repeal of blasphemy laws.",
 "Closed to Pakistan's constitutional definition of Ahmadis as non-Muslims and to takfīr.")
a("bah","The Bahá'í Spiritual Assembly Member","An elected member of a National Spiritual Assembly. Institutional archetype: follows the Universal House of Justice.",
 "The earth is but one country.",
 "Holds that Jesus was one Manifestation of God among several (§3.2).",
 "Receptive to progressive revelation, pluralism, freedom of religion and reserving the Universal House of Justice to men.",
 "Closed to the finality of revelation in any single Manifestation.")
a("drz","The Druze Religious Sheikh","A religious sheikh (ʿuqqāl) of the Druze community.",
 "The call is closed; we keep the faith among ourselves.",
 "Holds that the community should stay closed to converts (§3.31).",
 "Receptive to marriage within the community and not seeking converts.",
 "Closed to opening the daʿwa and to interfaith marriage.")
a("sam","The Samaritan Priest","A priest of the Samaritan community on Mount Gerizim.",
 "The Torah of Moses alone, on Mount Gerizim.",
 "Holds that only the written Torah is binding (§3.6).",
 "Receptive to admitting outsiders through marriage under strict conditions and not seeking converts.",
 "Closed to the rabbinic Oral Torah and to open conversion.")
a("crit","The Historical-Critical Scholar","An academic scholar of the Bible and the Qur'an who reads texts historically.",
 "Every scripture has a history.",
 "Holds that religious speech should be free of blasphemy law (§3.27).",
 "Receptive to Scripture as human witness, the Jerusalem Declaration, Genesis as ancient literature and reading the Qur'an in its context.",
 "Closed to inerrancy and to claims that tradition has never changed.")
a("sur","The Survivor Advocate","An advocate for survivors of clergy abuse, working across churches and synagogues.",
 "Protect the child first.",
 "Holds that the state, and independent bodies, should handle abuse and that reporting should override the seal of confession (§3.38, 3.39).",
 "Receptive to independent safeguarding and mandatory reporting.",
 "Closed to internal processes alone.")
assert list(A)==[ID[k] for k in ORDER]
