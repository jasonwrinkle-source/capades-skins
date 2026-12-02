# Poliscapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Stance skin: each pole is a position people hold about politics, law and public policy; ratings say how strongly a holder
# is convinced of it (advocacy) and how open they are on the topic (openness, CSV).
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving items carry [Revision: ...].
# Key results: official texts in their own words (cites.W, fetched 2026-12-02; organisation and politician claims labelled)
# plus registry works verified online (cites.py / cites_verified.json); none from memory.
# Anti-anchoring: the economic topics are specific disputes (a wealth tax, tariffs, UBI, minimum-wage law, rent control,
# public debt, central-bank independence) with their own pole wording; there is no state/market/commons topic.
NS = "No reliable statistic found."
KNONE = "No published key text found that states this position in its own words; it is stated here from public argument."
CATS = [
 ("cat-vote","Elections and Representation"),
 ("cat-law","Courts and Constitutions"),
 ("cat-rights","Speech, Protest and Personal Liberty"),
 ("cat-crime","Crime and Justice"),
 ("cat-econ","Taxes, Trade and Welfare"),
 ("cat-nation","Borders, Nations and History"),
 ("cat-world","War, Peace and the Planet"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_PD,R_UK,R_EU,R_LAW,R_ECON,R_GEO,R_CJ,R_CLIM,R_AUS,R_CAN,R_NEU=(R("PoliticalDiscussion"),R("ukpolitics"),R("europe"),R("law"),R("AskEconomics"),R("geopolitics"),R("criminaljustice"),R("climate"),R("australia"),R("canada"),R("NeutralPolitics"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."
def P(k,l,h,r,s,m,kr): return (k,l,h,r,s,m,kr)

# ---------- Elections and Representation ----------
t("cat-vote","Photo ID to Vote","Should voters have to show photo ID at the polling station?",
 "Great Britain brought in voter ID from 2023; US states differ widely.","check",[
 P("req","Require photo ID","Show approved photo ID to vote in person.",["It deters impersonation fraud","It builds confidence in results","Free ID can be offered to all"],NS,"Evidence that ID rules turn away many more lawful voters than fraud they stop.",J(W["ukvid"],K("cantoni2021"))),
 P("no","No ID barrier","Verify identity without a photo-ID rule.",["In-person impersonation is very rare","Poorer, younger and minority voters lack ID more often","Signature and register checks suffice"],NS,"Evidence of significant in-person impersonation.",KNONE),
 ],[R_UK,R_PD])
t("cat-vote","Compulsory Voting","Should voting be compulsory, as in Australia?",
 "Australia fines non-voters; most democracies leave turnout to choice.","vote",[
 P("must","Make voting compulsory","Require everyone to enrol and turn out (a blank ballot allowed).",["Near-universal turnout makes results represent everyone","Unequal turnout skews policy","Campaigns stop spending on getting out the vote"],NS,"Evidence that compelled voters choose at random or resent it.",J(W["aec"],K("lijphart1997"))),
 P("free","Keep it voluntary","Voting is a right, not a duty enforced by fines.",["Not voting is also a choice","Fines fall on the poor","Uninformed votes dilute informed ones"],NS,"Evidence that compulsory voting raises engagement and trust.",KNONE),
 ],[R_AUS,R_PD])
t("cat-vote","Votes at 16","Should 16- and 17-year-olds vote?",
 "Scotland and Wales already allow it in devolved elections; a UK bill would extend it to all elections.","school",[
 P("yes","Lower the age to 16","Let 16- and 17-year-olds vote in all elections.",["They pay tax and can work","Voting early builds a lifelong habit","Decisions now shape their whole lives"],NS,"Evidence that younger voters are easily swayed or turn out very poorly.",J(W["v16"],K("eichhorn2018"))),
 P("no","Keep it at 18","Adulthood starts at 18 for most rights.",["Most legal adulthood begins at 18","Teenagers are more open to influence at school","There is no strong public demand"],NS,"Evidence from Scotland that 16-year-olds vote as thoughtfully as older first-time voters.",KNONE),
 ],[R_UK])
t("cat-vote","Money in Politics","Should political spending by companies, unions and rich donors be capped?",
 "Citizens United (2010) struck down US limits on independent corporate spending; the UK caps campaign spending.","coin",[
 P("cap","Cap donations and spending","Strict limits, full disclosure, more public funding.",["Big money buys access","Policy tracks donors' wishes more than voters'","Spending limits keep races fair"],NS,"Evidence that limits entrench incumbents or push money into dark channels.",J(K("gilens2014"))),
 P("free","Spending is speech","Protect political spending; require disclosure only.",["Spending money to spread a message is speech","Limits protect incumbents","Voters can judge for themselves"],NS,"Evidence that unlimited spending reliably buys outcomes.",W["cu"]),
 ],[R_PD,R_LAW])
t("cat-vote","Drawing Electoral Districts","Who should draw constituency boundaries?",
 "The US Supreme Court said federal courts cannot police partisan gerrymanders; many countries use independent commissions.","grid",[
 P("ind","Independent commissions","Take line-drawing away from politicians.",["Politicians choose their voters otherwise","Commissions work in the UK, Canada and Australia","Fair maps restore trust"],NS,"Evidence that commissions are captured or produce no fairer maps.",KNONE),
 P("leg","Leave it to legislatures","Elected bodies are accountable for their maps.",["Line-drawing is a political choice voters can punish","Judges have no neutral standard","Geography, not malice, explains much bias"],NS,"Evidence of extreme, durable bias that voters cannot undo.",J(W["rucho"],K("chen2013"))),
 ],[R_PD,R_LAW])
t("cat-vote","Citizens' Referendums","Should citizens be able to force national votes on laws and constitutions?",
 "Switzerland lets 100,000 citizens put a constitutional change to a vote; most countries leave law to parliaments.","people",[
 P("more","More direct democracy","Citizen initiatives and binding referendums.",["Voters can override out-of-touch elites","It makes politicians listen","Swiss practice shows it can work"],S_SWISS,"Evidence that initiatives are captured by money or target minorities.",J(W["swiss"],K("matsusaka2005"))),
 P("rep","Leave it to representatives","Representatives deliberate; referendums simplify.",["Complex issues are reduced to yes or no","Campaign misinformation can decide outcomes","Minority rights need protection from majorities"],NS,"Evidence that referendums produce better or more legitimate results.",KNONE),
 ],[R_EU,R_UK])

# ---------- Courts and Constitutions ----------
t("cat-law","Courts Striking Down Laws","Should judges be able to strike down laws passed by elected legislatures?",
 "Strong judicial review (US, Germany) is contested; Canada lets legislatures override some Charter rights for five years.","scale",[
 P("strong","Strong judicial review","Courts have the last word on rights.",["Rights need protection from majorities","Courts protect democracy's own rules","An independent judiciary checks power"],NS,"Evidence that courts decide value disputes no better than legislatures.",KNONE),
 P("dial","Dialogue with an override","Courts rule, but parliaments may override in the open.",["It keeps rights review and democratic responsibility","Overrides are rare and visible","It suits countries without a US-style tradition"],NS,"Evidence that overrides are used routinely to strip rights.",W["charter33"]),
 P("parl","Parliament decides","Elected legislatures settle rights disputes.",["Reasonable people disagree about rights","Judges are unelected","Legislatures can deliberate on rights well"],NS,"Evidence that legislatures without review violate rights more often.",K("waldron2006")),
 ],[R_LAW,R_CAN])
t("cat-law","Term Limits for Top Judges","Should judges on the highest court serve fixed terms?",
 "US justices serve for life; Germany's constitutional judges serve one 12-year term.","clock",[
 P("term","Fixed single terms","For example 12 or 18 years, no reappointment.",["Lifetime tenure turns deaths into political prizes","Regular vacancies spread appointments","Other democracies manage fine"],NS,"Evidence that fixed terms make judges angle for later jobs.",KNONE),
 P("life","Keep life tenure","Tenure protects independence.",["Judges need not please anyone for their next job","Change needs a constitutional amendment","Terms would politicise the court further"],NS,"Evidence that life tenure has made courts more partisan.",KNONE),
 ],[R_LAW])
t("cat-law","Staying in the European Convention","Should the UK stay in the European Convention on Human Rights?",
 "Strasbourg rulings on deportation and migration revived calls to leave.","seal",[
 P("stay","Stay and comply","Keep the Convention and the Strasbourg court.",["It protects rights across 46 states","The Good Friday Agreement relies on it","Leaving would put the UK alongside Russia and Belarus outside it"],NS,"Evidence that the court regularly blocks lawful deportations of dangerous offenders.",J(W["echrstat"])),
 P("reform","Stay but reform","Push for narrower readings on migration.",["Reform keeps alliances and rights","Other states share the concerns","Leaving is a blunt tool"],NS,"Evidence that reform talks produce no change.",W["echrstat"]),
 P("leave","Leave","Restore parliamentary sovereignty over rights.",["Strasbourg overreaches national choices","Deportation of offenders is blocked","Domestic law can protect rights"],NS,"Evidence that leaving would not change deportation outcomes.",W["echrstat"]),
 ],[R_UK,R_EU])
t("cat-law","Immunity for Leaders","Should former heads of government be immune from prosecution for official acts?",
 "Trump v. United States (2024) gave former US presidents immunity for official acts; the ICC's Rome Statute allows none.","shield",[
 P("imm","Immunity for official acts","Leaders must act boldly without fear of later prosecution.",["Rivals could prosecute predecessors","The constitution entrusts the executive with energy","Impeachment is the check"],NS,"Evidence of serious crimes left unpunished because of immunity.",W["immun"]),
 P("none","No one is above the law","Leaders answer to ordinary courts.",["Equality before law","Immunity invites abuse","International law rejects it"],NS,"Evidence of politically motivated prosecutions of former leaders.",W["rome27"]),
 ],[R_LAW])
t("cat-law","Emergency Powers","How far may governments suspend rights in an emergency?",
 "Pandemics, terrorism and coup attempts (South Korea's 2024 martial-law declaration) test the limits.","warning",[
 P("strict","Strict limits and sunsets","Only what the emergency strictly requires, with review.",["Emergencies are when abuses start","Courts and parliaments must keep checking","Some rights can never be suspended"],NS,"Evidence that strict limits cost lives in real emergencies.",W["iccpr4"]),
 P("wide","Wide powers to act fast","Leaders need room to protect the public.",["Crises move faster than courts","Elections punish abuses later","Hesitation can be fatal"],NS,"Evidence that emergency powers are rarely given back.",KNONE),
 ],[R_LAW,R_NEU])
t("cat-law","Sex in Equality Law","Should 'woman' in equality law mean biological sex, or include trans women with legal recognition?",
 SENS+" The UK Supreme Court ruled in For Women Scotland (2025).","split",[
 P("bio","Biological sex","Single-sex spaces and protections rest on biological sex.",["Women's spaces and sport depend on it","The court has settled the law","Clarity helps service providers"],NS,"Evidence that the ruling harms trans people without benefit to women.",W["fws"]),
 P("gen","Include legal gender","Legal recognition should count for equality law.",["Trans women live and are treated as women","Exclusion causes real harm","Protections must be meaningful"],NS,"Evidence that inclusion undermines single-sex protections.",W["fwsgov"]),
 ],[R_UK],risk=True)

# ---------- Speech, Protest and Personal Liberty ----------
t("cat-rights","Hate Speech Laws","Should hateful speech be a crime?",
 "Most democracies criminalise incitement to hatred; US law protects hateful speech short of incitement to violence.","speech",[
 P("ban","Criminalise incitement to hatred","Law should punish speech that stirs hatred against groups.",["Hate speech degrades its targets' standing","International law requires it","It prepares the ground for violence"],NS,"Evidence that such laws are used against minorities and dissenters.",J(W["iccpr20"],K("waldron2012"))),
 P("free","Protect it; punish only threats","Answer hateful speech with more speech.",["Governments abuse speech laws","Bans martyr bigots","Counter-speech works better"],NS,"Evidence that unregulated hate speech leads to violence.",J(W["tam"],K("strossen2018"))),
 ],[R_LAW,R_EU])
t("cat-rights","Limits on Protest","How far may states restrict disruptive or direct-action protest?",
 SENS+" The UK proscribed Palestine Action as a terrorist group in 2025; the UK Supreme Court is weighing the ban.","hand",[
 P("wide","Wide room for protest","Restrict only violence and serious damage, case by case.",["Disruption has driven reform before","Bans chill lawful campaigning","Ordinary criminal law suffices"],NS,"Evidence that targeted prosecutions fail to stop serious harm.",W["pastat"]),
 P("firm","Firm limits on disruption","Ban groups and tactics that cause serious damage or disruption.",["Others' rights to move and work matter","Property attacks escalate","Proscription disrupts funding and recruitment"],NS,"Evidence that bans mostly catch peaceful supporters.",W["pastat"]),
 ],[R_UK],risk=True)
t("cat-rights","Gun Control","Should civilian guns be tightly restricted?",
 "Australia bought back and banned rapid-fire guns in 1996; the US Supreme Court expanded the right to carry in 2022.","target",[
 P("strict","Strict control","Licensing, bans on rapid-fire weapons, buybacks.",["Fewer guns mean fewer gun deaths","Australia's reforms are a model","Most citizens need no gun"],NS,"Evidence that restrictions do not reduce homicide or suicide.",K("chapman2006")),
 P("right","A right to bear arms","Law-abiding citizens may own and carry guns.",["Self-defence is a basic right","Criminals ignore gun laws","Armed citizens deter crime"],NS,"Evidence that more guns raise death rates.",J(W["bruen"],K("lott1998"))),
 ],[R_PD,R_AUS],risk=True)
t("cat-rights","Assisted Dying","Should terminally ill adults be allowed help to end their lives?",
 SENS+" Several countries allow it; Parliament in England and Wales rejected a bill in 2026.","heart",[
 P("yes","Legalise with safeguards","Allow terminally ill adults to request help to die.",["Choice and dignity at the end of life","Palliative care cannot relieve all suffering","Safeguards work where it is legal"],NS,"Evidence of coercion or eligibility creep where it is legal.",W["adbill"]),
 P("no","Keep it illegal","Protect the vulnerable; invest in palliative care.",["Disabled and poor people may feel pressure","Eligibility widens over time","Palliative care is underfunded"],NS,"Evidence that safeguards hold over decades.",KNONE),
 ],[R_UK,R_CAN],risk=True)
t("cat-rights","Race in University Admissions","May universities consider race to diversify admissions?",
 "The US Supreme Court ended race-conscious admissions in 2023; India's constitution provides reservations.","school",[
 P("race","Race-conscious admissions","Consider race to remedy exclusion and build diversity.",["Past exclusion still shapes chances","Diverse campuses benefit everyone","Race-blind rules entrench gaps"],NS,"Evidence that race-conscious admission harms its intended beneficiaries.",KNONE),
 P("class","Class-based help instead","Help disadvantage by income and background.",["It is legal and widely supported","It reaches poor students of every group","Merit and fairness coexist"],NS,"Evidence that class-based plans cannot sustain diversity.",K("bleemer2022")),
 P("blind","Strictly colour-blind","Admit on merit without group preferences.",["Equal treatment is the rule","Preferences stigmatise","The courts have ruled"],NS,"Evidence that colour-blind rules sharply reduce minority access.",W["sffa"]),
 ],[R_LAW],risk=True)

# ---------- Crime and Justice ----------
t("cat-crime","Policing Public Space","How much power should police have in public space: stop and search, cameras, live face matching?",
 "From El Salvador's state of exception to live facial recognition in London, states test wide powers.","eye",[
 P("broad","Broad powers, every tool","Stop, search and scan freely; use face matching like any other tool.",["Safety is the first freedom","Criminals use every tool","Results matter more than procedure"],NS,"Evidence of mass wrongful arrests or no fall in crime.",KNONE),
 P("check","Powers with suspicion and oversight","Allow powers tied to suspicion, warrants and audits.",["Targeted policing works","Oversight keeps public trust","Rules prevent bias"],NS,"Evidence that oversight cripples effective policing.",K("braga2019")),
 P("shrink","Shrink policing","Move money from police to services.",["Over-policing harms communities","Many calls need social workers","Trust is low where policing is heavy"],NS,"Evidence that cutting police raises violent crime.",W["amnsv"]),
 ],[R_CJ,R_UK],risk=True)
t("cat-crime","Drug Laws","Should drug possession be legal, decriminalised, or prosecuted?",
 "Portugal decriminalised possession in 2001; Germany and Canada legalised cannabis; the US eased medical marijuana in 2026.","leaf",[
 P("legal","Legalise and regulate","A legal market with taxes and controls.",["Prohibition funds gangs","Regulation makes supply safer","Adults can choose"],NS,"Evidence of sharp rises in harm after legalisation.",KNONE),
 P("decrim","Decriminalise possession","Treat use as health, keep supply illegal.",["Users need treatment, not records","Portugal's results","Police time is better spent"],NS,"Evidence that decriminalisation raises use and disorder.",K("hughes2010")),
 P("pro","Keep prohibition","Criminal law deters use and supply.",["Drugs destroy lives and families","Legal markets advertise","Medical routes can be handled narrowly"],NS,"Evidence that enforcement fails to reduce use.",W["deamj"]),
 ],[R_CJ])
t("cat-crime","Prison and Punishment","Should countries lock up fewer people, or more?",
 "Incarceration rates differ widely between democracies; El Salvador's state of exception has brought mass detentions.","lock",[
 P("fewer","Fewer prisoners, more rehabilitation","Shorter sentences, community punishment, Nordic-style prisons.",["Prison often raises reoffending","It is costly","Rehabilitation makes safer communities"],NS,"Evidence that releasing more people raises crime.",K("bhuller2020")),
 P("more","Tougher sentences","Lock up repeat and violent offenders for longer.",["Incapacitation prevents crime","Victims deserve justice","Short sentences fail"],NS,"Evidence that longer sentences do not cut crime.",KNONE),
 ],[R_CJ])
t("cat-crime","The Death Penalty","Should the state ever execute?",
 SENS+" Most countries have abolished it; the US federal government sought to expand it in 2025.","warning",[
 P("abol","Abolish everywhere","No execution under any circumstances.",["It violates the right to life","Innocent people are executed","It does not deter more than prison"],NS,"Evidence that it deters murder.",J(W["amndp"],K("gross2014"))),
 P("keep","Keep for the worst crimes","Retain capital punishment for the most heinous murders.",["Justice for victims","It may deter","Some crimes deserve it"],NS,"Evidence of wrongful executions in the system.",W["eodp"]),
 ],[R_CJ],risk=True)
t("cat-crime","Age of Criminal Responsibility","At what age should children be prosecuted as criminals?",
 "England and Wales set it at 10; the UN Committee on the Rights of the Child calls for at least 14.","school",[
 P("raise","Raise it to 14 or more","Handle younger children through welfare.",["Children's brains are still developing","Early prosecution harms futures","Most of Europe is higher"],NS,"Evidence that raising the age leaves serious child offending unchecked.",KNONE),
 P("keep","Keep it low","Serious offending must be answered in court.",["Victims need justice","Children know right from wrong by 10","Courts can tailor sentences"],NS,"Evidence that low ages raise reoffending.",KNONE),
 ],[R_UK,R_AUS])
t("cat-crime","Trial by Jury","Should jury trial be cut back to clear court backlogs?",
 "England and Wales plan to remove the right to choose a jury in some middle-ranking cases.","people",[
 P("keep","Protect jury trial","Fix backlogs with judges, courtrooms and staff.",["Juries are a safeguard against the state","Public trust in verdicts","Backlogs have other causes"],NS,"Evidence that judge-only trials are as fair and faster.",KNONE),
 P("trim","Trim it for lesser cases","Judges alone for lower-level cases.",["Victims wait years","Most countries use fewer juries","Serious cases keep juries"],NS,"Evidence that the change saves little time.",W["ukcourts"]),
 ],[R_UK])

# ---------- Taxes, Trade and Welfare ----------
t("cat-econ","A Wealth Tax","Should the very richest pay an annual tax on their wealth?",
 "France debated a 2% minimum tax on fortunes over €100 million (the 'Zucman tax'); Brazil pressed a G20 billionaire tax.","coin",[
 P("yes","Tax great fortunes","A small annual levy on very large wealth.",["Billionaires pay lower effective rates than workers","Concentrated wealth buys power","Revenue for public needs"],NS,"Evidence of large capital flight or low yields.",J(W["zucstat"],K("scheuer2021"))),
 P("no","Tax income and gains instead","Wealth taxes are hard to value and drive people out.",["Most countries that tried them dropped them","Valuation is costly","Capital moves abroad"],NS,"Evidence that modern designs avoid flight.",K("scheuer2021")),
 ],[R_ECON,R_EU])
t("cat-econ","Tariffs","Should countries use tariffs to protect industry and jobs?",
 "Sweeping US tariffs from 2025 met a Supreme Court ruling in 2026 that one law used did not authorise them.","link",[
 P("free","Free trade","Low tariffs; help those who lose out.",["Tariffs are taxes paid at home","Trade lifts living standards","Retaliation hurts exporters"],NS,"Evidence that tariffs rebuild industry at reasonable cost.",K("amiti2019")),
 P("prot","Protect strategic industry","Use tariffs to rebuild manufacturing and secure supply.",["Import shocks devastated towns","Supply chains are a security issue","Rivals subsidise"],NS,"Evidence that tariffs raise prices without restoring jobs.",K("autor2013")),
 P("law","Only by legislature","Tariffs may be fine, but the legislature must set them.",["Taxing is a parliamentary power","Executive tariffs are unpredictable","Courts must police the line"],NS,"Evidence that legislatures cannot respond fast enough.",W["tariff"]),
 ],[R_ECON,R_PD])
t("cat-econ","Universal Basic Income","Should every adult get a regular, unconditional cash payment?",
 "Finland ran a two-year basic-income experiment; pilots continue worldwide.","coin",[
 P("ubi","Universal basic income","Pay everyone, no conditions.",["It ends poverty traps","Freedom to train, care or start a business","Simpler than means-testing"],NS,"Evidence of large falls in work or unaffordable cost.",K("verho2022")),
 P("target","Targeted support","Means-tested benefits and work programmes.",["Paying the rich is wasteful","Work matters for dignity","Targeting is affordable"],NS,"Evidence that targeted systems miss many who need help.",KNONE),
 ],[R_ECON])
t("cat-econ","Minimum-Wage Law","How high should the legal minimum wage be?",
 "The UK sets its rate on an independent commission's advice; the US federal floor has not risen in years.","coin",[
 P("high","Set it high","Index it to a high share of median pay.",["Work should pay enough to live on","Job losses have been small","It lifts the lowest earners"],S_LPC,"Evidence of large job losses at high levels.",J(W["lpc"],K("cengiz2019"))),
 P("mod","Moderate, set by experts","An independent body sets it cautiously.",["Expert bodies weigh evidence","Regions differ","Too high hurts the least skilled"],NS,"Evidence that cautious rates leave workers poor.",W["lpc"]),
 P("none","Leave it to the market","No or very low statutory minimum.",["Price floors cost jobs","Welfare can top up incomes","Young workers lose entry jobs"],NS,"Evidence that minimum wages raise pay without cutting jobs.",K("neumark2022")),
 ],[R_ECON,R_UK])
t("cat-econ","Rent Control","Should governments cap rents?",
 "Berlin's 2020 rent cap was struck down; San Francisco expanded controls in 1994.","table",[
 P("cap","Cap rents","Limit rent rises to protect tenants.",["Housing is a need, not a luxury","Tenants are displaced","Landlords hold power"],NS,"Evidence that controls cut supply and raise rents elsewhere.",KNONE),
 P("supply","Build more instead","Free up building to bring rents down.",["Controls shrink supply","Supply is the cure","Landlords convert or sell"],NS,"Evidence that new supply does not reach low-income tenants.",K("diamond2019")),
 ],[R_ECON])
t("cat-econ","Public Debt","Should governments cut deficits now, or borrow to invest?",
 "After 2010, austerity divided economists; public debt in rich countries remains high.","scale",[
 P("cut","Cut deficits","Balance budgets to avoid a debt trap.",["High debt can slow growth","Interest costs crowd out services","Markets can turn fast"],NS,"Evidence that austerity shrank economies and debt ratios rose.",K("reinhart2010")),
 P("inv","Borrow to invest","Borrow for infrastructure and green investment.",["Investment pays for itself","Austerity hurt recovery","Low growth is the real debt risk"],NS,"Evidence of a debt crisis in a rich country with its own currency.",K("herndon2014")),
 ],[R_ECON])
t("cat-econ","Central Bank Independence","Should elected leaders be able to direct or fire central bankers?",
 "A US president's attempt to fire a Federal Reserve governor reached the Supreme Court in 2026.","seal",[
 P("ind","Keep central banks independent","Insulate monetary policy from politics.",["Independence keeps inflation low","Politicians favour short-term booms","Markets trust independent banks"],NS,"Evidence that independence gives unelected officials too much power without better results.",J(W["cook"],W["fedind"],K("alesina1993"))),
 P("acc","More democratic control","Elected officials should steer or remove central bankers.",["Monetary choices are political","Accountability matters","Independent banks failed in 2008"],NS,"Evidence that political control raises inflation.",KNONE),
 ],[R_ECON,R_PD])

# ---------- Borders, Nations and History ----------
t("cat-nation","Immigration Levels","Should countries sharply cut immigration?",
 "Net migration and asylum dominate elections across Europe and North America.","globe",[
 P("cut","Cut it sharply","Lower numbers to what communities can absorb.",["Housing and services are under strain","Wages at the bottom are pressed","Voters were promised control"],NS,"Evidence that immigration lifts wages and public finances.",K("borjas2017")),
 P("manage","Managed, skills-based","Choose by skills and needs.",["Economies need workers","Points systems balance needs","Integration works best with planning"],NS,"Evidence that skills systems fail on their own terms.",KNONE),
 P("open","Keep it high and open","Migration benefits migrants and hosts.",["Ageing societies need workers","Migrants add more than they take","Freedom of movement is a value"],NS,"Evidence of lasting harm to low-paid local workers.",K("card1990")),
 ],[R_EU,R_UK])
t("cat-nation","Offshore Asylum Processing","Should asylum claims be processed in third countries?",
 SENS+" The UK's Rwanda plan was blocked and dropped; Italy built centres in Albania; EU courts police safe-country rules.","globe",[
 P("off","Process offshore","Send claimants to partner countries for processing.",["It deters dangerous crossings","It breaks smugglers' model","Partner states can host fairly"],NS,"Evidence that offshore schemes deter nobody and cost a lot.",KNONE),
 P("on","Process on arrival","Decide claims fairly and fast at home.",["The Refugee Convention requires fair access","Courts have found risks abroad","Offshore costs are huge"],NS,"Evidence that onshore systems invite unsustainable numbers.",W["cjeu"]),
 ],[R_EU,R_UK],risk=True)
t("cat-nation","Birthright Citizenship","Should every child born on a country's soil be a citizen?",
 "The US Supreme Court struck down an order ending automatic US birthright citizenship in 2026; most of Europe grants citizenship by descent.","flag",[
 P("soil","Citizenship by birth on the soil","Every child born here is a citizen.",["It prevents a hereditary underclass","Clear and simple","The constitution says so"],NS,"Evidence that it drives birth tourism at scale.",W["barbara"]),
 P("desc","Citizenship by parentage","Children of citizens or permanent residents only.",["Citizenship is a privilege, not a location","Most of the world uses descent","It reduces incentives for irregular entry"],NS,"Evidence that descent rules create stateless children.",W["eo14160"]),
 ],[R_LAW,R_PD],risk=True)
t("cat-nation","Integration or Multiculturalism","Should migrants be expected to adopt the majority culture, or keep their own?",
 "Canada's law declares multiculturalism; Denmark and France stress integration.","people",[
 P("multi","Multiculturalism","Recognise and support many cultures.",["Diversity is a strength","Pressure to assimilate alienates","Canada shows it works"],NS,"Evidence that multicultural policies slow integration.",J(W["canmult"],K("kymlicka1995"))),
 P("int","Civic integration","Expect language, law and shared values.",["Shared norms hold society together","Segregated areas fail people","Clear expectations help newcomers"],NS,"Evidence that integration tests exclude without helping.",K("koopmans2010")),
 ],[R_EU,R_CAN])
t("cat-nation","Secession","Should regions be able to vote to leave a state?",
 SENS+" Scotland, Catalonia and Quebec have pressed for votes; the Khalistan movement seeks a Sikh homeland in Punjab, which India rejects.","split",[
 P("vote","A right to decide","A region may hold a binding vote to leave.",["Self-determination is a democratic principle","Consent keeps unions legitimate","Scotland 2014 was peaceful"],NS,"Evidence that secession votes lead to conflict or economic harm.",KNONE),
 P("agreed","Only by agreement","Secession needs the whole state's consent or a constitutional route.",["Constitutions bind all citizens","Courts set clear rules","Negotiation avoids chaos"],NS,"Evidence that agreement is never offered.",K("buchanan1991")),
 P("never","Union is indivisible","The state's territory cannot be divided.",["National unity is a constitutional principle","Secession invites conflict","Minorities within regions lose"],NS,"Evidence that recognising secession calms conflict.",KNONE),
 ],[R_EU,R_CAN],risk=True)
t("cat-nation","Contested Monuments","Should statues of slaveholders and colonisers come down?",
 "Protesters toppled Edward Colston's statue in Bristol in 2020; a 2025 US order told agencies to restore removed monuments.","column",[
 P("remove","Remove or relocate","Move them to museums.",["Public honour signals values","Communities should decide","Museums can explain"],NS,"Evidence that removal erases history people want to learn.",KNONE),
 P("context","Keep and explain","Retain with plaques and context.",["History should be confronted, not hidden","Plaques teach","Removal is divisive"],NS,"Evidence that plaques change nothing.",KNONE),
 P("keep","Keep and restore","Protect monuments as heritage.",["Removal is revisionism","Heroes were people of their time","Mob action should not decide"],NS,"Evidence that monuments harm community cohesion.",W["eo14253"]),
 ],[R_UK,R_PD],risk=True)
t("cat-nation","Reparations for Slavery and Colonialism","Should former colonial powers pay reparations?",
 "CARICOM presses European states; most governments offer regret rather than payment.","hand",[
 P("pay","Apologise and pay","Formal apology plus development funding and debt relief.",["Wealth was extracted","Harms persist","Germany paid for the Holocaust"],NS,"Evidence that payments do not reach those harmed.",J(W["caricom"],K("beckles2013"))),
 P("regret","Acknowledge, don't pay","Teach history and fund partnerships, not reparations.",["Today's citizens did not commit the wrongs","Claims are hard to quantify","Development aid exists"],NS,"Evidence that acknowledgement without payment satisfies no one.",KNONE),
 ],[R_UK],risk=True)

# ---------- War, Peace and the Planet ----------
t("cat-world","Ending the War in Ukraine","Should the West keep arming Ukraine until Russia withdraws, or press for a negotiated settlement?",
 SENS+" The UN General Assembly demanded Russia's withdrawal in 2022; talks in 2026 have not produced a ceasefire.","shield",[
 P("arm","Support Ukraine until withdrawal","Arm Ukraine; no reward for aggression.",["Aggression must not pay","Borders cannot change by force","A weak deal invites the next war"],NS,"Evidence that more aid cannot change the front.",W["es111"]),
 P("neg","Negotiate now","Push both sides to a settlement, even with territorial compromise.",["The front is stuck and people die","Escalation risks nuclear war","Aid budgets are strained"],NS,"Evidence that Russia would use a pause to rearm.",KNONE),
 ],[R_GEO,R_EU],risk=True)
t("cat-world","Defence Spending","Should NATO allies spend 5% of GDP on defence and security?",
 "NATO allies agreed in 2025 to reach 5% by 2035.","shield",[
 P("five","Spend 5%","Rearm fast against a more dangerous world.",["Russia's war changed Europe's security","Deterrence is cheaper than war","Allies must share the burden"],S_NATO,"Evidence that the threat is overstated or the money is wasted.",W["nato"]),
 P("less","Spend less","Keep defence near 2% and protect welfare and climate spending.",["Social needs are urgent","Arms races escalate","Europe already outspends Russia"],NS,"Evidence of deterrence failing because of low spending.",KNONE),
 ],[R_GEO,R_EU])
t("cat-world","Military Service","Should young people be required to do military or national service?",
 "Several European states reintroduced or expanded conscription after 2022.","flag",[
 P("yes","Bring back service","Universal military or civic service.",["Deterrence needs reserves","Shared service builds cohesion","Finland's model works"],NS,"Evidence that conscripts add little to modern defence.",KNONE),
 P("vol","Volunteers only","Professional, volunteer forces.",["Compulsion violates liberty","Modern war needs specialists","Pay and conditions attract recruits"],NS,"Evidence that volunteer forces cannot fill their ranks.",KNONE),
 ],[R_EU,R_GEO])
t("cat-world","Banning Nuclear Weapons","Should states join the Treaty on the Prohibition of Nuclear Weapons?",
 "The TPNW entered into force in 2021; nuclear-armed states and NATO reject it.","atom",[
 P("ban","Join the ban treaty","Outlaw nuclear weapons now.",["Any use would be catastrophic","Deterrence can fail","Stigma moves norms"],S_TPNW,"Evidence that the treaty weakens deterrence without cutting arsenals.",W["tpnw"]),
 P("det","Keep deterrence","Nuclear deterrence keeps the peace; disarm step by step.",["Deterrence has prevented great-power war","Rivals would not disarm","Arms control is the realistic path"],NS,"Evidence of near-misses that deterrence nearly failed.",K("sagan1995")),
 ],[R_GEO])
t("cat-world","The International Criminal Court","Should states back the ICC, including its warrants against sitting leaders?",
 SENS+" The ICC issued warrants for Vladimir Putin (2023) and Benjamin Netanyahu and Yoav Gallant (2024); the US sanctioned the Court in 2025.","scale",[
 P("back","Back the Court fully","Arrest suspects and fund the Court.",["No one is above the law","Victims need a court","Selective support destroys legitimacy"],NS,"Evidence that the Court targets some states unfairly.",J(W["iccputin"],W["iccnet"],W["rome27"])),
 P("oppose","Reject its reach","The ICC has no authority over non-members and allies.",["It overreaches into democracies with courts","It can be politicised","Sovereignty matters"],NS,"Evidence that national courts do try their own leaders.",W["eo14203"]),
 ],[R_GEO,R_LAW],risk=True)
t("cat-world","Recognising Palestine","Should states recognise a Palestinian state now?",
 SENS+" The UK, Canada and Australia recognised Palestine in September 2025; Israel and the US rejected the move.","flag",[
 P("now","Recognise now","Recognition keeps a two-state solution alive.",["Palestinians have a right to self-determination","Most UN members already recognise it","It pressures for peace"],NS,"Evidence that recognition rewards violence or harms peace.",W["ukpal"]),
 P("not","Not now","Statehood only through a negotiated peace.",["Recognition rewards terror","Security comes first","Only direct talks can settle borders"],NS,"Evidence that negotiation without recognition has stalled for decades.",W["ilpal"]),
 ],[R_GEO],risk=True)
t("cat-world","Net Zero Targets","Should countries legislate net zero emissions by 2050?",
 "The UK wrote net zero into law in 2019; the US left the Paris Agreement in 2026.","sun",[
 P("law","Legislate net zero","Binding targets and budgets.",["Climate change is an emergency","Targets guide investment","The cost of delay rises"],NS,"Evidence of large costs with little effect.",W["cca"]),
 P("slow","Slow down","Keep goals, but drop dates that raise bills.",["Consumers bear the costs","Rivals keep emitting","Technology will come"],NS,"Evidence that delays raise long-run costs.",KNONE),
 P("drop","Drop the targets","Leave climate agreements and favour cheap energy.",["Energy dominance","Targets damage industry","Unfair on rich-world workers"],NS,"Evidence of climate harms outweighing energy savings.",W["eo14162"]),
 ],[R_CLIM,R_GEO])
