# Dance archetypes. Activity skin (guide §4.3): one per-pole rating set per topic (how strongly the holder practises or
# embraces each way of dancing or running the floor, -100..100), serialised as "a,b,c" strings with no openness part;
# intensity is derived by build. Design rule (owner ruling 15): exactly one 80+ (central) holder per topic, and no
# archetype is central on more than 3 topics.
from topics import T
A = {}
ORDER=["tra","neo","mun","lin","blk","wcs","sal","cub","bac","dom","kiz","qsw","ctr","org","con","fes","saf","tea","istd","ndca","wdsf","cmp","sch","hlt","phy","soc","cri"]
ID={k:"dan-"+v for k,v in dict(tra="milonguero",neo="neotango-dj",mun="mundial-organiser",lin="lindy-hop-historian",
    blk="black-vernacular-dance-artist",wcs="west-coast-swing-pro",sal="salsa-congress-instructor",cub="cuban-casino-teacher",
    bac="sensual-bachata-instructor",dom="dominican-bachatero",kiz="angolan-kizomba-teacher",qsw="queer-switch-dancer",
    ctr="contra-caller",org="folk-society-organiser",con="consent-educator",fes="swing-festival-organiser",
    saf="safesport-officer",tea="tea-dance-regular",istd="teaching-society-examiner",ndca="pro-am-studio-teacher",
    wdsf="dancesport-federation-official",cmp="amateur-ballroom-competitor",sch="schools-dance-teacher",
    hlt="dance-for-parkinsons-teacher",phy="dance-physiotherapist",soc="casual-social-dancer",cri="dance-studies-scholar").items()}
M=[
 {"qsw":(-70,60,85),"con":(-40,70,50),"wcs":(-20,70,40),"tea":(75,-20,-50),"wdsf":(70,0,-40),"ctr":(-30,65,50),"tra":(60,10,-40),"neo":(-30,60,50),"fes":(-20,65,40),"ndca":(10,65,20)}, #1 who leads
 {"wcs":(-30,85),"tea":(70,-20),"istd":(60,20),"tra":(65,30),"bac":(40,40),"con":(-10,60),"qsw":(-20,70),"blk":(0,65)}, #2 follower's voice
 {"ctr":(80,-30,40),"qsw":(-40,75,30),"wcs":(20,30,70),"istd":(40,-10,65),"sch":(56,10,30),"tea":(70,-50,-30),"fes":(20,40,60)}, #3 learning both roles
 {"ctr":(-40,30,85),"tea":(72,30,-60),"istd":(10,70,0),"wcs":(-10,70,10),"qsw":(-70,50,75),"org":(10,40,60),"tra":(56,20,-40)}, #4 role names
 {"qsw":(-70,85,56),"wdsf":(78,-40,-20),"mun":(-30,75,0),"ndca":(-20,72,0),"cmp":(50,30,10),"tea":(60,-20,-10),"con":(-40,70,30)}, #5 couples in competition
 {"fes":(82,40,-50),"qsw":(-40,10,70),"con":(-20,30,60),"org":(20,65,30),"soc":(0,60,40),"wcs":(30,50,20),"lin":(60,40,-20)}, #6 role balance
 {"tra":(-40,90,40),"con":(78,40,-50),"tea":(20,0,70),"fes":(70,20,-30),"soc":(65,10,20),"neo":(60,40,-20),"mun":(0,70,30),"qsw":(70,20,-60)}, #7 how to ask
 {"con":(90,-20),"soc":(20,75),"tea":(30,65),"fes":(70,50),"tra":(60,30),"saf":(75,0),"sch":(30,60)}, #8 saying no
 {"tra":(82,-20),"con":(-50,78),"fes":(-30,70),"neo":(40,40),"mun":(60,10),"qsw":(-10,60)}, #9 close embrace
 {"fes":(85,-30),"lin":(-20,70),"con":(70,30),"wcs":(30,40),"saf":(60,0),"phy":(65,-10)}, #10 aerials
 {"fes":(82,-40),"con":(78,-40),"tea":(-30,60),"soc":(-20,62),"lin":(20,40),"tra":(50,10)}, #11 unsolicited teaching
 {"org":(40,-20,85),"saf":(75,-60,0),"fes":(75,-40,30),"soc":(-20,65,30),"con":(70,-50,20),"ctr":(40,0,60),"tra":(-20,60,0)}, #12 codes of conduct
 {"saf":(10,88),"org":(78,20),"fes":(70,30),"con":(40,65),"soc":(40,0),"wdsf":(20,60)}, #13 reporting harassment
 {"tea":(82,-30),"tra":(78,-50),"istd":(75,0),"wcs":(-30,70),"sal":(-20,60),"fes":(20,40)}, #14 line of dance
 {"tra":(85,-10,-80),"neo":(-30,40,75),"mun":(40,70,-30),"cri":(20,40,20)}, #15 milonga music
 {"lin":(88,-20),"wcs":(-10,60),"neo":(-20,60),"blk":(70,30),"fes":(60,30)}, #16 lindy sources
 {"sal":(30,85,-10),"bac":(62,20,0),"cub":(-20,10,78),"soc":(40,0,30)}, #17 salsa timing
 {"bac":(-10,85,40),"dom":(78,-50,0),"sal":(20,40,60),"neo":(-10,30,60),"cri":(50,-20,0)}, #18 bachata styles
 {"kiz":(88,-50),"bac":(20,62),"cri":(60,0),"dom":(60,0)}, #19 kizomba
 {"wcs":(40,82,60),"blk":(65,-30,0),"lin":(56,-30,-20),"neo":(0,30,65)}, #20 WCS music
 {"blk":(85,-40),"neo":(-20,70),"lin":(60,-10),"qsw":(10,56)}, #21 blues or fusion
 {"istd":(82,10,-20),"ndca":(20,75,-10),"soc":(-20,10,70),"cmp":(70,20,-30),"wdsf":(75,-10,-20),"tea":(30,20,60)}, #22 intl vs american
 {"istd":(88,-30),"soc":(-30,70),"lin":(-10,60),"ndca":(70,0),"wcs":(-10,56),"tea":(60,20)}, #23 syllabus
 {"istd":(85,-30),"lin":(-20,70),"blk":(-30,65),"ndca":(60,10),"tra":(-30,60),"sch":(40,40)}, #24 teacher qualifications
 {"sch":(88,10,30),"wdsf":(30,70,0),"cmp":(10,65,10),"dom":(20,-20,70),"kiz":(10,-10,65),"istd":(40,56,0)}, #25 schools
 {"con":(85,-40),"soc":(-20,60),"fes":(60,30),"sch":(70,0),"org":(40,56)}, #26 consent in class
 {"sch":(80,-20),"fes":(70,-10),"cmp":(-30,70),"ctr":(70,-30),"wcs":(65,0),"tea":(0,40)}, #27 rotating partners
 {"wdsf":(30,85,-60),"cmp":(70,40,-50),"wcs":(65,0,-20),"soc":(-30,-30,65),"tra":(-20,-20,60),"lin":(10,0,40)}, #28 judging systems
 {"wcs":(88,-20),"cmp":(-30,78),"wdsf":(-10,75),"soc":(40,0)}, #29 jack and jill
 {"wdsf":(90,-60),"blk":(-40,70),"cri":(-20,65),"cmp":(70,-20),"tra":(-30,50)}, #30 olympics
 {"ndca":(88,-40),"cmp":(-40,70),"cri":(-20,60),"tea":(40,10)}, #31 pro-am
 {"wdsf":(85,-40),"ndca":(-20,60),"cmp":(40,30),"sch":(60,-10)}, #32 dress rules
 {"wdsf":(75,-60),"cmp":(-30,80),"ndca":(-20,70),"istd":(40,20)}, #33 rival federations
 {"mun":(90,-30),"tra":(-30,75),"neo":(-20,60),"cri":(0,56)}, #34 tango championships
 {"hlt":(88,-20),"phy":(30,65),"soc":(-10,60),"sch":(40,30),"tea":(50,40)}, #35 dance as medicine
 {"phy":(-60,85),"cmp":(65,-20),"hlt":(-40,75)}, #36 dancing through pain
 {"phy":(-30,80),"tra":(70,-40),"cmp":(70,-30),"wcs":(-20,60),"lin":(-30,65),"hlt":(-20,60)}, #37 heels
 {"lin":(85,-20),"ctr":(78,-20),"tra":(-20,72),"neo":(0,70),"blk":(70,20),"org":(70,0)}, #38 live music
 {"blk":(85,-50,40),"lin":(40,-20,78),"fes":(30,-10,70),"soc":(-20,58,30),"cri":(60,-40,50),"qsw":(40,-20,60)}, #39 who owns lindy
 {"dom":(82,-20),"cri":(-30,78),"mun":(75,-30),"kiz":(75,-10),"tra":(40,30)}, #40 heritage listing
 {"cri":(-50,82),"sal":(62,10),"bac":(58,20),"ndca":(56,0),"kiz":(-30,70),"dom":(-20,65)}, #41 selling passion
 {"org":(-20,82),"ndca":(72,-20),"ctr":(-10,70),"lin":(10,60),"sal":(60,0)}, #42 studios or clubs
 # --- Giving and Receiving (directional pairs, added 2026-12-02 after the freeze; each value pair is (give, receive)) ---
 {"qsw":(80,80),"wcs":(45,78),"cmp":(60,40),"tra":(70,60),"tea":(65,50),"con":(30,30),"ctr":(40,50),"ndca":(55,30),"istd":(60,60),"blk":(50,60),"neo":(20,50),"fes":(30,40),"sch":(40,40),"soc":(40,50)}, #43 lead / follow
 {"con":(85,40),"tra":(60,70),"fes":(70,40),"soc":(30,50),"org":(40,40),"neo":(40,40),"saf":(50,40),"tea":(70,30),"qsw":(60,50)}, #44 asking / being asked
 {"saf":(70,85),"con":(78,70),"fes":(70,65),"soc":(40,60),"tra":(60,60),"tea":(30,60),"sch":(40,60),"org":(50,60),"qsw":(60,60)}, #45 saying no / hearing no
 {"kiz":(88,78),"bac":(70,70),"tra":(78,78),"neo":(-10,30),"con":(10,40),"saf":(-10,20),"fes":(30,40),"soc":(20,30),"hlt":(0,30),"phy":(0,20),"wcs":(0,10)}, #46 holding / being held
 {"lin":(82,70),"fes":(70,60),"blk":(60,50),"wcs":(40,50),"phy":(-20,-30),"saf":(10,0),"con":(30,20),"cmp":(30,30),"sch":(-30,-20),"tra":(-60,-30),"org":(-30,-30)}, #47 basing / flying
 {"ndca":(85,60),"istd":(70,60),"sch":(65,70),"con":(-40,30),"soc":(-30,40),"tra":(-20,30),"cri":(30,60),"hlt":(60,50),"phy":(60,40),"wcs":(20,60),"tea":(-10,20),"fes":(10,40),"org":(10,30)}, #48 giving / receiving feedback
]
assert len(M)==len(T)
def val(i,k):
    v=M[i].get(k,(0,)*len(T[i]["poles"])); assert len(v)==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k))) for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Practises at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("tra","The Milonguero","A Buenos Aires social tango dancer of long standing who dances at traditional milongas.",
 "One look across the room, one tanda, and the embrace says the rest.",
 "Keeps the milonga's codes because they make an improvised dance between strangers work: invites by cabeceo, dances in close embrace and wants golden-age music in tandas (§3.7, 3.9, 3.15).",
 "The line of dance, recorded music, heels and the traditional pairing, because they are part of the same codes; can hear a mix of newer tango, since living orchestras still play for dancers.",
 "Neotango sets and judged championships, because they pull the dance away from the floor; teaching on the social floor, because it breaks the embrace.")
a("neo","The Neotango DJ","A DJ and dancer who runs alternative tango nights in a European city.",
 "Tango is a way of moving, not a museum.",
 "Plays alternative music and welcomes fusion and open roles, because new music brings new dancers (§3.15, 3.21).",
 "Fusion, open roles and DJs, because the music matters more than the era; social dancing over contests, because tango is improvised.",
 "Golden-age-only rules, because they lock out younger dancers; championships as tango's measure, because they reward show over feeling.")
a("mun","The Mundial Organiser","A cultural official who helps run Buenos Aires's tango world championship. Institutional archetype: follows the Reglamento Tango BA Mundial de Baile 2026.",
 "Free to enter, any nationality, any gender: the world dances in Buenos Aires.",
 "Runs a free championship open to couples of any gender, because tango is the city's heritage and the world's (§3.34, 3.5, 3.40).",
 "A mix of old and new tango, the cabeceo and heritage listing, because UNESCO describes tango as tradition that adapts.",
 "The view that competition corrupts tango, because the salon category judges the dance as it is danced socially.")
a("lin","The Lindy Hop Historian","A swing teacher and archivist who studies the Savoy-era films and talks with elders' families.",
 "Watch the clips, read the history, hire the band.",
 "Learns from the sources and wants Lindy hop danced to live music, because the dance and the music grew together (§3.16, 3.38).",
 "Crediting the dance's roots, airsteps with a rehearsed partner and community-recognised teachers, because that is how the originators passed the dance on.",
 "A Lindy hop cut loose from its history, because it stops being Lindy hop; syllabus-only teaching, because vernacular dance was never examined.")
a("blk","The Black Vernacular Dance Artist","A Black jazz and blues dancer and teacher who works in mostly white swing scenes.",
 "This is our dance; credit it, and pay the people who carry it.",
 "Keeps blues idioms and wants Lindy scenes to centre Black originators and artists, because the dances are African American culture and Black dancers were often left out of the revival (§3.21, 3.39).",
 "Learning from the sources, live music and community-recognised teachers, because they keep the culture's own ways of passing on the dance.",
 "The claim that Lindy hop simply belongs to everyone, because it erases who made it; Olympic sport, because scoring strips out the culture.")
a("wcs","The West Coast Swing Pro","A touring West Coast Swing champion and teacher.",
 "The follow is half the conversation.",
 "Dances WCS as a conversation, to contemporary music, and competes in Jack and Jills, because improvising with any partner is the dance's test (§3.2, 3.20, 3.29).",
 "Open roles, a second role later and relative-placement judging, because WSDC rules already work that way.",
 "The follow as a passive executor, because it wastes half the dance; fixed lanes, because WCS is a slot dance.")
a("sal","The Salsa Congress Instructor","A New York-style salsa instructor who teaches at international congresses.",
 "On 2, with the conga.",
 "Dances and teaches salsa on 2, because it sits with the percussion (§3.17).",
 "Bachata fusion, commercial studios and marketing that draws beginners, because congress teaching is a living.",
 "Line-of-dance rules for slot dances, because salsa does not travel round the room.")
a("cub","The Cuban Casino Teacher","A Cuban-born teacher who runs casino and rueda classes abroad.",
 "Salsa is a party in a circle.",
 "Teaches Cuban casino and rueda, because it keeps the dance social and close to its roots (§3.17).",
 "Social dancing and community clubs, because casino is learned among friends.",
 "Treating congress styles as the only salsa, because it hides Cuba's own dance.")
a("bac","The Sensual Bachata Instructor","A congress instructor in sensual bachata who also teaches salsa on 1.",
 "Connection first, waves second, show last.",
 "Teaches sensual bachata, because its waves and close lines express the music's romance (§3.18).",
 "Urban kiz, salsa on 1 and conversation-style following, because congress dancers mix styles; romance in marketing, because it draws beginners.",
 "Treating the Dominican style as the only real bachata, because dances grow abroad.")
a("dom","The Dominican Bachatero","A Dominican dancer and musician who teaches bachata as danced at home.",
 "Bachata is ours, and it is danced at every party.",
 "Backs heritage listing and dances Dominican-style bachata, because UNESCO names it Dominican vernacular culture (§3.40, 3.18).",
 "Family and community dancing, Angolan kizomba's claim and culture-first marketing, because origins deserve credit.",
 "Sensual bachata presented as bachata's highest form, because it sidelines the people who made the dance.")
a("kiz","The Angolan Kizomba Teacher","An Angolan teacher working in Luanda and the diaspora.",
 "Kizomba is Angolan, and semba is its mother.",
 "Dances Angolan kizomba and backs its UNESCO candidacy, because the name and the dance come from Angola (§3.19, 3.40).",
 "Heritage listing, family dancing and culture-first marketing, because they keep the dance tied to its people.",
 "Urban kiz sold as kizomba and passion-only marketing, because both detach the dance from Angola.")
a("qsw","The Queer Switch Dancer","A queer swing and blues dancer who leads and follows.",
 "Roles are jobs, not genders.",
 "Switches roles and competes in any-gender couples, because the lead/follow skill has nothing to do with sex (§3.1, 3.5).",
 "Learning both roles, neutral role names, open registration and fusion, because they make room for every dancer.",
 "Man-leads rules, gendered calls and man-woman-only competition, because they exclude dancers like them.")
a("ctr","The Contra Caller","A contra and square dance caller who calls with larks and robins or positional terms.",
 "Call the dance, not the dancers' sex.",
 "Calls with neutral or positional terms and tells beginners to keep one role, because clear calls serve both newcomers and dancers put off by gendered words (§3.4, 3.3).",
 "Live music, non-profit societies and rotation, because contra is a community dance with a band.",
 "Gendered calling as the only option, because it is a barrier for some dancers.")
a("org","The Folk-Society Organiser","Organiser of a volunteer-run folk and contra dance society. Institutional archetype: follows the CDSS Community Culture and Safety Toolkit.",
 "Etiquette first; absolute rules where needed; due process always.",
 "Separates etiquette from absolute rules and runs a non-profit club, as the CDSS toolkit advises (§3.12, 3.42).",
 "A confidential internal process, live music, neutral terms and target ratios, because the toolkit leaves each community to decide.",
 "Commercial ownership of the dance, because it prices out the community.")
a("con","The Consent Educator","A dancer who trains organisers and teachers in consent and safety.",
 "A no is a complete sentence.",
 "Teaches that 'no' needs no reason and that consent is technique, because touch between strangers needs free consent (§3.8, 3.26).",
 "Spoken asking, asking before close embrace, no unsolicited teaching and written codes, because each makes consent explicit.",
 "'Yes as a rule' and close embrace by default, because they press people to accept touch.")
a("fes","The Swing Festival Organiser","Runs a large international Lindy hop festival.",
 "A safe floor is a full floor.",
 "Balances roles at registration, keeps aerials off the social floor and bans unsolicited teaching, because a festival must work for hundreds of strangers (§3.6, 3.10, 3.11).",
 "Written codes, crediting roots and rotation, because they make the event fair and safe.",
 "Open registration with no ratio, because unbalanced classes leave paying dancers standing.")
a("saf","The SafeSport Officer","A compliance officer for a US dancesport body. Institutional archetype: applies the U.S. Center for SafeSport Code (USOPC lists USA Dance as a Recognized Sport Organization for DanceSport).",
 "Independent investigation, written rules, training every year.",
 "Wants reports handled by an independent body, because insiders have conflicts of interest (§3.13).",
 "Written codes, the right to decline and keeping risky moves off crowded floors, because each lowers risk.",
 "Informal norms in place of rules, because they leave the vulnerable without recourse.")
a("tea","The Tea-Dance Regular","A retired social ballroom dancer who dances at weekly tea dances.",
 "The gentleman leads, the lady follows, and everyone goes round the room.",
 "Keeps the line of dance, because progressive dances need it (§3.14).",
 "The traditional pairing, leaders asking, gendered terms and saying yes, because that is the courtesy they learned; dance for health, because it keeps them moving.",
 "Switching roles and neutral calls, because they feel like losing the dance they know.")
a("istd","The Teaching-Society Examiner","An examiner for a ballroom teaching society. Institutional archetype: follows the ISTD's graded examination specifications.",
 "One role at a time, to a standard, examined.",
 "Teaches through syllabus and medal tests, certifies teachers and keeps International style, because shared standards make teaching safe and portable (§3.22, 3.23, 3.24).",
 "Lead/follow terms and a second role later, because its exams are 'suitable for both genders' and offer an 'opposite role' category.",
 "Learning only on the floor and uncertified teaching, because faults and unsafe habits go uncorrected.")
a("ndca","The Pro-Am Studio Teacher","A US studio professional who competes Pro-Am with students in American style.",
 "Every adult deserves a chance on the competition floor.",
 "Competes Pro-Am, because it lets partnerless adults compete (§3.31).",
 "American Smooth and Rhythm, any-gender couples, commercial studios and several federations, because that is how the US industry runs.",
 "Amateur-only competition, because it shuts out most adult students.")
a("wdsf","The DanceSport Federation Official","An official of the world dancesport federation. Institutional archetype: follows the WDSF Competition Rules 2026 and its Olympic programme.",
 "Dance is a sport, and sport needs rules.",
 "Runs absolute judging, pursues the Olympics and enforces juvenile dress rules, because an Olympic sport needs transparent scoring and child protection (§3.28, 3.30, 3.32).",
 "The man-woman couple (the current rule), juvenile competition and one governing system, because the federation's rules require them.",
 "Rival systems and the no-judging view, because they weaken dancesport's claim to be a sport.")
a("cmp","The Amateur Ballroom Competitor","An amateur Standard and Latin competitor.",
 "Let me dance where the best dancers are, under any banner.",
 "Wants freedom to move between federations, because careers should not depend on one body (§3.33).",
 "Set couples, amateur partnerships, relative judging and heels, because that is competitive ballroom; dancing through minor pain, because the calendar does not wait.",
 "Pro-Am and random-partner contests, because they do not test a partnership.")
a("sch","The Schools Dance Teacher","A teaching artist who brings ballroom and social dance into schools.",
 "Every child learns to take a bow.",
 "Teaches partner dance in schools and rotates partners, because every child should dance with every other (§3.25, 3.27).",
 "Teaching consent and dress rules for children, because school dance must be safe for all.",
 "Keeping dance for families who can pay, because school reaches everyone.")
a("hlt","The Dance-for-Parkinson's Teacher","A teacher who runs partner-dance classes for people with Parkinson's disease.",
 "Tango gets people walking.",
 "Runs dance as therapy, because trials found balance and walking improved (§3.35).",
 "Resting injuries and flat shoes, because her dancers' safety comes first.",
 "Dancing through pain, because her dancers cannot afford falls.")
a("phy","The Dance Physiotherapist","A physiotherapist who treats competitive dancers.",
 "Pain is information.",
 "Prescribes rest and treatment and prefers flats, because injury is common and footwear evidence is thin (§3.36, 3.37).",
 "Modest health claims and keeping aerials off crowded floors, because evidence and safety come first.",
 "Dancing through pain, because minor injuries become chronic.")
a("soc","The Casual Social Dancer","Someone who dances salsa and swing once a week for fun.",
 "I just want to dance.",
 "Holds no position at the centre of any topic; dances for fun (§3.8, 3.23).",
 "Saying yes, informal norms, learning on the floor and dancing for joy, because they keep the night easy.",
 "Judging and exams, because they turn a night out into a test.")
a("cri","The Dance-Studies Scholar","A dance-studies researcher who writes on tango, Latin dance and the dance industry.",
 "Who sells the dance, and who profits?",
 "Critiques marketing Latin dance as exotic passion, because it repeats a colonising gaze (§3.41).",
 "Scepticism of heritage listing, crediting Black originators and Angolan kizomba, because origins and power matter.",
 "Olympic dance and Pro-Am, because they turn culture into commerce.")
assert list(A)==[ID[k] for k in ORDER]
