# Polis archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 44-entry "a,b[,c]|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
# No party platform is used as an archetype; partisan-leaning views are issue-based citizen archetypes sourced from
# published official, court, organisation or survey wording quoted in §3.
from topics import T
A = {}
ORDER=["aec","coe","ohchr","usx","imf","nato","icc","rur","urb","lib","uni","nat","civ","sec","ref","rlaw","ind","unl","cli","fis","mmt","gvp","plf","dig","gcf","trn","ukr","rea","ican","pal","isr","car","sws","vri","mfg"]
ID={k:"pol-"+v for k,v in dict(aec="australian-electoral-official",coe="council-of-europe-lawyer",ohchr="un-human-rights-officer",usx="us-federal-executive-official",
 imf="imf-economist",nato="nato-defence-planner",icc="icc-prosecution-lawyer",rur="rural-small-town-voter",urb="urban-progressive-organiser",
 lib="libertarian-economist",uni="trade-union-economist",nat="national-conservative-writer",civ="civil-liberties-lawyer",sec="hardline-security-minister",
 ref="prison-reform-campaigner",rlaw="refugee-lawyer",ind="independence-campaigner",unl="unionist-constitutional-lawyer",cli="youth-climate-activist",
 fis="fiscal-hawk",mmt="modern-monetary-theorist",gvp="gun-violence-prevention-advocate",plf="disability-rights-campaigner",dig="right-to-die-campaigner",
 gcf="gender-critical-feminist",trn="trans-rights-advocate",ukr="ukrainian-civil-society-advocate",rea="realist-foreign-policy-scholar",
 ican="nuclear-disarmament-campaigner",pal="palestinian-diplomat",isr="israeli-security-hawk",car="caribbean-reparations-advocate",
 sws="swiss-direct-democracy-advocate",vri="voting-rights-lawyer",mfg="factory-town-worker").items()}
DEF={2:((0,0),50),3:((0,0,0),50),4:((0,0,0,0),50)}
M=[
 {"rur":((85,-70),30),"vri":((-70,78),40),"nat":((70,-50),35),"usx":((75,-60),30),"urb":((-50,65),45),"lib":((20,10),60),"civ":((-40,60),50),"coe":((30,20),60)}, #1 voter ID
 {"aec":((88,-40),45),"lib":((-70,75),40),"rur":((-40,60),40),"vri":((60,-20),55),"urb":((50,-10),55),"civ":((-30,50),55),"sws":((-20,50),55)}, #2 compulsory
 {"cli":((89,-60),35),"urb":((70,-30),45),"rur":((-40,65),35),"nat":((-30,60),40),"fis":((-10,40),55),"vri":((55,-10),55),"uni":((55,-10),50)}, #3 votes at 16
 {"urb":((84,-60),35),"vri":((78,-40),40),"uni":((70,-30),45),"lib":((-60,79),40),"civ":((-20,60),50),"rur":((30,10),55),"usx":((-30,60),40)}, #4 money
 {"vri":((86,-60),40),"urb":((65,-30),50),"coe":((60,-10),60),"rur":((-10,40),50),"usx":((-30,58),40),"unl":((20,30),60)}, #5 districts
 {"sws":((90,-50),40),"nat":((65,-30),40),"rur":((55,-10),50),"coe":((-20,60),60),"unl":((-30,62),55),"fis":((-20,50),55),"ind":((70,-30),40)}, #6 referendums
 {"coe":((85,20,-50),50),"civ":((70,20,-40),45),"nat":((-50,30,70),35),"usx":((-20,10,40),40),"unl":((40,66,-10),55),"vri":((-10,40,40),55),"ohchr":((72,10,-40),50)}, #7 judicial review
 {"vri":((82,-50),45),"urb":((70,-40),45),"rur":((-20,60),45),"civ":((40,20),60),"usx":((-30,58),40),"coe":((30,20),60)}, #8 judge terms
 {"nat":((-70,10,84),30),"coe":((79,-30,-80),35),"ohchr":((78,-20,-70),40),"rlaw":((76,-10,-75),40),"rur":((-40,20,60),40),"fis":((10,60,-10),55),"unl":((30,65,-20),55),"civ":((70,0,-60),45)}, #9 ECHR
 {"usx":((85,-70),25),"civ":((-75,78),35),"icc":((-70,79),35),"coe":((-50,70),45),"rur":((40,-10),50),"vri":((-60,70),40),"ohchr":((-50,70),45)}, #10 immunity
 {"ohchr":((88,-60),40),"civ":((79,-50),40),"sec":((-60,78),30),"usx":((-30,60),40),"coe":((75,-40),45),"nat":((-10,40),50),"rea":((0,40),55)}, #11 emergency
 {"gcf":((90,-70),25),"trn":((-70,79),25),"ohchr":((-30,60),45),"civ":((-10,50),55),"rur":((60,-40),40),"nat":((65,-40),40),"plf":((40,-20),50),"urb":((-40,62),45)}, #12 legal sex
 {"civ":((-60,86),40),"ohchr":((75,-40),45),"coe":((70,-30),50),"lib":((-50,78),40),"usx":((-40,70),40),"nat":((-30,65),40),"urb":((55,-10),50),"gcf":((-20,50),55)}, #13 hate speech
 {"civ":((87,-50),40),"sec":((-60,79),25),"nat":((-30,62),40),"urb":((75,-30),40),"ohchr":((70,-30),45),"pal":((70,-30),40),"isr":((-40,65),35),"cli":((72,-30),40),"rur":((-20,50),50)}, #14 protest
 {"gvp":((90,-80),25),"rur":((-70,79),25),"lib":((-50,70),35),"urb":((65,-40),40),"usx":((-40,70),35),"sec":((30,10),50),"civ":((10,20),60)}, #15 guns
 {"dig":((90,-80),30),"plf":((-70,79),30),"lib":((65,-30),45),"urb":((55,-20),50),"rur":((-30,55),45),"civ":((50,-10),55)}, #16 assisted dying
 {"urb":((70,40,-50),45),"lib":((-60,40,82),40),"usx":((-60,20,75),35),"vri":((66,40,-40),50),"uni":((30,70,-10),55),"rur":((-40,40,60),45),"car":((60,30,-30),50)}, #17 admissions
 {"sec":((88,-20,-70),30),"ref":((-70,30,79),35),"civ":((-70,72,30),45),"rur":((60,40,-60),45),"nat":((55,40,-50),45),"urb":((-40,50,62),45),"ohchr":((-60,70,10),50),"usx":((65,20,-60),35),"coe":((-40,72,0),50)}, #18 policing
 {"lib":((86,40,-60),40),"ref":((70,75,-50),45),"sec":((-60,-40,79),25),"rur":((-40,-20,62),40),"usx":((-30,-20,60),40),"urb":((60,65,-40),45),"ohchr":((20,65,-40),55),"plf":((-30,20,40),55)}, #19 drugs
 {"ref":((89,-70),35),"sec":((-70,79),25),"rur":((-40,70),40),"lib":((65,-20),50),"civ":((70,-30),50),"urb":((65,-30),50),"nat":((-30,60),45),"fis":((40,20),55)}, #20 prison
 {"ohchr":((90,-80),25),"usx":((-70,79),25),"rur":((-50,72),30),"sec":((-30,62),35),"coe":((79,-70),30),"civ":((75,-50),40),"plf":((70,-40),45),"icc":((60,-30),50)}, #21 death penalty
 {"ohchr":((86,-50),40),"ref":((78,-50),40),"coe":((70,-30),50),"nat":((-30,62),40),"rur":((-30,60),45),"sec":((-50,70),30)}, #22 age of responsibility
 {"civ":((88,-60),40),"ref":((70,-40),45),"fis":((-20,62),50),"nat":((55,-20),50),"unl":((30,30),60),"coe":((40,20),60)}, #23 jury
 {"uni":((87,-60),40),"urb":((78,-40),40),"lib":((-70,79),35),"fis":((-40,70),40),"imf":((30,40),65),"mmt":((70,-30),45),"usx":((-60,70),35),"rur":((-10,40),50)}, #24 wealth tax
 {"lib":((79,-60,30),40),"mfg":((-50,88,-10),35),"usx":((-60,78,-60),30),"imf":((76,-50,20),45),"uni":((-20,65,10),50),"civ":((10,-10,70),55),"rur":((-20,60,0),45),"fis":((50,-20,62),50)}, #25 tariffs
 {"urb":((86,-40),45),"lib":((40,30),55),"uni":((-20,65),50),"fis":((-50,72),40),"mmt":((70,-20),50),"imf":((-20,60),60),"rur":((-30,60),45)}, #26 UBI
 {"uni":((88,20,-70),40),"urb":((75,10,-60),45),"imf":((-10,70,10),60),"lib":((-60,0,79),40),"fis":((-20,62,20),50),"mfg":((60,30,-40),50),"rur":((10,40,20),50)}, #27 minimum wage
 {"urb":((85,-40),40),"lib":((-60,78),40),"imf":((-50,70),55),"uni":((65,-10),50),"fis":((-40,60),50),"ref":((40,10),55)}, #28 rent control
 {"fis":((88,-50),40),"mmt":((-70,79),40),"imf":((60,30),60),"uni":((-40,66),45),"cli":((-20,70),50),"usx":((-10,30),50),"rur":((40,-10),50)}, #29 debt
 {"imf":((90,-60),35),"fis":((78,-40),40),"usx":((-60,75),25),"mmt":((-20,60),50),"lib":((70,-30),50),"uni":((20,30),55)}, #30 central banks
 {"nat":((87,-20,-70),30),"rur":((78,0,-60),35),"usx":((79,-10,-70),25),"lib":((-50,40,75),45),"rlaw":((-50,30,70),40),"urb":((-40,40,65),45),"imf":((-20,70,30),60),"uni":((30,60,-20),50),"fis":((20,65,0),55)}, #31 immigration
 {"rlaw":((-70,88),30),"nat":((76,-40),35),"usx":((70,-50),30),"ohchr":((-60,79),35),"coe":((-40,70),45),"rur":((60,-30),40),"civ":((-50,70),45)}, #32 offshore asylum
 {"usx":((-70,86),25),"civ":((76,-60),35),"vri":((78,-60),35),"rur":((-40,62),40),"nat":((-20,58),45),"rlaw":((72,-50),40),"urb":((65,-40),45)}, #33 birthright
 {"nat":((-60,85),30),"urb":((72,-30),45),"rlaw":((60,0),50),"car":((60,-10),50),"coe":((30,50),60),"rur":((-40,65),40),"uni":((10,50),55)}, #34 integration
 {"ind":((90,-20,-80),30),"unl":((-60,76,40),40),"nat":((-30,40,62),40),"coe":((10,70,-30),55),"usx":((-10,20,40),50),"civ":((55,30,-50),50),"sws":((60,30,-50),50)}, #35 secession
 {"car":((70,40,-60),40),"usx":((-70,-20,86),25),"urb":((76,30,-50),40),"nat":((-60,20,75),35),"rur":((-50,30,70),40),"coe":((20,60,-20),60),"unl":((-10,65,10),55)}, #36 monuments
 {"car":((90,-60),30),"nat":((-60,70),35),"usx":((-60,65),35),"urb":((70,-30),45),"ohchr":((56,-20),55),"fis":((-30,60),50),"uni":((40,0),55)}, #37 reparations
 {"ukr":((92,-80),20),"rea":((-60,79),40),"nato":((78,-40),35),"usx":((-20,65),35),"coe":((70,-40),40),"ican":((10,40),55),"nat":((-10,40),50),"mfg":((-20,40),50)}, #38 Ukraine
 {"nato":((89,-60),35),"ukr":((78,-50),35),"usx":((76,-40),35),"ican":((-60,70),40),"uni":((-40,62),45),"cli":((-30,60),45),"rea":((30,20),55),"fis":((-20,40),55)}, #39 defence 5%
 {"nato":((82,-20),45),"ukr":((70,-30),40),"nat":((65,-20),45),"lib":((-60,78),35),"civ":((-40,62),45),"cli":((-20,50),50),"rea":((20,30),55)}, #40 service
 {"ican":((91,-70),25),"nato":((-70,79),30),"rea":((-40,72),40),"usx":((-60,70),30),"ohchr":((60,-20),50),"ukr":((-20,40),50)}, #41 nuclear ban
 {"icc":((92,-80),20),"usx":((-70,79),20),"isr":((-70,78),20),"ohchr":((78,-50),35),"pal":((75,-40),35),"ukr":((75,-30),35),"coe":((72,-40),40),"rea":((-20,50),50),"nat":((-20,56),45)}, #42 ICC
 {"pal":((91,-80),20),"isr":((-80,79),20),"usx":((-50,72),25),"ohchr":((65,-20),45),"urb":((70,-30),40),"rea":((30,30),55),"car":((60,-10),50),"nat":((-30,50),45)}, #43 Palestine
 {"cli":((90,-40,-80),30),"usx":((-70,20,78),25),"fis":((10,65,10),50),"mfg":((-20,60,40),45),"rur":((-40,50,62),40),"uni":((50,40,-40),50),"imf":((70,20,-50),55),"nat":((-20,60,40),45)}, #44 net zero
]
assert len(M)==len(T),(len(M),len(T))
def a(k,name,about,me,why,openv,closed):
    r=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v,o=M[i].get(k,DEF[n]); assert len(v)==n,(k,i); r.append(",".join(str(x) for x in v)+f"|{o}")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
a("aec","The Australian Electoral Official","Runs federal elections for an independent electoral commission (institutional).",
 "Everyone enrols, everyone votes.",
 "Holds that voting should be compulsory, as Australian federal law requires (§3.2).",
 "Receptive to independent boundary commissions.","Closed to treating turnout as a private choice with no civic duty.")
a("coe","The Council of Europe Lawyer","Advises on the European Convention on Human Rights and constitutional standards (institutional).",
 "Rights need a referee.",
 "Holds that courts should be able to strike down laws that breach rights (§3.7).",
 "Receptive to staying in the Convention, strict emergency limits and abolishing the death penalty.","Closed to leaving the Convention.")
a("ohchr","The UN Human Rights Officer","Works for the UN human rights office on treaty compliance (institutional).",
 "The Covenant binds every state party.",
 "Holds that emergency powers must be strictly limited, that the death penalty should be abolished everywhere and that the age of criminal responsibility should be raised (§3.11, 3.21, 3.22).",
 "Receptive to backing the ICC, onshore asylum and criminalising incitement to hatred.","Closed to execution and to offshore asylum processing.")
a("usx","The US Federal Executive Official","Speaks for the current US administration's executive orders and litigation positions (institutional).",
 "Energy in the executive.",
 "Holds that former presidents need immunity for official acts, that citizenship should follow parentage rather than soil, and that monuments should be kept and restored (§3.10, 3.33, 3.36).",
 "Receptive to protective tariffs, cutting immigration, the death penalty and dropping climate targets.","Closed to the ICC's reach over the US and its allies.")
a("imf","The IMF Economist","Works on fiscal and monetary surveillance at the International Monetary Fund (institutional).",
 "Credibility is capital.",
 "Holds that central banks should be independent of elected leaders (§3.30).",
 "Receptive to free trade, managed migration, expert-set minimum wages and climate targets.","Closed to political control of monetary policy and to protective tariffs.")
a("nato","The NATO Defence Planner","Works on capability targets at NATO headquarters (institutional).",
 "Deterrence is cheaper than war.",
 "Holds that allies should spend 5% of GDP on defence and security and that national service should return (§3.39, 3.40).",
 "Receptive to arming Ukraine until Russia withdraws and to keeping nuclear deterrence.","Closed to the nuclear ban treaty.")
a("icc","The ICC Prosecution Lawyer","Works in the Office of the Prosecutor at the International Criminal Court (institutional).",
 "Official capacity is no defence.",
 "Holds that states should back the ICC fully, including its warrants against sitting leaders (§3.42).",
 "Receptive to ending immunity for leaders and abolishing the death penalty.","Closed to immunity for heads of state.")
a("rur","The Rural Small-Town Voter","Farms and runs a hardware store in a small town; votes on guns, borders and law and order.",
 "Show your ID, follow the law.",
 "Holds that voters should show photo ID (§3.1).",
 "Receptive to a right to bear arms, cutting immigration, tougher sentences and keeping monuments.","Closed to strict gun control.")
a("urb","The Urban Progressive Organiser","Organises tenants and young voters in a big city.",
 "Power to the many, not the donors.",
 "Holds that political money should be capped, that everyone should get a basic income and that rents should be capped (§3.4, 3.26, 3.28).",
 "Receptive to votes at 16, race-conscious admissions, wealth taxes and removing contested statues.","Closed to unlimited political spending.")
a("lib","The Libertarian Economist","Teaches economics and writes for a free-market think tank.",
 "Let people choose.",
 "Holds that admissions should be colour-blind and that drugs should be legalised and regulated (§3.17, 3.19).",
 "Receptive to free trade, assisted dying, open immigration and volunteer armies.","Closed to wealth taxes, rent control and minimum-wage hikes.")
a("uni","The Trade-Union Economist","Chief economist at a national trade-union federation.",
 "Work should pay.",
 "Holds that great fortunes should be taxed and that the minimum wage should be set high (§3.24, 3.27).",
 "Receptive to protecting strategic industry, borrowing to invest and rent control.","Closed to scrapping the minimum wage.")
a("nat","The National Conservative Writer","Columnist and author arguing for national sovereignty and cohesion.",
 "A nation is a home, not a hotel.",
 "Holds that the UK should leave the ECHR, that immigration should be cut sharply and that migrants should be expected to integrate (§3.9, 3.31, 3.34).",
 "Receptive to referendums, offshore asylum, national service and keeping monuments.","Closed to open immigration and multiculturalism as policy.")
a("civ","The Civil Liberties Lawyer","Litigates for a civil-liberties charity.",
 "Freedom is for the speech you hate.",
 "Holds that hateful speech should be protected short of threats, that protest needs wide room and that jury trial must be protected (§3.13, 3.14, 3.23).",
 "Receptive to strict emergency limits, oversight of police and ending immunity for leaders.","Closed to broad police powers and executive immunity.")
a("sec","The Hardline Security Minister","Interior minister in a country that used a state of exception against gangs.",
 "Safety is the first freedom.",
 "Holds that police should have broad powers in public space, using every tool including live face matching (§3.18).",
 "Receptive to wide emergency powers, firm limits on disruptive protest, prohibition and tougher sentences.","Closed to shrinking policing.")
a("ref","The Prison Reform Campaigner","Runs a charity working with prisoners and their families.",
 "Nobody is only the worst thing they did.",
 "Holds that countries should lock up fewer people and invest in rehabilitation (§3.20).",
 "Receptive to shrinking policing, decriminalising drugs and raising the age of criminal responsibility.","Closed to longer sentences.")
a("rlaw","The Refugee Lawyer","Represents asylum seekers in appeals.",
 "The right to ask for asylum is the right to be heard.",
 "Holds that asylum claims must be processed on arrival, not offshore (§3.32).",
 "Receptive to staying in the ECHR, open immigration and birthright citizenship.","Closed to offshore processing.")
a("ind","The Independence Campaigner","Campaigns for a referendum on independence for a stateless nation within a larger state.",
 "Let the people decide.",
 "Holds that regions have a right to vote to leave a state (§3.35).",
 "Receptive to citizens' referendums and civil-liberties limits on the central state.","Closed to the claim that a union is indivisible.")
a("unl","The Unionist Constitutional Lawyer","Teaches constitutional law and defends the territorial settlement.",
 "Constitutions bind all of us.",
 "Holds that secession should happen only by agreement or a constitutional route; holds no topic at 80+.",
 "Receptive to judicial review with an override and to keeping and explaining monuments.","Closed to unilateral secession votes.")
a("cli","The Youth Climate Activist","Organises school climate strikes and campaigns for votes at 16.",
 "It's our future you're voting on.",
 "Holds that 16- and 17-year-olds should vote and that net zero should be in law (§3.3, 3.44).",
 "Receptive to wide room for protest and borrowing to invest.","Closed to dropping climate targets.")
a("fis","The Fiscal Hawk","A former finance-ministry official who advises on budgets.",
 "Debt is a tax on the future.",
 "Holds that governments should cut deficits (§3.29).",
 "Receptive to central-bank independence, expert-set minimum wages and targeted welfare.","Closed to universal basic income.")
a("mmt","The Modern Monetary Theorist","An economist arguing that currency-issuing states face inflation limits, not money limits.",
 "Real resources, not money, are the constraint.",
 "Holds that governments should borrow to invest and that deficits should not be cut for their own sake; holds no topic at 80+.",
 "Receptive to wealth taxes, basic income and democratic control of monetary policy.","Closed to austerity.")
a("gvp","The Gun-Violence Prevention Advocate","Lost a sibling to a shooting and campaigns for gun laws on the Australian model.",
 "Fewer guns, fewer funerals.",
 "Holds that civilian guns should be strictly controlled (§3.15).",
 "Receptive to buybacks and licensing.","Closed to a right to carry in public.")
a("plf","The Disability-Rights Campaigner","A disabled campaigner opposing assisted-dying laws.",
 "Make living possible first.",
 "Holds that assisted dying should stay illegal and palliative care be funded; holds no topic at 80+.",
 "Receptive to abolishing the death penalty.","Closed to legalising assisted dying.")
a("dig","The Right-to-Die Campaigner","Campaigns for assisted dying after a relative's death.",
 "My life, my death.",
 "Holds that terminally ill adults should be allowed help to die with safeguards (§3.16).",
 "Receptive to personal-liberty arguments.","Closed to keeping assisted dying a crime.")
a("gcf","The Gender-Critical Feminist","A women's-rights campaigner who backed the For Women Scotland case.",
 "Sex matters.",
 "Holds that 'woman' in equality law means biological sex (§3.12).",
 "Receptive to single-sex services.","Closed to defining sex by legal gender in equality law.")
a("trn","The Trans-Rights Advocate","Works for a trans-led advocacy group.",
 "Our lives are not a debate.",
 "Holds that legal gender should count in equality law; holds no topic at 80+.",
 "Receptive to protections against discrimination.","Closed to a biological-only definition.")
a("ukr","The Ukrainian Civil-Society Advocate","Runs a Kyiv-based NGO documenting war crimes.",
 "No peace without justice.",
 "Holds that the West should support Ukraine until Russia withdraws (§3.38).",
 "Receptive to backing the ICC and higher defence spending.","Closed to territorial concessions.")
a("rea","The Realist Foreign-Policy Scholar","Professor of international relations in the realist tradition.",
 "Great powers do what they can.",
 "Holds that the Ukraine war should be settled by negotiation; holds no topic at 80+.",
 "Receptive to nuclear deterrence and arms control.","Closed to open-ended war aims.")
a("ican","The Nuclear-Disarmament Campaigner","Works for a campaign that pressed for the nuclear ban treaty.",
 "The only safe number is zero.",
 "Holds that states should join the Treaty on the Prohibition of Nuclear Weapons (§3.41).",
 "Receptive to lower defence spending.","Closed to nuclear deterrence.")
a("pal","The Palestinian Diplomat","Represents Palestine at international bodies.",
 "Recognition is a right, not a reward.",
 "Holds that states should recognise Palestine now (§3.43).",
 "Receptive to the ICC's jurisdiction and wide room for protest.","Closed to postponing recognition.")
a("isr","The Israeli Security Hawk","A former Israeli security official and commentator.",
 "Security first.",
 "Holds that Palestinian statehood can come only through negotiation and that the ICC has no authority over Israel; holds no topic at 80+.",
 "Receptive to firm limits on disruptive protest.","Closed to recognition now.")
a("car","The Caribbean Reparations Advocate","Works with CARICOM's reparations movement.",
 "Repair the harm.",
 "Holds that former colonial powers should apologise and pay reparations (§3.37).",
 "Receptive to removing slaveholder statues, race-conscious admissions and recognising Palestine.","Closed to regret without repair.")
a("sws","The Swiss Direct-Democracy Advocate","Collects signatures for popular initiatives.",
 "The people are sovereign.",
 "Holds that citizens should have initiatives and binding referendums (§3.6).",
 "Receptive to secession votes.","Closed to leaving everything to representatives.")
a("vri","The Voting-Rights Lawyer","Litigates election law for a voting-rights organisation.",
 "Every eligible vote counts.",
 "Holds that independent commissions should draw districts and that top judges should serve fixed terms (§3.5, 3.8).",
 "Receptive to capping political money, compulsory voting and birthright citizenship.","Closed to photo-ID rules.")
a("mfg","The Factory-Town Worker","A machinist in a town hit by plant closures.",
 "Make things here again.",
 "Holds that tariffs should protect strategic industry (§3.25).",
 "Receptive to a high minimum wage and slowing climate targets.","Closed to free trade as usual.")
assert list(A)==[ID[k] for k in ORDER]
