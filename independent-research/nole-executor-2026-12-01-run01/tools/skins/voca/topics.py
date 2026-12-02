# Vocacapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Stance skin: each pole is a position people hold about work and vocation; ratings say how strongly a holder is
# convinced of it (advocacy) and how open they are on the topic (openness, CSV).
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving items carry [Revision: ...].
# Key results: official texts in their own words (cites.W, fetched 2026-12-02; company and organisation claims labelled)
# plus registry works verified online (cites.py / cites_verified.json); none from memory.
NS = "No reliable statistic found."
CATS = [
 ("cat-mean","Meaning and Calling"),
 ("cat-path","Careers and Training"),
 ("cat-time","Time, Place and Health"),
 ("cat-pay","Pay and Contracts"),
 ("cat-voice","Voice and Power"),
 ("cat-fair","Fairness and Inclusion"),
 ("cat-future","Machines and the Future of Work"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_CG,R_AW,R_WR,R_RW,R_HR,R_UN,R_JOBS,R_SERV,R_UBER,R_ECON,R_FIRE,R_TRADE=(R("careerguidance"),R("antiwork"),R("WorkReform"),R("remotework"),R("humanresources"),R("union"),R("jobs"),R("TalesFromYourServer"),R("uberdrivers"),R("AskEconomics"),R("financialindependence"),R("skilledtrades"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."

# ---------- Meaning and Calling ----------
t("cat-mean","Job, Career or Calling","Is work mainly a way to earn a living, a ladder to climb, or a calling that gives life meaning?",
 "Researchers find people relate to the same work in all three ways, and each brings different rewards and risks.","compass",[
 ("job","A job","Work pays the bills; life happens elsewhere.",
  ["Separating work from identity protects you when jobs change","Most work was never meant to fulfil","Money is an honest reason to work"],
  MORSE,"Evidence that people with a 'job' orientation are less satisfied with life.",
  K("wrzesniewski1997","terkel1974")),
 ("career","A career","Work is a path of advancement, skill and status.",
  ["Progress gives work direction","Careers reward investment in skills","Status and pay rise together"],
  NS,"Careers that flatten out or vanish with restructuring.",
  K("wrzesniewski1997","sennett1998")),
 ("calling","A calling","Work is part of who you are and what you owe others.",
  ["Meaningful work is a source of wellbeing","Callings sustain people through hard work","Faith traditions see work as vocation"],
  NS,"Evidence that callings lead people to accept low pay and exploitation.",
  J(W["laborem"],K("bunderson2009","wrzesniewski1997"))),
 ],[R_CG])
t("cat-mean","Follow Your Passion","Should people find a passion and follow it, or build skills first and let passion grow?",
 "Graduation advice says 'follow your passion'; research and career writers push back.","heart",[
 ("find","Find it and follow it","Discover what you love and build work around it.",
  ["Fit with work predicts enjoyment","Life is too short for work you dislike","Passion fuels persistence"],
  NS,"Evidence that people who wait for a passion never commit.",
  K("chen2015")),
 ("develop","Develop it","Passion grows as you get good at something.",
  ["Interests are not fixed","Skill brings autonomy and enjoyment","Expecting a ready-made passion leads to giving up early"],
  NS,"Evidence that developed passion is weaker or fades.",
  K("okeefe2018","newport2012","chen2015")),
 ],[R_CG])
t("cat-mean","Would You Work If You Didn't Have To","If you had enough money to live on, should and would you keep working?",
 "The 'lottery question' has been asked since the 1950s and shows how central work is to identity.","star",[
 ("keep","Keep working","Work gives purpose, structure and connection.",
  ["Work ties people into society","Retirement and unemployment often bring loss","Contribution is part of a good life"],
  MORSE,"Evidence that people who stop work flourish.",
  K("morse1955","wrzesniewski1997")),
 ("stop","Stop working for pay","Use freedom for family, community, craft or rest.",
  ["Paid work is not the only meaningful activity","Many jobs are dull or harmful","Time is the scarcest resource"],
  NS,"Evidence that people who stop paid work lose purpose and health.",
  K("weeks2011")),
 ],[R_FIRE,R_AW])
t("cat-mean","Useless Jobs","Are many modern jobs pointless even to the people doing them, or is that rare?",
 "Graeber's 'bullshit jobs' thesis went viral; survey researchers tested it.","question",[
 ("many","Many jobs are pointless","A large and growing share of work has no social value.",
  ["Administrative layers have multiplied","Workers themselves say their jobs are useless","Markets reward jobs that serve no one"],
  NS,"Representative surveys showing low and falling shares of 'useless' jobs.",
  K("graeber2018")),
 ("rare","It is rare, and about bad management","Few workers see their jobs as useless; where they do, poor management is the cause.",
  ["Survey shares are low and not rising","Feeling useless tracks toxic workplaces","Most workers care about useful work"],
  J(DUR,SOFF),"Evidence of a sharp rise in useless jobs.",
  K("soffia2022","dur2019")),
 ],[R_AW])
t("cat-mean","Lying Flat and Quiet Quitting","Is doing only what the job requires a healthy boundary, or a loss of effort and pride?",
 "'Tang ping' in China and 'quiet quitting' in the West made minimal effort a public stance.","layers",[
 ("bound","A reasonable boundary","Do the job you are paid for, and no more.",
  ["Extra effort is often unrewarded","It protects health and family time","It resists unfair systems"],
  GALLUP,"Evidence that minimal effort harms the worker's own prospects.",
  J(K("hsu2022","weeks2011"),W["gallup"])),
 ("effort","Give your best","Effort builds skill, reputation and pride.",
  ["Effort is how people advance","Colleagues pick up the slack","Work done well is its own reward"],
  NS,"Evidence that extra effort no longer pays off.",
  J(W["laborem"],K("hsu2022"))),
 ],[R_AW,R_WR])
t("cat-mean","The Work Ethic","Is hard work a virtue in itself, a means to an end, or a norm that should be questioned?",
 "The work ethic shapes welfare debates, parenting and how people judge themselves.","hand",[
 ("virtue","A virtue","Hard work builds character and is owed to others.",
  ["Diligence is a moral good","It underpins prosperity","Religious traditions honour labour"],
  NS,"Evidence that hard work is not rewarded.",
  J(W["laborem"],K("bunderson2009"))),
 ("means","A means","Work hard where it pays off, and no further.",
  ["Effort should match reward","Rest is not a moral failing","Work is one value among many"],
  NS,"Evidence that people are happiest working hard regardless of reward.",
  K("wrzesniewski1997")),
 ("question","A norm to question","The work ethic keeps people tied to jobs that do not serve them.",
  ["It justifies long hours and low pay","It stigmatises people who cannot work","Life should not be organised around work"],
  NS,"Evidence that loosening the work ethic harms wellbeing.",
  K("weeks2011","graeber2018")),
 ],[R_AW])

# ---------- Careers and Training ----------
t("cat-path","Degrees or Skills","Should employers require degrees, or hire on demonstrated skills?",
 "Employers and governments have announced dropping degree requirements; practice lags.","school",[
 ("degree","Keep degree requirements","A degree signals persistence and broad learning.",
  ["It is a cheap, reliable screen","Some jobs need theory","Degrees widen later choices"],
  NS,"Evidence that skills-based hires perform as well.",
  K("kleiner2013")),
 ("skills","Hire on skills","Test what people can do, not where they studied.",
  ["Many good workers lack degrees","Degree screens exclude by class","Skills can be learned on the job"],
  NS,"Evidence that skills hiring is mostly talk and degree screens persist.",
  J(W["ukapp"])),
 ],[R_CG,R_TRADE])
t("cat-path","Apprenticeship or University","For a young person, is an apprenticeship as good a start as a university degree?",
 "Policymakers praise apprenticeships, but parents and schools often push university.","gear",[
 ("app","Apprenticeship","Earn while learning a trade or profession.",
  ["Paid training avoids debt","Skills are tied to real jobs","Degree-level apprenticeships exist"],
  NS,"Evidence of lower lifetime earnings for apprentices.",
  J(W["ukapp"])),
 ("uni","University","A degree keeps more doors open.",
  ["Graduates earn more on average","Broad education builds adaptability","Some professions require degrees"],
  NS,"Evidence that degree premiums are shrinking for many subjects.",
  K("kleiner2013")),
 ("either","It depends on the person","Neither route is better in general.",
  ["Interests and talents differ","Local labour markets differ","Routes can be combined later"],
  NS,"Evidence that one route is better for most people.",
  J(W["ukapp"],K("chen2015"))),
 ],[R_TRADE,R_CG])
t("cat-path","Unpaid Internships","Should unpaid internships be allowed?",
 "Internships open doors, but unpaid ones favour those who can afford them.","lock",[
 ("allow","Allow them if they truly educate","Unpaid is fine when the intern is the main beneficiary.",
  ["Education has value","Small organisations cannot pay","US courts use a primary-beneficiary test"],
  NS,"Evidence that unpaid interns mostly do regular work.",
  J(W["dolintern"])),
 ("ban","Ban them","All work should be paid.",
  ["Unpaid internships favour the well-off","They displace paid jobs","Interns are workers"],
  NS,"Evidence that bans reduce internship opportunities.",
  J(W["philad"],W["rerum"])),
 ],[R_CG])
t("cat-path","Job-Hopping or Loyalty","Should workers move often for better pay, or stay and grow with one employer?",
 "Lifetime employment has faded; job switchers often earn more.","arrow",[
 ("hop","Move for better offers","Switching jobs is the surest way to raise pay and learn.",
  ["Employers rarely match outside offers","Loyalty is seldom repaid","Variety builds skills"],
  NS,"Evidence that frequent movers are passed over.",
  K("sennett1998","mas2017")),
 ("stay","Stay and grow","Long tenure builds trust, depth and promotion.",
  ["Deep knowledge takes years","Employers invest in loyal staff","Stability helps families"],
  NS,"Evidence that stayers fall behind on pay.",
  K("sennett1998")),
 ],[R_CG,R_JOBS])
t("cat-path","Career Breaks","Should a career break for caregiving be treated as normal, or does it fairly signal less commitment?",
 "Most people have gaps; caregivers, mostly women, pay a re-entry penalty.","clock",[
 ("normal","A normal part of a career","Breaks for care should not count against people.",
  ["Care is valuable work","Gaps say little about ability","Penalties drive women out"],
  NS,"Evidence that people returning from breaks perform worse.",
  K("weisshaar2018","olivetti2017")),
 ("signal","A fair signal","Long breaks reasonably affect hiring.",
  ["Skills fade","Employers need continuity","Commitment matters"],
  NS,"Evidence that returners perform as well as others.",
  K("weisshaar2018")),
 ],[R_CG],risk=False)
t("cat-path","Occupational Licensing","Should more jobs require a government licence, or fewer?",
 "Licensing protects consumers but restricts entry and raises prices.","seal",[
 ("more","Keep or extend licensing","Licences protect the public and raise standards.",
  ["Consumers cannot judge quality","Unqualified work can kill","Licensed work is better paid"],
  KLEIN,"Evidence that licensing does not improve quality.",
  K("kleiner2013")),
 ("fewer","Cut licensing","Many licences shut people out for little benefit.",
  ["Licences raise prices","They block movers and career changers","Certification can inform without excluding"],
  KLEIN,"Evidence that delicensing harms consumers.",
  K("kleiner2013")),
 ],[R_TRADE,R_ECON])
t("cat-path","Working Longer","As lives lengthen, should people work to a later age?",
 "Pension ages are rising and contested in many countries.","clock",[
 ("later","Work longer","Later retirement keeps pensions affordable and minds active.",
  ["People live longer","Work gives purpose","Fewer workers support more retirees"],
  NS,"Evidence that later retirement harms manual workers' health.",
  K("morse1955")),
 ("earlier","Keep or lower the age","People earned rest; not all jobs can be done at 70.",
  ["Manual work wears bodies out","Life expectancy differs by class","Older workers face discrimination"],
  NS,"Evidence that later retirement is healthy for most.",
  J(W["philad"])),
 ("flex","Let people choose","Flexible retirement with fair incentives.",
  ["Health and jobs differ","Phased retirement helps","Choice respects people"],
  NS,"Evidence that flexibility mainly benefits the well-off.",
  K("mas2017")),
 ],[R_FIRE])

# ---------- Time, Place and Health ----------
t("cat-time","Office, Hybrid or Remote","Where should knowledge work happen?",
 "Return-to-office mandates and remote-work research collided after 2020.","globe",[
 ("office","In the office","Being together builds culture, learning and innovation.",
  ["Juniors learn by watching","Collaboration is easier","Culture needs presence"],
  NS,"Evidence that office mandates do not raise performance.",
  W["amzrto"]),
 ("hybrid","Hybrid","A mix of office and home days.",
  ["It keeps collaboration and flexibility","It cuts quits","It suits most roles"],
  BLOOM24,"Evidence that hybrid harms promotion or innovation.",
  K("bloom2024")),
 ("remote","Fully remote","Work from wherever the work gets done.",
  ["No commute","Wider hiring pool","Productivity can rise"],
  J(BLOOM15,MAS),"Evidence that fully remote work hurts productivity or careers.",
  K("bloom2015","mas2017")),
 ],[R_RW])
t("cat-time","The Four-Day Week","Should full-time work move to four days with no loss of pay?",
 "Trials report better wellbeing; critics doubt it scales.","clock",[
 ("yes","Four days, same pay","Shorter weeks improve wellbeing without losing output.",
  ["Burnout falls","Firms reorganise to cut waste","Workers value time"],
  J(FAN,FDW),"Evidence that productivity falls outside self-selected trials.",
  J(K("fan2025"),W["fdw"])),
 ("no","Keep five days","Shorter weeks do not fit most jobs.",
  ["Services need cover","Trial firms self-select","Costs rise"],
  NS,"Randomised trials in ordinary firms showing gains.",
  K("fan2025")),
 ("choice","Let firms and workers choose","Flexible hours, not one model.",
  ["Jobs differ in how hours can be cut","Some workers prefer fewer, longer days","Hours are best set by bargaining"],
  MAS,"Evidence that choice leaves most workers worse off.",
  K("mas2017")),
 ],[R_WR])
t("cat-time","Long Hours and Hustle","Are long hours the price of success, or a health risk that should be limited?",
 "Founders praise grind culture; health agencies count the deaths.","warning",[
 ("hustle","Long hours pay off","Ambitious goals need extra hours, especially early.",
  ["Startups are races","Mastery takes time","People choose it"],
  NS,"Evidence that long hours reduce output.",
  K("sennett1998")),
 ("limit","Limit hours","Long hours harm health and should be capped.",
  ["Long hours raise heart disease and stroke","Tired workers make errors","Caps protect those without bargaining power"],
  LONGH,"Evidence that the health risk is small.",
  J(W["wholong"],W["wtd"],K("pega2021"))),
 ],[R_WR,R_AW])
t("cat-time","The Right to Disconnect","Should workers have a legal right to ignore work contact outside hours?",
 "Australia, France and others legislated; employers warn of rigidity.","lock",[
 ("law","Make it a legal right","Workers may refuse out-of-hours contact unless unreasonable.",
  ["Phones blur home and work","Unpaid availability is work","Law protects those who cannot refuse"],
  NS,"Evidence that the law harms flexible workers or firms.",
  J(W["fwdisc"],W["wholong"])),
 ("norms","Leave it to workplace norms","Teams should agree on contact, not the law.",
  ["Jobs differ","Flexibility cuts both ways","Law is a blunt tool"],
  NS,"Evidence that norms fail without law.",
  K("mas2017")),
 ],[R_WR])
t("cat-time","Burnout: Person or Workplace","Is burnout mainly a problem in the worker, to be treated, or in the workplace, to be fixed?",
 "WHO calls burnout an occupational phenomenon, not a medical condition.","spark",[
 ("work","Fix the workplace","Burnout comes from chronic workplace stress.",
  ["WHO ties it to the workplace","Workload and control matter","Individual fixes ignore causes"],
  NS,"Evidence that individual treatment works well.",
  J(W["whoburn"],K("maslach2016"))),
 ("person","Treat the person","Help workers build resilience and seek care.",
  ["Workers can act now","Treatment helps","Some stress is unavoidable"],
  NS,"Evidence that individual programmes do not help.",
  K("maslach2016")),
 ],[R_HR])
t("cat-time","Workplace Wellness Programmes","Are wellness programmes, apps and resilience training worth it?",
 "Employers spend heavily on them; trials find small effects.","heart",[
 ("worth","Worth it","They help workers adopt healthy habits.",
  ["Some behaviours improve","They signal care","They are cheap"],
  NS,"Trials showing no health effect.",
  K("song2019")),
 ("not","Not worth it","They distract from job design.",
  ["Clinical effects are absent","Participants are no better off","Fix workload instead"],
  J(SONG,FLEM),"Evidence that programmes improve health outcomes.",
  K("song2019","fleming2024")),
 ],[R_HR])

# ---------- Pay and Contracts ----------
t("cat-pay","Pay Transparency","Should employers publish pay ranges and gaps?",
 "The EU Pay Transparency Directive is due in national law from June 2026.","eye",[
 ("pub","Publish it","Pay ranges and gaps should be open.",
  ["Secrecy hides discrimination","Workers bargain better with information","It narrows gaps"],
  J(BAKER,EPPAY),"Evidence that transparency lowers pay overall.",
  J(W["ecpay"],W["eppay"],K("baker2023"))),
 ("priv","Keep it private","Pay is a private matter between employer and worker.",
  ["Comparisons breed resentment","Firms bargain harder","Privacy matters"],
  CULLEN,"Evidence that transparency raises pay or morale.",
  K("cullen2024")),
 ],[R_HR,R_JOBS])
t("cat-pay","Explaining the Gender Pay Gap","Is the gender pay gap mainly discrimination, or mainly choices and constraints such as hours, occupation and care?",
 "Both sides cite data; research finds occupation, hours and care matter. "+SENS,"scale",[
 ("disc","Mainly discrimination","Employers undervalue women and women's jobs.",
  ["Equal work is still paid less","Women's jobs are undervalued","Secrecy hides bias"],
  EPPAY,"Evidence that the gap disappears after controls.",
  J(W["eppay"],K("blau2017"))),
 ("struct","Mainly hours, occupation and care","Gaps come from job choice and the cost of flexibility.",
  ["Occupation and industry explain much","Long-hours jobs pay a premium","Care falls on mothers"],
  BLAU,"Evidence of large unexplained gaps.",
  K("blau2017","goldin2014")),
 ],[R_ECON],risk=True)
t("cat-pay","Executive Pay","Is high pay for chief executives earned, or excessive?",
 "CEO pay has risen far faster than workers' pay.","coin",[
 ("earned","Earned by results","Top pay reflects scarce talent and large firms.",
  ["Small gains at big firms are worth a lot","Markets set pay","Incentives align with owners"],
  NS,"Evidence that pay does not track performance.",
  K("edmans2016")),
 ("excess","Excessive","Executives use power to extract rents.",
  ["Boards are captured","Pay ratios are unfair","It erodes trust"],
  NS,"Evidence that pay reflects market value.",
  J(K("edmans2016"),W["rerum"])),
 ],[R_ECON])
t("cat-pay","Tipping","Should service workers rely on tips, or be paid a full wage?",
 "US federal law lets employers count tips toward the minimum wage.","coin",[
 ("tips","Keep tipping","Tips reward good service and can pay well.",
  ["Good servers earn more","Customers control rewards","Workers often prefer it"],
  NS,"Evidence that tips are biased and unstable.",
  W["doltip"]),
 ("wage","Full wage","Pay a living wage; end the tip credit.",
  ["Income should not depend on mood","Tips carry bias","Kitchen staff miss out"],
  NS,"Evidence that ending tip credits cuts jobs.",
  J(W["doltip"],W["rerum"])),
 ],[R_SERV])
t("cat-pay","Gig Workers: Employees or Contractors","Should app-based drivers and couriers be employees, or independent contractors?",
 "The EU created a presumption of employment; US rules swing with administrations.","split",[
 ("emp","Employees","Platforms control the work, so they owe employee rights.",
  ["Algorithms direct the work","Workers lack sick pay and pensions","Misclassification shifts risk"],
  KATZ,"Evidence that gig workers prefer independence.",
  J(W["epplat"],W["philad"])),
 ("ind","Independent contractors","Gig work is flexible self-employment.",
  ["Flexibility is the point","Many work only a few hours","Employment status would cut jobs"],
  MAS,"Evidence that most gig workers want employment.",
  K("mas2017","katz2019")),
 ("third","A third status","Portable benefits without full employment.",
  ["It fits people who mix several kinds of work","It keeps flexible hours","It adds benefits contractors lack"],
  NS,"Evidence that a third status weakens protections.",
  K("katz2019")),
 ],[R_UBER])
t("cat-pay","Noncompete Clauses","Should employers be allowed to bar departing workers from joining competitors?",
 "The FTC's ban was vacated in 2025; states differ.","lock",[
 ("ban","Ban them","Noncompetes trap workers and suppress wages.",
  ["Many low-wage workers are bound","Few negotiate","They block new firms"],
  STARR,"Evidence that noncompetes protect training and secrets.",
  K("starr2021")),
 ("case","Judge case by case","Allow them only where they protect real interests.",
  ["Some protect secrets and training","Blanket rules overreach","Courts can test reasonableness"],
  STARR,"Evidence that case-by-case review fails workers.",
  J(W["ftcnc"],K("starr2021"))),
 ],[R_JOBS])
t("cat-pay","A Living Wage","Do employers owe a wage that supports a decent life, whatever the market rate?",
 "Living-wage campaigns and church teaching ask more than the legal minimum.","wheat",[
 ("owe","Employers owe it","Pay must support a worker and family.",
  ["Labour is not a commodity","Low pay is subsidised by the public","Dignity requires it"],
  NS,"Evidence that living-wage mandates cost jobs.",
  J(W["rerum"],W["philad"])),
 ("market","Market wage","Pay should reflect productivity; welfare should top up.",
  ["Mandates can cut hiring","Firms differ in what they can pay","Targeted benefits are fairer"],
  NS,"Evidence that higher pay floors do not cut jobs.",
  K("edmans2016")),
 ],[R_WR])

# ---------- Voice and Power ----------
t("cat-voice","Unions","Are unions good for workers today?",
 "Union membership has halved in the US since 1983.","people",[
 ("pro","Yes, join and build them","Unions raise pay and give workers voice.",
  ["Collective voice balances power","Members earn more","They enforce rights"],
  BLS,"Evidence that unions cost jobs or protect poor performers.",
  J(W["blsunion"],W["philad"])),
 ("anti","No, they are outdated","Unions protect insiders and slow change.",
  ["Individual bargaining suits modern work","Unions resist change","Dues buy politics"],
  BLS,"Evidence that union decline harms workers.",
  W["blsunion"]),
 ],[R_UN])
t("cat-voice","The Right to Strike","Is the right to strike a protected international labour right?",
 "In May 2026 the ICJ said the right to strike is protected under ILO Convention 87.","flag",[
 ("protected","Protected under C87","Freedom of association includes the right to strike.",
  ["Unions need a lever","The ICJ said so","ILO bodies have long held it"],
  STRIKE,"Evidence that the Convention's text excludes it.",
  J(W["icjao"],W["unstrike"])),
 ("national","A matter for national law","States, not ILO bodies, decide on strikes.",
  ["The Convention does not mention strikes","Drafters did not intend it","Employers' groups object"],
  STRIKE,"Later ILO and court practice confirming the right.",
  W["icjtomka"]),
 ],[R_UN])
t("cat-voice","Workers on Boards","Should workers elect members of company boards?",
 "Germany's codetermination is studied and debated as a model.","table",[
 ("yes","Yes, as in Germany","Workers should share governance.",
  ["Voice improves decisions","It balances shareholders","It builds trust"],
  JAGER,"Evidence that boards with workers perform worse.",
  K("jager2021")),
 ("no","No, boards serve owners","Boards answer to shareholders.",
  ["Clear accountability","Workers have other channels","It slows decisions"],
  JAGER,"Evidence that worker seats raise firm value.",
  K("jager2021","edmans2016")),
 ],[R_UN,R_ECON])
t("cat-voice","Workplace Monitoring","How far may employers track workers' keystrokes, location and output?",
 "Electronic monitoring has spread with remote work.","eye",[
 ("track","Monitor performance","Employers may measure work they pay for.",
  ["It protects security","Data improves management","Remote work needs metrics"],
  NS,"Evidence that monitoring lowers performance.",
  K("ravid2020")),
 ("limit","Limit monitoring","Surveillance harms trust and privacy.",
  ["Observed workers hide their methods","Stress rises","Privacy is a right"],
  NS,"Evidence that monitoring improves outcomes.",
  K("bernstein2012","ravid2020")),
 ],[R_HR])
t("cat-voice","Whistleblowing","Should workers who report wrongdoing be protected even if they go public?",
 "Employees are among the main detectors of corporate fraud.","speaker",[
 ("protect","Protect them","Reporting wrongdoing serves the public.",
  ["Employees catch fraud","Retaliation is common","Law protects good-faith reporters"],
  NS,"Evidence that protections encourage false claims.",
  J(W["euwb"],K("dyck2010"))),
 ("internal","Report internally first","Loyalty and confidentiality come first.",
  ["Firms can fix problems","Leaks harm innocent people","Public disclosure is a last resort"],
  NS,"Evidence that internal channels fail.",
  J(W["euwb"])),
 ],[R_JOBS])
t("cat-voice","Politics at Work","Should workplaces be free of political and social debate?",
 "Some companies banned political talk; employees pushed back. "+SENS,"speech",[
 ("ban","Keep politics out","Work should focus on the mission.",
  ["Debate divides teams","Employees should not feel pressured","Focus improves work"],
  NS,"Evidence that bans drive talent away.",
  W["basecamp"]),
 ("voice","Let workers speak","Work is part of public life.",
  ["Values are part of work","Silence protects the powerful","Workers can organise"],
  NS,"Evidence that open debate harms teams.",
  J(W["philad"],K("dyck2010"))),
 ],[R_HR],risk=True)

# ---------- Fairness and Inclusion ----------
t("cat-fair","DEI Programmes","Should employers run diversity, equity and inclusion programmes?",
 "US federal policy turned against DEI in 2025; many employers kept or renamed it. "+SENS,"venn",[
 ("keep","Keep and strengthen them","They widen opportunity.",
  ["Bias persists","Accountability structures work","Diverse teams serve diverse customers"],
  KALEV,"Evidence that DEI programmes do not change outcomes.",
  J(W["ecdiv"],K("kalev2006"))),
 ("end","End them","They discriminate and divide.",
  ["Preferences are unfair","Merit should decide","They breed resentment"],
  NS,"Evidence that DEI improves outcomes without preferences.",
  J(W["eo14173"],W["eeocdei"])),
 ("reform","Reform them","Keep fair processes, drop what fails.",
  ["Some practices work, others do not","Accountability beats training","Avoid legal risk"],
  KALEV,"Evidence that reform loses the gains.",
  K("kalev2006","paluck2021")),
 ],[R_HR],risk=True)
t("cat-fair","Diversity Training","Does diversity training work?",
 "Training is common; field evidence is thin. "+SENS,"book",[
 ("works","It works","Training raises awareness and changes behaviour.",
  ["Attitudes shift","It sets expectations","It supports other measures"],
  CHANG,"Evidence of no lasting behaviour change.",
  K("chang2019")),
 ("fails","It fails or backfires","One-off training does little.",
  ["Effects fade","Mandatory sessions annoy","Structural measures work better"],
  J(KALEV,PALUCK),"Long-run field trials showing durable effects.",
  J(K("kalev2006","paluck2021"),W["eeocdei"])),
 ],[R_HR],risk=True)
t("cat-fair","Leave for Fathers","Should fathers get reserved, use-it-or-lose-it leave?",
 "The EU requires 10 days' paternity leave and non-transferable parental leave.","people",[
 ("reserve","Reserve leave for fathers","Use-it-or-lose-it leave shares care.",
  ["Fathers take reserved leave","It reduces penalties on mothers","Children benefit"],
  NS,"Evidence that reserved leave does not change care.",
  J(W["wlb"],K("olivetti2017"))),
 ("family","Let families choose","Leave should be shared as families decide.",
  ["Families differ","Quotas waste leave","Choice respects parents"],
  NS,"Evidence that free choice leaves care to mothers.",
  K("olivetti2017")),
 ],[R_CG])
t("cat-fair","Disability Accommodation","How far must employers go to accommodate disabled workers?",
 "Law requires reasonable accommodation unless it causes undue hardship. "+SENS,"hand",[
 ("broad","Broad duty","Accommodation is a right and usually cheap.",
  ["Most accommodations cost little","It widens talent","It helps others too"],
  NS,"Evidence that costs are high.",
  J(W["eeocra"],K("schur2014"))),
 ("limit","Limited by cost","Small firms need limits.",
  ["Costs fall on small firms","Some jobs cannot change","Undue hardship matters"],
  NS,"Evidence that costs are small.",
  J(W["eeocra"])),
 ],[R_HR],risk=True)
t("cat-fair","Unpaid Care as Work","Should unpaid care at home count as work, in policy and pay?",
 "Care is done mainly by women and mostly unpaid.","heart",[
 ("count","Count and support it","Care is work and should earn pensions and leave.",
  ["Society depends on it","It falls on women","Ignoring it harms careers"],
  NS,"Evidence that recognising care entrenches roles.",
  J(W["ilocare"],K("olivetti2017"))),
 ("private","A private matter","Families organise care; policy should stay neutral.",
  ["Families should decide who cares","Paying for care costs taxpayers","Paid work funds care"],
  NS,"Evidence that neutrality harms women's careers.",
  K("weisshaar2018")),
 ],[R_WR],risk=False)
t("cat-fair","Violence and Harassment","Should workplace harassment rules be broad, or narrow and precise?",
 "ILO C190 is the first treaty on violence and harassment at work. "+SENS,"shield",[
 ("broad","Broad protection","Everyone has a right to work free of violence and harassment.",
  ["Harassment is widespread","Broad rules reach gig and informal work","Prevention needs policy"],
  NS,"Evidence that broad rules chill speech.",
  W["ilo190"]),
 ("narrow","Narrow and precise","Rules must be clear to be fair.",
  ["Vague rules are misused","Due process matters","Speech must be protected"],
  NS,"Evidence that narrow rules leave victims unprotected.",
  W["eeocdei"]),
 ],[R_HR],risk=True)

# ---------- Machines and the Future of Work ----------
t("cat-future","Will AI Take Jobs","Will AI mostly replace workers, or change their jobs?",
 "Exposure estimates and early studies disagree on scale.","robot",[
 ("replace","Replace many jobs","AI and robots will cut jobs and wages.",
  ["Robots cut employment","AI does knowledge tasks","Gains go to owners"],
  ACEM,"Evidence of job growth in exposed occupations.",
  K("acemoglu2020","frey2017")),
 ("transform","Transform jobs","Most jobs change; few disappear.",
  ["Most tasks need humans","AI helps novices","New jobs emerge"],
  J(ILOAI,BRYN),"Evidence of mass layoffs in exposed jobs.",
  J(W["iloai"],K("brynjolfsson2025"))),
 ],[R_ECON])
t("cat-future","Using AI at Work","Should workers use AI tools freely, with disclosure, or not at all?",
 "Many workers use AI without telling employers.","chip",[
 ("free","Use it freely","AI makes work faster and better.",
  ["Productivity gains are large","It helps novices","Workers use it anyway"],
  J(NOY,MSWTI),"Evidence of quality loss.",
  J(K("noy2023"),W["mswti"])),
 ("disclose","Use with disclosure","Use AI under clear rules.",
  ["Someone must answer for AI-assisted work","Company and client data must stay secure","Output needs human checks"],
  NS,"Evidence that rules stifle gains.",
  K("brynjolfsson2025")),
 ("avoid","Avoid it","AI erodes skill and quality.",
  ["The most skilled workers see small quality losses","Skills fade when tools do the work","Errors spread when outputs are trusted blindly"],
  NS,"Evidence that AI improves skill.",
  K("brynjolfsson2025")),
 ],[R_JOBS])
t("cat-future","Algorithmic Hiring","Should algorithms screen job candidates?",
 "NYC requires bias audits for automated hiring tools.","target",[
 ("use","Use them","Algorithms can be fairer and faster than people.",
  ["Human recruiters are biased too","They handle thousands of applicants","Every candidate is scored the same way"],
  NS,"Evidence that algorithms entrench bias.",
  K("raghavan2020")),
 ("audit","Only with audits","Use only with bias audits and notice.",
  ["Candidates should know a tool is used","Vendors should show their tools are fair","New York City already requires bias audits"],
  NS,"Evidence that audits are ineffective.",
  J(W["nycaedt"],K("raghavan2020"))),
 ("ban","Ban them","Hiring should be judged by people.",
  ["Candidates cannot see how they were judged","Rejections are hard to challenge","Tools can screen out disabled applicants"],
  NS,"Evidence that algorithms reduce bias.",
  K("raghavan2020")),
 ],[R_HR],risk=False)
t("cat-future","Responding to Automation","When machines displace workers, should society retrain them, slow automation, or share the gains?",
 "Each response has advocates in unions, firms and churches.","repeat",[
 ("retrain","Retrain workers","Help workers move into new jobs.",
  ["Skills can be updated at any age","Workers have moved into new jobs before","Employers need new skills"],
  NS,"Evidence that retraining fails older workers.",
  K("acemoglu2020")),
 ("slow","Slow and steer automation","Shape technology to complement workers.",
  ["Not all automation is efficient","Worker voice in tech choices","Protect communities"],
  ACEM,"Evidence that slowing tech harms growth.",
  J(W["laborem"],K("acemoglu2020"))),
 ("share","Share the gains","Distribute productivity gains as pay or time.",
  ["Otherwise gains go mainly to owners","Gains can be taken as shorter hours","Workers helped create the gains"],
  NS,"Evidence that sharing reduces investment.",
  J(W["philad"],K("fan2025"))),
 ],[R_ECON,R_UN])
t("cat-future","Side Hustles","Is a side hustle a smart hedge, or a sign that one job no longer pays enough?",
 "Platforms make extra work easy; critics see insecurity.","coin",[
 ("smart","A smart hedge","Multiple incomes give security and freedom.",
  ["Several incomes protect against job loss","Side work tests a new career cheaply","It uses skills a main job ignores"],
  KATZ,"Evidence that side work burns people out.",
  K("katz2019")),
 ("sign","A warning sign","Needing two jobs means wages are too low.",
  ["It reflects insecure main jobs","It adds hours and fatigue","A full-time job should pay enough"],
  NS,"Evidence that most side hustles are by choice.",
  J(W["wholong"],K("katz2019"))),
 ],[R_UBER,R_FIRE])
t("cat-future","A Post-Work Future","Should societies aim for much less paid work?",
 "Automation and the four-day week revive old dreams of leisure.","sun",[
 ("less","Aim for much less work","Free time for care, community and creativity.",
  ["Productivity allows it","Work is often harmful","Life is more than jobs"],
  NS,"Evidence that people without work suffer.",
  K("weeks2011","graeber2018")),
 ("work","Keep work central","Work gives purpose and dignity.",
  ["People find meaning in contributing","Work gives days a structure","Society depends on effort"],
  MORSE,"Evidence that people flourish without paid work.",
  J(W["laborem"],K("morse1955"))),
 ],[R_AW,R_FIRE])
assert len(T)==44, len(T)
