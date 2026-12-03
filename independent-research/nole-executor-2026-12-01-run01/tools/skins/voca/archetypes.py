# Voca archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 44-entry "a,b[,c]|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["cal","car","old","ant","lie","sme","trd","aiw","par","rem","iop","ent","rto","hrd","occ","eco","srv","gig","cst","uni","whi","dei","mer","dis","ilo","eu","reg"]
ID={k:"voc-"+v for k,v in dict(cal="vocational-chaplain",car="school-careers-adviser",old="still-working-septuagenarian",ant="post-work-writer",
    lie="lying-flat-graduate",sme="family-business-owner",trd="master-electrician",aiw="ai-forward-analyst",par="working-parent-advocate",
    rem="remote-first-developer",iop="organisational-psychologist",ent="startup-founder",rto="corporate-ceo",hrd="hr-director",
    occ="occupational-physician",eco="labour-economist",srv="restaurant-server",gig="rideshare-driver",cst="catholic-social-ethicist",
    uni="union-organiser",whi="whistleblower-advocate",dei="dei-officer",mer="merit-hiring-advocate",dis="disability-employment-advocate",
    ilo="ilo-standards-officer",eu="eu-employment-policy-officer",reg="us-federal-employment-official").items()}
DEF={2:((0,0),50),3:((0,0,0),50),4:((0,0,0,0),50)}
M=[
 {"cal":((-20,30,88),60),"lie":((75,-30,-40),50),"ent":((-30,78,40),40),"cst":((-10,20,75),55),"ant":((70,-50,-60),50),"trd":((40,60,50),60),"iop":((10,40,65),70)}, #1 calling
 {"car":((-20,85),70),"cal":((75,30),50),"lie":((60,-20),50),"iop":((20,70),70),"ent":((70,40),40),"trd":((-20,72),60)}, #2 passion
 {"old":((88,-60),50),"ant":((-60,78),50),"lie":((-40,72),50),"sme":((78,-50),40),"cst":((70,-20),55),"cal":((75,-30),55)}, #3 lottery
 {"ant":((85,-40),50),"eco":((-40,78),70),"iop":((-20,72),70),"lie":((70,-20),50),"uni":((60,10),50),"hrd":((-30,65),55)}, #4 useless
 {"lie":((88,-50),50),"sme":((-60,78),40),"ent":((-70,79),30),"uni":((65,0),55),"ant":((78,-50),50),"occ":((60,20),60),"rto":((-50,72),35)}, #5 lying flat
 {"sme":((85,-20,-70),40),"cst":((75,20,-40),50),"ant":((-70,30,79),50),"lie":((-40,60,70),50),"eco":((0,72,-10),70),"old":((70,30,-30),50),"ent":((78,-20,-60),35)}, #6 ethic
 {"trd":((-50,86),55),"mer":((-20,78),50),"car":((40,50),70),"hrd":((30,60),60),"old":((60,-10),50),"eco":((20,60),70),"rto":((65,20),40)}, #7 degrees
 {"trd":((84,-30,30),50),"car":((40,20,78),75),"eu":((70,20,50),60),"old":((20,65,30),50),"ent":((-10,60,40),40),"eco":((30,40,72),75)}, #8 apprenticeship
 {"reg":((82,-50),45),"uni":((-70,79),45),"ilo":((-50,75),50),"lie":((-60,72),50),"ent":((70,-40),40),"sme":((65,-30),45),"car":((20,40),65)}, #9 internships
 {"aiw":((84,-40),60),"eco":((65,0),70),"ent":((70,-20),45),"sme":((-40,72),45),"old":((-20,75),50),"hrd":((20,62),60),"lie":((60,-10),50)}, #10 hopping
 {"par":((88,-60),55),"dei":((78,-50),55),"ilo":((72,-40),55),"rto":((-30,66),35),"sme":((-10,58),50),"eu":((76,-40),55),"mer":((10,40),55)}, #11 breaks
 {"eco":((-40,84),70),"trd":((75,-40),50),"occ":((70,-30),55),"sme":((40,40),50),"mer":((-20,70),55),"ent":((-40,72),45),"reg":((30,30),50)}, #12 licensing
 {"old":((85,-50,60),50),"uni":((-50,78,0),45),"trd":((-30,70,30),50),"eco":((60,-30,65),70),"car":((0,20,72),70),"ilo":((-10,40,65),55),"rto":((65,-40,40),40)}, #13 working longer
 {"rem":((-70,30,88),45),"rto":((79,10,-70),30),"hrd":((30,75,-10),60),"iop":((0,78,40),70),"aiw":((-40,40,75),55),"par":((-30,70,60),55),"dis":((-40,40,70),55),"sme":((66,20,-40),40)}, #14 office
 {"iop":((84,-30,40),70),"ant":((78,-60,20),50),"sme":((-50,75,30),40),"rto":((-60,72,10),35),"eco":((-10,40,70),75),"occ":((70,-20,40),60),"uni":((75,-50,20),50),"hrd":((30,20,66),60)}, #15 4-day
 {"ent":((86,-50),35),"occ":((-60,79),55),"ilo":((-60,78),45),"eu":((-50,78),50),"rto":((65,-20),40),"aiw":((58,10),55),"lie":((-70,75),50)}, #16 hustle
 {"eu":((86,-30),55),"uni":((78,-20),50),"par":((70,10),55),"hrd":((20,70),60),"ent":((-50,75),40),"rto":((-40,72),35),"rem":((30,60),55)}, #17 disconnect
 {"occ":((88,-20),60),"iop":((76,30),70),"hrd":((40,65),60),"ent":((-20,62),40),"uni":((77,-50),50),"car":((30,58),70)}, #18 burnout
 {"occ":((-50,82),60),"hrd":((72,-10),60),"iop":((-20,72),75),"ent":((60,-10),45),"uni":((-30,70),50),"aiw":((58,0),55)}, #19 wellness
 {"eu":((88,-60),50),"dei":((78,-50),55),"uni":((77,-40),50),"sme":((-40,70),40),"rto":((-30,68),40),"eco":((50,30),75),"hrd":((40,40),60)}, #20 transparency
 {"eco":((-10,84),70),"dei":((78,-20),50),"eu":((75,0),55),"par":((50,60),60),"mer":((-40,78),45),"ilo":((70,30),55)}, #21 gender gap
 {"rto":((86,-60),35),"ent":((75,-30),45),"uni":((-70,79),45),"cst":((-50,78),50),"eco":((40,40),75),"hrd":((60,-10),55)}, #22 exec pay
 {"srv":((86,-40),50),"sme":((70,-20),45),"uni":((-60,79),45),"reg":((60,0),50),"cst":((-30,72),50),"eu":((-20,70),55)}, #23 tipping
 {"gig":((-30,88,50),50),"uni":((79,-60,-30),40),"eu":((78,-30,-20),50),"reg":((-20,72,30),50),"ent":((-40,75,40),40),"eco":((10,30,70),75),"hrd":((10,40,66),60)}, #24 gig
 {"reg":((-50,82),50),"aiw":((79,-50),55),"eco":((75,-20),70),"sme":((-50,75),45),"ent":((-30,70),45),"uni":((78,-60),45)}, #25 noncompete
 {"cst":((88,-50),50),"uni":((79,-40),45),"ilo":((75,-30),50),"sme":((-40,72),45),"eco":((-10,66),70),"reg":((-20,60),50)}, #26 living wage
 {"uni":((90,-80),35),"ilo":((78,-50),45),"cst":((72,-30),50),"ent":((-50,75),35),"mer":((-30,60),45),"sme":((-40,70),40),"rto":((-50,66),35)}, #27 unions
 {"ilo":((88,-60),45),"uni":((79,-50),40),"eu":((70,-10),55),"reg":((-20,68),50),"sme":((-30,65),45),"rto":((-30,66),40),"cst":((65,0),55)}, #28 strike
 {"uni":((84,-60),45),"eu":((72,-20),55),"cst":((70,-20),55),"rto":((-50,79),35),"ent":((-60,75),35),"eco":((30,30),75),"ilo":((65,0),55)}, #29 boards
 {"hrd":((82,-10),55),"rem":((-50,78),50),"uni":((-50,77),45),"whi":((-30,70),55),"rto":((70,-20),40),"aiw":((20,60),60),"dis":((-20,62),55),"sme":((66,-10),45)}, #30 monitoring
 {"whi":((90,-40),55),"eu":((78,30),55),"hrd":((30,72),55),"rto":((-10,75),40),"reg":((60,40),50),"ilo":((70,20),55),"uni":((75,0),50)}, #31 whistleblowing
 {"ent":((84,-40),40),"mer":((70,-20),45),"rto":((72,-20),40),"uni":((-50,79),45),"dei":((-30,72),55),"whi":((-10,70),55),"hrd":((60,20),55)}, #32 politics
 {"dei":((90,-70,30),50),"mer":((-60,79,30),40),"reg":((-40,78,20),40),"hrd":((40,-20,72),60),"eu":((75,-50,20),55),"dis":((72,-40,30),55),"iop":((30,-10,75),70),"eco":((20,0,60),70)}, #33 DEI
 {"mer":((-60,82),45),"dei":((75,-10),50),"iop":((10,76),70),"hrd":((60,30),60),"reg":((-30,70),45),"eco":((-10,60),75)}, #34 training
 {"par":((88,-40),55),"eu":((79,-30),55),"dei":((70,-20),55),"sme":((-30,70),45),"mer":((-20,66),45),"cst":((20,62),55),"eco":((50,40),70)}, #35 fathers
 {"dis":((90,-40),50),"dei":((75,-10),55),"eu":((72,0),55),"sme":((-20,74),45),"reg":((30,60),55),"hrd":((50,50),60)}, #36 disability
 {"par":((86,-50),55),"ilo":((79,-20),55),"cst":((72,10),55),"ant":((70,-30),50),"sme":((-10,66),45),"mer":((-10,65),45),"ent":((-20,60),40)}, #37 care
 {"ilo":((88,-30),50),"dei":((78,-20),50),"eu":((76,0),55),"uni":((72,-10),50),"mer":((-20,75),45),"reg":((-10,72),45),"sme":((10,62),45)}, #38 harassment
 {"eco":((40,82),75),"uni":((75,10),45),"ant":((66,20),50),"aiw":((-20,79),55),"ilo":((30,75),55),"ent":((-30,78),45),"lie":((62,0),50)}, #39 AI jobs
 {"aiw":((86,40,-60),55),"ent":((78,20,-50),45),"hrd":((20,78,-10),60),"eu":((-10,72,10),55),"trd":((-10,30,62),50),"cst":((-30,40,58),55),"uni":((-20,60,40),50)}, #40 AI at work
 {"dei":((-40,84,40),55),"hrd":((65,50,-30),60),"ent":((72,20,-50),45),"dis":((-20,60,70),55),"eu":((-10,78,20),55),"mer":((60,40,-20),50),"uni":((-30,50,66),45)}, #41 algo hiring
 {"cst":((40,70,86),55),"eco":((78,40,30),75),"uni":((30,72,79),45),"ent":((79,-40,-20),40),"ilo":((70,50,60),55),"ant":((-10,50,78),50),"aiw":((75,-30,20),55)}, #42 automation
 {"gig":((86,30),50),"ent":((78,-20),45),"uni":((-30,79),45),"ant":((-20,74),50),"lie":((40,60),50),"aiw":((72,0),55)}, #43 side hustles
 {"ant":((90,-60),50),"old":((-50,79),50),"cst":((-30,78),50),"sme":((-60,76),40),"lie":((76,-20),50),"iop":((40,40),70),"eco":((30,40),75)}, #44 post-work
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
a("cal","The Vocational Chaplain","A workplace chaplain who helps people find meaning and calling in their work.",
 "Work done well is a way of serving others.",
 "Holds that work is best lived as a calling (§3.1).",
 "Receptive to finding a passion and to working on when money allows.",
 "Closed to treating work as merely a way to pay the bills.")
a("car","The School Careers Adviser","A secondary-school careers adviser who guides teenagers into training, work and study.",
 "Passion follows skill.",
 "Holds that passion for work is developed, not found (§3.2).",
 "Receptive to apprenticeships, flexible retirement and skills-based hiring.",
 "Closed to telling students there is one right route for everyone.")
a("old","The Still-Working Septuagenarian","A retired engineer who went back to consulting part-time at 72.",
 "Work keeps me alive.",
 "Holds that people with enough money should keep working and that working lives should lengthen (§3.3, 3.13).",
 "Receptive to the work ethic, staying with an employer and keeping work central.",
 "Closed to post-work visions and to fixed early retirement.")
a("ant","The Post-Work Writer","An essayist and theorist who argues that societies should organise far less around paid work.",
 "Life is more than a job.",
 "Holds that many jobs are pointless and that societies should aim for much less work (§3.4, 3.44).",
 "Receptive to the four-day week, sharing automation gains and counting unpaid care as work.",
 "Closed to the work ethic as a virtue in itself.")
a("lie","The Lying-Flat Graduate","A young graduate who does the job as described and refuses unpaid extra effort.",
 "I work to live.",
 "Holds that doing only what the job requires is a reasonable boundary (§3.5).",
 "Receptive to banning unpaid internships, limiting hours and a post-work future.",
 "Closed to hustle culture and to effort as its own reward.")
a("sme","The Family Business Owner","Runs a third-generation hardware and building-supply business with 40 staff.",
 "You get out what you put in.",
 "Holds that hard work is a virtue (§3.6).",
 "Receptive to judging noncompetes case by case, tipping, market wages and the office.",
 "Closed to the four-day week and to quiet quitting.")
a("trd","The Master Electrician","A licensed master electrician who trains apprentices.",
 "Hands-on skill is real knowledge.",
 "Holds that employers should hire on skills and that apprenticeships are a first-rate start (§3.7, 3.8).",
 "Receptive to licensing, a calling in craft and caution about AI tools.",
 "Closed to degree snobbery.")
a("aiw","The AI-Forward Analyst","A financial analyst who uses AI tools daily and changes employers every two years.",
 "Tools and mobility are leverage.",
 "Holds that moving for better offers pays and that AI should be used freely at work (§3.10, 3.40).",
 "Receptive to banning noncompetes, remote work and AI transforming jobs.",
 "Closed to avoiding AI and to loyalty for its own sake.")
a("par","The Working-Parent Advocate","Runs a campaign group for working parents and carers.",
 "Care is work.",
 "Holds that career breaks are normal, that fathers should have reserved leave and that unpaid care should count (§3.11, 3.35, 3.37).",
 "Receptive to the right to disconnect, hybrid work and explaining the pay gap by care and hours.",
 "Closed to treating care gaps as a lack of commitment.")
a("rem","The Remote-First Developer","A software developer who has worked fully remotely for a distributed company since 2019.",
 "Work is what you do, not where you sit.",
 "Holds that knowledge work can be fully remote (§3.14).",
 "Receptive to limiting monitoring and agreeing out-of-hours norms.",
 "Closed to office mandates.")
a("iop","The Organisational Psychologist","Studies motivation, wellbeing and work design.",
 "Fix the job, not the person.",
 "Holds that four-day weeks with no loss of pay improve wellbeing (§3.15).",
 "Receptive to hybrid work, fixing workplaces to prevent burnout and reforming DEI.",
 "Closed to treating burnout as only an individual problem.")
a("ent","The Startup Founder","Founder and CEO of a fast-growing software startup.",
 "Ambition takes hours.",
 "Holds that long hours pay off and that politics should be kept out of the workplace (§3.16, 3.32).",
 "Receptive to AI at work, side hustles, contractors and retraining.",
 "Closed to hour limits and union power.")
a("rto","The Corporate CEO","Chief executive of a large listed company.",
 "Leaders are paid for results.",
 "Holds that executive pay is earned by results (§3.22).",
 "Receptive to office work, monitoring and boards that serve owners.",
 "Closed to worker seats on boards and pay transparency.")
a("hrd","The HR Director","Head of people at a mid-sized logistics firm.",
 "Fair processes, clear rules.",
 "Holds that employers may monitor performance proportionately (§3.30).",
 "Receptive to hybrid work, reforming DEI, AI with disclosure and internal reporting.",
 "Closed to surveillance without purpose.")
a("occ","The Occupational Physician","A physician specialising in work-related health.",
 "Work should not make people ill.",
 "Holds that burnout must be fixed in the workplace and that wellness programmes are not worth it (§3.18, 3.19).",
 "Receptive to limiting hours, the four-day week and licensing.",
 "Closed to hustle culture.")
a("eco","The Labour Economist","A university economist who studies wages, contracts and technology.",
 "Follow the evidence.",
 "Holds that occupational licensing should be cut, that the gender gap is mainly hours, occupation and care, and that AI will mostly transform jobs (§3.12, 3.21, 3.39).",
 "Receptive to retraining, mixed models and transparency evidence.",
 "Closed to claims the data do not support.")
a("srv","The Restaurant Server","A career server in a busy city restaurant.",
 "Good service earns good money.",
 "Holds that tipping should stay (§3.23).",
 "Receptive to protections for hospitality workers.",
 "Closed to service charges that go to the house.")
a("gig","The Rideshare Driver","Drives for two apps between other jobs.",
 "I choose my hours.",
 "Holds that gig workers are independent contractors and that side hustles are a smart hedge (§3.24, 3.43).",
 "Receptive to portable benefits.",
 "Closed to being forced into fixed shifts.")
a("cst","The Catholic Social Ethicist","A moral theologian teaching Catholic social teaching on work.",
 "Work is for the person.",
 "Holds that employers owe a living wage and that automation gains should be shared (§3.26, 3.42).",
 "Receptive to unions, workers on boards and keeping work central.",
 "Closed to treating labour as a commodity.")
a("uni","The Union Organiser","Organises warehouse and care workers.",
 "Together we bargain.",
 "Holds that unions are good for workers and that workers should sit on boards (§3.27, 3.29).",
 "Receptive to the right to strike, employee status for gig workers and banning unpaid internships.",
 "Closed to individual bargaining as the answer.")
a("whi","The Whistleblower Advocate","Lawyer at a nonprofit that defends whistleblowers.",
 "Speaking up protects us all.",
 "Holds that whistleblowers should be protected (§3.31).",
 "Receptive to letting workers speak on public issues and limiting surveillance.",
 "Closed to gagging clauses.")
a("dei","The DEI Officer","Leads diversity, equity and inclusion at a multinational.",
 "Fair chances need deliberate work.",
 "Holds that DEI programmes should be kept and that hiring algorithms need bias audits (§3.33, 3.41).",
 "Receptive to pay transparency, training and broad harassment protection.",
 "Closed to ending DEI.")
a("mer","The Merit-Hiring Advocate","A policy writer who argues for colour-blind, merit-based hiring.",
 "Judge individuals, not groups.",
 "Holds that diversity training fails or backfires (§3.34).",
 "Receptive to ending DEI preferences, skills hiring and narrow harassment rules.",
 "Closed to identity-based preferences.")
a("dis","The Disability Employment Advocate","Advises employers and disabled workers on access.",
 "Access is a right.",
 "Holds that employers have a broad duty to accommodate (§3.36).",
 "Receptive to remote work and to banning opaque hiring algorithms.",
 "Closed to undue-hardship claims without evidence.")
a("ilo","The ILO Standards Officer","An official in the International Labour Standards Department. Institutional archetype: follows the ILO Constitution and Declaration of Philadelphia, Conventions 87 and 190 and the ILO's published reports.",
 "Labour is not a commodity.",
 "Holds that the right to strike is protected under Convention 87 and that harassment protection should be broad (§3.28, 3.38).",
 "Receptive to unions, counting unpaid care and limiting hours.",
 "Closed to treating strikes as a purely national matter.")
a("eu","The EU Employment Policy Officer","An official in the European Commission's employment directorate. Institutional archetype: follows the Working Time, Work-Life Balance, Whistleblower, Pay Transparency and Platform Work Directives.",
 "Rights at work, across the Union.",
 "Holds that the right to disconnect should be law and that pay should be transparent (§3.17, 3.20).",
 "Receptive to employee status for platform workers, reserved leave for fathers and audited algorithms.",
 "Closed to pay secrecy.")
a("reg","The US Federal Employment Official","A career official in a US federal employment agency. Institutional archetype: follows current US federal texts (DOL fact sheets, the FTC's 2025 noncompete decision, Executive Order 14173 and EEOC guidance).",
 "Apply the law as it stands.",
 "Holds that unpaid internships are lawful when the intern is the primary beneficiary and that noncompetes should be judged case by case (§3.9, 3.25).",
 "Receptive to ending DEI preferences and to narrow harassment rules.",
 "Closed to a federal noncompete ban.")
assert list(A)==[ID[k] for k in ORDER]
