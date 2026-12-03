# Dharma archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["adv","vai","pri","ref","hnt","amb","the","tib","zen","pur","sec","jai","sik","con","dao","shi","prc","tem","rat","sch"]
ID={k:"dha-"+v for k,v in dict(adv="advaita-teacher",vai="vaishnava-devotee",pri="traditionalist-priest",ref="hindu-reformer",
    hnt="hindu-nationalist-organiser",amb="ambedkarite-buddhist",the="theravada-monk",tib="tibetan-lama",zen="zen-teacher",
    pur="pure-land-priest",sec="buddhist-modernist",jai="jain-ascetic",sik="gurdwara-committee-official",con="confucian-scholar",
    dao="daoist-priest",shi="shrine-association-priest",prc="state-religious-affairs-official",tem="temple-board-trustee",
    rat="rationalist-critic",sch="historian-of-religion").items()}
DEF={2:((20,20),60),3:((15,15,15),60)}
M=[
 {"adv":((-20,90,-40),35),"vai":((75,-40,-30),40),"jai":((75,-50,-40),35),"the":((-60,-50,78),40),"sec":((-30,-20,60),65),"pri":((65,40,-50),40),"tib":((-40,-30,75),40)}, #1 self
 {"tib":((78,-20,-30),40),"the":((75,0,-20),45),"sec":((-30,40,85),70),"jai":((70,-30,-40),35),"rat":((-70,0,60),55),"zen":((10,60,30),60),"sch":((0,20,60),75)}, #2 rebirth
 {"jai":((88,-50,-10),35),"the":((75,-40,30),45),"vai":((-20,78,-30),40),"sik":((-20,75,0),40),"sec":((-10,-30,72),65),"pri":((60,40,-30),45)}, #3 karma
 {"vai":((-30,-30,88),35),"the":((78,-40,-40),35),"adv":((-20,78,-30),40),"sik":((-30,-20,75),40),"pur":((20,-30,65),45)}, #4 liberation
 {"zen":((86,-20,20),45),"the":((-40,78,10),40),"tib":((-10,70,40),45),"sec":((0,30,65),70),"sch":((0,20,60),75)}, #5 sudden/gradual
 {"the":((82,30,-20),40),"jai":((70,20,-30),40),"tib":((10,78,-10),45),"con":((-60,0,78),40),"sik":((-50,10,78),40),"shi":((-60,20,75),40),"pur":((-10,60,40),50)}, #6 birth harm
 {"adv":((88,-20,-40),35),"vai":((-40,78,30),40),"pri":((40,40,30),55),"ref":((70,30,-10),55),"tem":((10,40,60),50)}, #7 brahman
 {"pur":((-40,88,10),35),"zen":((78,-30,30),40),"sec":((60,-40,20),65),"tib":((30,20,60),55)}, #8 self/other power
 {"vai":((86,-10,-60),35),"tem":((78,0,-60),40),"pri":((70,20,-50),45),"ref":((-20,72,10),55),"sik":((-60,-10,78),35),"amb":((-60,-20,75),40),"jai":((65,20,-30),45)}, #9 image
 {"dao":((-20,10,86),40),"con":((40,75,0),50),"prc":((-30,60,0),40),"rat":((-50,65,0),55),"sch":((30,40,30),75),"shi":((60,0,20),50)}, #10 heaven
 {"ref":((88,30,-30),45),"adv":((75,30,-20),45),"tib":((30,78,-20),50),"hnt":((40,10,60),40),"sik":((40,50,10),50),"amb":((-30,10,60),45),"the":((-20,40,60),45)}, #11 paths
 {"the":((84,30,-40),40),"tib":((-30,70,78),45),"zen":((-20,40,75),50),"sec":((30,60,20),65)}, #12 composites
 {"pri":((88,10,-60),35),"ref":((30,78,-30),45),"hnt":((60,40,-50),40),"adv":((75,20,-50),40),"amb":((-70,-30,85),35),"jai":((-60,-20,78),40),"sik":((-40,0,72),40),"the":((-50,-20,70),45)}, #13 vedas -> amb 85? fix below
 {"tib":((88,-20,-30),40),"adv":((75,-10,-20),45),"zen":((70,-10,20),50),"sik":((-30,85,-20),40),"sec":((-30,10,78),65),"rat":((-60,0,70),55)}, #14 guru -> sik 85? fix below
 {"sik":((88,-80),25),"sch":((30,40),75),"ref":((20,60),60),"tem":((10,40),55)}, #15 sikh guru
 {"tib":((90,-80,10),25),"prc":((-80,78,-40),20),"sec":((60,-60,40),65),"sch":((30,10,40),75),"the":((40,-30,20),55),"rat":((20,-40,60),55)}, #16 dalai lama
 {"the":((-50,88,10),35),"tib":((78,-20,20),45),"zen":((70,-20,30),50),"pur":((70,-20,20),50),"sch":((-20,10,75),80),"sec":((-10,20,72),70)}, #17 sutras
 {"sec":((86,-60,20),60),"the":((-20,78,60),35),"tib":((65,-10,30),50),"amb":((70,-30,10),50),"sch":((40,0,40),75)}, #18 bhikkhuni
 {"amb":((-90,-40,88),30),"pri":((60,40,-50),40),"ref":((-50,78,30),50),"hnt":((-20,70,20),45),"sik":((-70,-10,78),40),"rat":((-80,-20,78),50),"the":((-60,-10,65),50)}, #19 caste
 {"jai":((90,-20,-70),25),"vai":((78,10,-50),40),"tib":((-20,30,70),45),"the":((-10,40,70),45),"sik":((40,60,-10),45),"pri":((60,40,-30),45)}, #20 diet
 {"jai":((90,-70,-30),25),"sik":((-50,78,30),40),"hnt":((-40,72,20),40),"the":((30,-60,70),45),"zen":((40,-40,60),50),"ref":((70,-30,30),50)}, #21 violence
 {"sik":((-60,88,-10),35),"the":((78,-30,20),40),"jai":((75,-30,20),40),"pri":((20,30,75),45),"con":((-40,75,20),45),"pur":((-30,70,10),50)}, #22 renunciation
 {"con":((86,30,-30),35),"sch":((10,60,40),75),"sec":((-30,20,70),65),"rat":((-50,20,72),55),"dao":((20,40,10),55)}, #23 filial piety
 {"con":((90,-60),30),"dao":((-30,78),45),"shi":((70,-20),45),"zen":((40,30),55),"pri":((65,-20),45)}, #24 ritual
 {"prc":((-40,84,20),35),"con":((70,40,30),45),"sch":((20,30,78),80),"dao":((20,-10,60),50),"rat":((-50,70,10),55)}, #25 confucianism
 {"dao":((-50,88),35),"sch":((40,60),80),"prc":((20,40),50),"sec":((60,20),65),"con":((40,30),55)}, #26 daoism
 {"sik":((90,-50),30),"sch":((0,75),80),"sec":((-10,60),65),"ref":((-10,60),60)}, #27 who is a sikh
 {"hnt":((78,30,-20),40),"pri":((70,-10,-20),45),"ref":((50,60,10),55),"sch":((-10,20,86),80),"sec":((-10,60,40),65),"rat":((-30,40,60),60),"tem":((65,30,-10),50)}, #28 yoga
 {"shi":((-50,88,30),35),"sch":((40,-10,78),75),"rat":((70,-40,30),55),"pur":((70,-20,20),50),"zen":((40,0,50),55),"sec":((60,0,40),65)}, #29 shinto
 {"amb":((-90,88),25),"hnt":((78,-60),35),"ref":((70,-20),50),"the":((-50,78),40),"sch":((0,60),75),"pri":((65,-30),45)}, #30 buddhism/hinduism
 {"hnt":((88,-70,-60),25),"ref":((-40,78,30),50),"amb":((-80,10,78),35),"rat":((-80,20,78),50),"pri":((60,0,-30),45),"sik":((-50,20,60),45),"sch":((-30,40,50),75)}, #31 hindutva
 {"amb":((86,-60),30),"hnt":((-60,78),35),"sec":((70,-30),65),"pri":((-30,60),45),"rat":((70,-30),55),"tem":((-20,65),45)}, #32 conversion
 {"ref":((-10,40,82),55),"the":((78,-30,20),40),"shi":((40,-30,60),45),"rat":((-50,75,30),55),"hnt":((70,-40,20),40),"prc":((-50,20,60),35),"sec":((-40,70,30),65)}, #33 state privilege
 {"hnt":((90,-70),25),"pri":((78,-30),40),"amb":((-70,78),40),"rat":((-60,75),55),"jai":((70,-20),45),"tem":((70,-20),45)}, #34 cow
 {"tem":((86,-60),30),"pri":((78,-40),35),"hnt":((70,-30),40),"ref":((-40,78),55),"rat":((-70,78),55),"amb":((-60,75),45),"sik":((-50,70),45)}, #35 sabarimala
 {"zen":((88,-20,-50),40),"the":((-10,75,40),40),"sec":((78,-30,-60),65),"sch":((30,20,-20),75),"amb":((78,-30,-40),45),"tib":((60,30,-30),50),"hnt":((10,-20,60),40)}, #36 monks politics
 {"prc":((-70,85),35),"pri":((78,-40),40),"rat":((-80,78),50),"dao":((70,-20),45),"tem":((65,-20),45),"sec":((-50,70),65)}, #37 astrology
 {"pur":((-60,88),35),"the":((78,-50),35),"tib":((70,-20),45),"zen":((10,70),55),"sch":((10,40),75)}, #38 clergy
 {"con":((40,84),40),"dao":((78,10),40),"shi":((70,30),45),"tib":((70,10),50),"rat":((-50,78),55),"sec":((-20,70),65),"pri":((75,10),45)}, #39 ancestors
 {"tib":((88,-40),35),"the":((-30,70),40),"ref":((-40,72),50),"adv":((20,30),55),"sch":((30,30),80)}, #40 tantra
 {"rat":((-80,88),40),"vai":((60,-10),45),"tem":((65,0),45),"sec":((-50,70),65),"the":((-30,70),45),"sik":((-30,60),45)}, #41 godmen
 {"sec":((-10,88,0),65),"hnt":((60,-30,70),35),"sch":((40,30,60),75),"pur":((70,10,20),50),"tib":((40,65,10),50),"the":((65,20,30),45),"ref":((20,70,0),55)}, #42 abroad
]
# fix two over-80 duplicates noted inline: topic 13 central = pri, topic 14 central = tib
M[12]["amb"]=((-70,-30,78),35); M[13]["sik"]=((-30,78,-20),40)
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
a("adv","The Advaita Vedānta Teacher","A teacher in Śaṅkara's non-dual tradition of Vedānta.",
 "You are already what you seek.",
 "Holds that the self is Brahman and that ultimate reality is without qualities (§3.1, 3.7).",
 "Receptive to religious pluralism, a living guru and Vedic authority, because all serve the knowledge of the one reality.",
 "Closed to the claim that difference between God and souls is ultimate.")
a("vai","The Vaiṣṇava Bhakti Devotee","A devotee of Viṣṇu–Kṛṣṇa in a theistic Vedānta lineage.",
 "Liberation is to serve God in love forever.",
 "Holds that liberation is eternal loving service and that the deity is truly present in the consecrated image (§3.4, 3.9).",
 "Receptive to a personal Brahman, karma under God and vegetarianism, which fit a life of devotion.",
 "Closed to non-dual dissolution of the self and to rejecting image worship.")
a("pri","The Traditionalist Brahmin Priest","A temple and household priest learned in the Vedas and ritual.",
 "The Veda is the root of dharma.",
 "Holds that the Vedas are eternal revelation (§3.13).",
 "Receptive to astrology, ancestor rites, the temple's customs and cow protection as parts of a ritual order.",
 "Closed to reformers who discard rituals and to conversion campaigns.")
a("ref","The Hindu Reformer","A modern Hindu in the tradition of Vivekananda, Gandhi and the reform movements.",
 "Truth is one; the sages call it by many names.",
 "Holds that all paths lead to the same summit and that the state should keep principled distance while supporting all faiths (§3.11, 3.33).",
 "Receptive to varṇa by qualities rather than birth, open temple entry and yoga for all.",
 "Closed to untouchability and to Hindutva's exclusive nationalism.")
a("hnt","The Hindu Nationalist Organiser","An activist in a Hindutva cultural organisation. Modelled on its published founding texts and public positions.",
 "India's nationhood is Hindu civilisation.",
 "Holds that Hindutva is India's civilisational identity and that cow slaughter should be banned (§3.31, 3.34).",
 "Receptive to regulating conversion, treating Buddhism as part of the Hindu family and yoga as Hindu heritage.",
 "Closed to the view that Hindu identity has no place in the nation.")
a("amb","The Ambedkarite Buddhist","A Dalit Buddhist in the movement founded by B. R. Ambedkar in 1956.",
 "Caste must be annihilated, not reformed.",
 "Holds that caste must be abolished, that Buddhism is a separate religion and that conversion is a basic freedom (§3.19, 3.30, 3.32).",
 "Receptive to rejecting Vedic authority, open temple entry and socially engaged Buddhism.",
 "Closed to birth-based varṇa and to absorbing the Buddha as an avatar of Viṣṇu.")
a("the","The Theravāda Monk","A senior monk of the Theravāda tradition in Sri Lanka or Southeast Asia.",
 "Birth is suffering; the holy life ends it.",
 "Holds that coming into existence is a harm to be escaped, that only the elements of experience are ultimately real, and that only the early discourses are the Buddha's word (§3.6, 3.12, 3.17).",
 "Receptive to renunciation, the invalidity of revived nuns' ordination and a foremost place for Buddhism.",
 "Closed to married clergy and to treating the Mahāyāna sūtras as authentic.")
a("tib","The Tibetan Buddhist Lama","A reincarnate lama of a Tibetan Buddhist school in exile.",
 "Without the guru, no realisation.",
 "Holds that a living guru is indispensable, that the Gaden Phodrang Trust alone should recognise the next Dalai Lama, and that Tantra is a valid swift path (§3.14, 3.16, 3.40).",
 "Receptive to literal rebirth, the precious human birth and the Mahāyāna sūtras.",
 "Closed to state-controlled recognition of reincarnations.")
a("zen","The Zen Teacher","A Zen teacher in the Sōtō or Rinzai lineage.",
 "Look directly at your own nature.",
 "Holds that awakening is sudden and that monks and teachers should engage for justice and peace (§3.5, 3.36).",
 "Receptive to self-power practice, emptiness and the Mahāyāna sūtras.",
 "Closed to treating awakening as a ladder of stages.")
a("pur","The Pure Land Priest","A married priest of the Jōdo Shinshū tradition in Japan.",
 "Entrust yourself to Amida's vow.",
 "Holds that salvation is through Amida's other-power and that married clergy is legitimate (§3.8, 3.38).",
 "Receptive to the householder path, the Mahāyāna sūtras and heritage communities' leadership abroad.",
 "Closed to the claim that only celibate monks are true clergy.")
a("sec","The Buddhist Modernist Teacher","A lay meditation teacher in a Western convert sangha.",
 "Practise now; you need not believe in rebirth.",
 "Holds that rebirth should be set aside, that full ordination for women should be restored and that teachings are open to all to adapt (§3.2, 3.18, 3.42).",
 "Receptive to psychological karma, self-reliance and historical criticism of the canons.",
 "Closed to astrology and to state control of religion.")
a("jai","The Jain Ascetic","A Jain renunciant of the Śvetāmbara or Digambara order.",
 "Do no harm to any living being.",
 "Holds that karma is an impersonal law, that vegetarianism is required and that non-violence is absolute (§3.3, 3.20, 3.21).",
 "Receptive to an enduring self (jīva), renunciation and cow protection.",
 "Closed to righteous violence and to Vedic authority.")
a("sik","The Gurdwara Committee Official","An official of a central Sikh gurdwara management body. Institutional archetype; positions follow the SGPC's Sikh Rehat Maryada.",
 "The Guru Granth Sahib is the eternal Guru.",
 "Holds that the Guru Granth Sahib alone is the Guru, that a Sikh is as the Rehat Maryada defines, and that the householder path is the spiritual path (§3.15, 3.22, 3.27).",
 "Receptive to scripture as guru, righteous force when all else fails and the abolition of caste.",
 "Closed to living human gurus and to image worship.")
a("con","The Confucian Scholar","A scholar of the Confucian classics active in the contemporary revival.",
 "Subdue the self and return to ritual.",
 "Holds that filial piety is a near-absolute duty, that ritual makes us human and that ancestor rites are remembrance (§3.23, 3.24, 3.39).",
 "Receptive to Heaven as the order of nature, the householder path and Confucianism's religious dimension.",
 "Closed to the view that life itself is a harm.")
a("dao","The Daoist Priest","An ordained Daoist priest of the Zhengyi or Quanzhen order.",
 "The Dao that can be named is not the constant Dao.",
 "Holds that the Dao is beyond Heaven's will and that philosophical and religious Daoism are one tradition (§3.10, 3.26).",
 "Receptive to ancestor rites, auspicious timing and ritual as practice.",
 "Closed to separating the Daodejing from Daoist religion.")
a("shi","The Shrine Association Priest","A priest of a national association of Shinto shrines. Institutional archetype.",
 "Shrine rites are the customs of the people.",
 "Holds that Shinto is a civic and national tradition (§3.29).",
 "Receptive to ritual propriety, ancestor rites and the affirmation of life in this world.",
 "Closed to the claim that Shinto is merely a modern construction.")
a("prc","The State Religious Affairs Official","An official of a state religious-affairs administration. Institutional archetype; positions follow published government statements.",
 "Religions must adapt to the society they live in.",
 "Holds that Confucianism is a cultural and ethical heritage rather than a religion, and that astrology is superstition (§3.25, 3.37).",
 "Receptive to state approval of reincarnations through the Golden Urn and to a unified Daoist heritage.",
 "Closed to the Gaden Phodrang Trust's sole authority over recognition.")
a("tem","The Temple Board Trustee","A trustee on a statutory Hindu temple administration board. Institutional archetype.",
 "The temple's customs belong to its deity.",
 "Holds that the temple's age custom at Sabarimala should be upheld (§3.35).",
 "Receptive to the presence of the deity in the image, regulating conversion and cow protection.",
 "Closed to courts deciding questions of temple theology.")
a("rat","The Rationalist Critic","An activist in an organised rationalist and anti-superstition movement.",
 "Show me the evidence.",
 "Holds that guru miracle claims invite exploitation (§3.41).",
 "Receptive to abolishing caste, open temple entry, secular national identity and treating astrology as superstition.",
 "Closed to miracles, astrology and literal rebirth.")
a("sch","The Historian of Religion","An academic historian of Asian religions.",
 "Every tradition has a history.",
 "Holds that modern postural yoga is a modern hybrid (§3.28).",
 "Receptive to reading all canons as historical layers, to 'Shinto' as a constructed category and to Chinese religion as diffused.",
 "Closed to claims of unchanging, timeless traditions.")
assert list(A)==[ID[k] for k in ORDER]
