# Polis: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by polis-work/verifyfast.py; none needed manual confirmation).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by polis-work/quotecheck.py).
import json, os, html, re
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        r=dict(MAN[k]); r["authors"]=[]
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti,doi=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",html.unescape(r.get("venue") or r.get("publisher") or ""))).strip(); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)

W={
# Elections
"ukvid":"GOV.UK, 'Photo ID you'll need': 'You'll need to show photo ID when voting in person in some UK elections or referendums.'",
"aec":"Australian Electoral Commission FAQ: 'it is compulsory for all eligible Australian citizens to enrol and vote in federal elections, by-elections and referendums.'",
"v16":"UK Government, Representation of the People Bill policy summary 'Votes at 16' (updated 28 October 2026): 'Young people represent the future of our country' and 'it's only right and fair that younger people be able to vote.' [Revision: Bill passed the Commons and is in Lords committee, sittings to 16 December 2026; checked 2026-12-02.]",
"cu":"US Supreme Court, Citizens United v. FEC (2010), syllabus: 'the Government may not suppress political speech based on the speaker's corporate identity.'",
"rucho":"US Supreme Court, Rucho v. Common Cause (2019): 'partisan gerrymandering claims present political questions beyond the reach of the federal courts.'",
"swiss":"Swiss federal portal ch.ch, popular initiative: '100,000 people who are eligible to vote in Switzerland must support the initiative with their signatures for it to be put to a vote.'",
# Courts and constitutions
"charter33":"Canadian Charter of Rights and Freedoms, s.33: a legislature may declare that an Act 'shall operate notwithstanding a provision included in section 2 or sections 7 to 15 of this Charter.'",
"immun":"US Supreme Court, Trump v. United States (2024), syllabus: a former President is entitled 'to absolute immunity from criminal prosecution for actions within his conclusive' constitutional authority; 'There is no immunity for unofficial acts.'",
"rome27":"Rome Statute of the ICC, art. 27: 'official capacity as a Head of State or Government, a member of a Government or parliament, an elected representative or a government official shall in no case exempt a person from criminal responsibility under this Statute'",
"iccpr4":"ICCPR art. 4: 'In time of public emergency which threatens the life of the nation and the existence of which is officially proclaimed, the States Parties to the present Covenant may take measures derogating from their obligations'",
"fws":"UK Supreme Court, For Women Scotland v The Scottish Ministers (16 April 2025), as quoted by Scottish Legal News: 'the terms woman and sex in the Equality Act 2010 refer to a biological woman and biological sex' and 'we counsel against reading this judgement as a triumph of one or more groups in our society at the expense of another'",
"fwsgov":"Scottish Government statement (22 April 2025), quoting the Court's press summary: 'trans people are protected from discrimination on the ground of gender reassignment.'",
"echrstat":"[Revision: in 2026 the UK Government says it will stay in the ECHR and seek reform of how it applies to migration; the Conservatives and Reform UK pledge to leave; checked 2026-12-02 via Parliament written answer and party pages.]",
# Speech, protest, arms
"iccpr20":"ICCPR art. 20(2): 'Any advocacy of national, racial or religious hatred that constitutes incitement to discrimination, hostility or violence shall be prohibited by law.'",
"tam":"US Supreme Court, Matal v. Tam (2017): 'the proudest boast of our free speech jurisprudence is that we protect the freedom to express' the thought that we hate.",
"pastat":"[Revision: Palestine Action was proscribed under the Terrorism Act 2000 from 5 July 2025 (GOV.UK list of proscribed groups); the Divisional Court found the ban unlawful in February 2026, the Court of Appeal held it lawful in June 2026, and the UK Supreme Court heard the appeal on Articles 10 and 11 ECHR on 4–5 November 2026, judgment awaited; checked 2026-12-02.]",
"bruen":"US Supreme Court, NYSRPA v. Bruen (2022), syllabus: 'New York's proper-cause requirement violates the Fourteenth Amendment by preventing law-abiding citizens with ordinary' self-defence needs from carrying in public.",
"sffa":"US Supreme Court, SFFA v. Harvard (2023), syllabus: 'Harvard's and UNC's admissions programs violate the Equal' Protection Clause.",
"adbill":"UK Parliament, Terminally Ill Adults (End of Life) Bill 2026-27, long title: 'A Bill to allow adults who are terminally ill, subject to safeguards and protections, to request and be provided with assistance to end their own life' [Revision: the 2024-26 Bill fell in the Lords at prorogation; the 2026-27 Bill was defeated at Commons second reading in September 2026 by 286 to 270; checked 2026-12-02.]",
# Crime and justice
"amnsv":"Amnesty International (organisation claim, July 2026), on El Salvador: 'What began as a temporary measure allegedly to combat gang violence has evolved into a permanent system that promotes and justifies mass arbitrary detentions' [Revision: the state of exception was extended again in November 2026; checked 2026-12-02.]",
"deamj":"US Department of Justice (April 2026): it placed FDA-approved and state-licensed medical marijuana products in Schedule III, 'Strengthening Medical Research While Maintaining Strict Federal Controls' [Revision: other marijuana stays in Schedule I; checked 2026-12-02.]",
"eodp":"US Executive Order 14164 (2025): 'Capital punishment is an essential tool for deterring and punishing those who would commit the most heinous crimes'",
"amndp":"Amnesty International (organisation claim): 'The death penalty is a violation of the right to life and is the ultimate cruel, inhuman and degrading punishment.'",
"ukcourts":"UK Ministry of Justice (GOV.UK) on the Courts and Tribunals Bill: 'more serious cases will continue to be heard in front of a jury, keeping juries the cornerstone of British justice.' [Revision: judge-only Crown Court trials dropped; removing the right to elect a jury in either-way cases remains; Bill at Lords third reading per the Parliament Bills API; checked 2026-12-02.]",
# Economy
"zucstat":"[Revision: France's proposed 2% minimum tax on wealth above €100 million ('Zucman tax') was rejected by the National Assembly in October 2026 and the Senate in November 2026; checked 2026-12-02.]",
"tariff":"US Supreme Court, Learning Resources v. Trump (20 February 2026), syllabus: 'IEEPA does not authorize the President to impose tariffs.' [Revision: tariffs under other statutes (s.232, s.301) are unaffected and refunds remain unresolved; checked 2026-12-02.]",
"lpc":"Low Pay Commission (UK, October 2026): 'LPC recommendations take the National Living Wage to £13.21' from April 2027.",
"cook":"US Supreme Court, Trump v. Cook (29 June 2026): the Government's reading would clash with 'our Nation's tradition of central banking protected from political interference.' [Revision: stay denied; Governor Cook stays while her suit continues; checked 2026-12-02.]",
"fedind":"Federal Reserve FAQ: Congress structured the Fed so its monetary policy decisions 'do not become subject to political pressures that could lead to undesirable outcomes.'",
# Borders, nations, history
"eo14160":"US Executive Order 14160 (2025): 'The privilege of United States citizenship is a priceless and profound gift.'",
"barbara":"US Supreme Court, Trump v. Barbara (30 June 2026): such children 'are citizens at birth under the Fourteenth Amendment's' Citizenship Clause. [Revision: EO 14160 held invalid; Justices Thomas and Alito dissented; checked 2026-12-02.]",
"cjeu":"Court of Justice of the EU (press release, August 2025): 'the designation of a third country as a 'safe country of origin' must be amenable to effective judicial review'",
"canmult":"Canadian Multiculturalism Act, s.3(1): 'multiculturalism is a fundamental characteristic of the Canadian heritage and identity'",
"eo14253":"US Executive Order 14253 (2025): 'This revisionist movement seeks to undermine the remarkable achievements of the United States by casting its founding principles and historical milestones in a negative light.'",
"caricom":"CARICOM Reparations Commission (organisation claim), Ten-Point Plan: reconciliation 'requires as a precondition the offer of a sincere formal apology by the governments of Europe.'",
# War, peace, planet
"es111":"UN General Assembly resolution ES-11/1 (2022): 'Deplores in the strongest terms the aggression by the Russian Federation against Ukraine' and demands it 'immediately, completely and unconditionally withdraw all of its military forces' [Revision: no ceasefire or peace deal as of late November 2026; talks produced a prisoner exchange; checked 2026-12-02.]",
"nato":"NATO Hague Summit Declaration (2025): 'Allies commit to invest 5% of GDP annually on core defence requirements as well as defence-and security-related spending by 2035'",
"tpnw":"UN Office for Disarmament Affairs: the TPNW 'entered into force on 22 January 2021' and 'also prohibits the deployment of nuclear weapons on national territory'",
"iccputin":"ICC (March 2023): 'There are reasonable grounds to believe that Mr Putin bears individual criminal responsibility'",
"iccnet":"ICC (November 2024): judges found 'reasonable grounds to believe that Mr Netanyahu and Mr Gallant each bear criminal responsibility as civilian superiors'",
"eo14203":"US Executive Order 14203 (2025): the ICC 'has engaged in illegitimate and baseless actions targeting America and our close ally Israel.'",
"ukpal":"UK Prime Minister's statement (21 September 2025): 'To revive the hope of peace and a Two State Solution' the United Kingdom 'Formally recognises the State of Palestine.'",
"ilpal":"Israeli Prime Minister Benjamin Netanyahu, as reported by NBC News (21 September 2025): recognition is an 'absurd reward for terrorism' and 'A Palestinian state will not be established west of the Jordan River.'",
"cca":"UK Climate Change Act 2008, s.1 (as amended): the duty to ensure 'the net UK carbon account for the year 2050 is at least' 100% lower than the 1990 baseline.",
"eo14162":"US Executive Order 14162 (2025): ordering 'formal written notification of the United States' withdrawal from the Paris Agreement' [Revision: the withdrawal took effect on 27 January 2026, one year after the UN depositary received notice; the US has also notified withdrawal from the UNFCCC, due February 2027; checked 2026-12-02.]",
}
