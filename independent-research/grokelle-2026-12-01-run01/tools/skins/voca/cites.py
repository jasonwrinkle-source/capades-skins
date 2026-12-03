# Voca: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles and DOI books, Open Library then Crossref for other books; produced 2026-12-02 by voca-work/verifyfast.py).
# W = laws, directives, regulators, international bodies, court opinions, church documents and labelled company or organisation claims, fetched 2026-12-02 and quoted in their own words.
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
# International bodies and church documents
"philad":"ILO, Declaration of Philadelphia (1944): 'labour is not a commodity'; 'freedom of expression and of association are essential to sustained progress'; aim: 'the employment of workers in the occupations in which they can have the satisfaction of giving the fullest measure of their skill and attainments' (webapps.ilo.org)",
"laborem":"John Paul II, *Laborem Exercens* (1981): 'work is \"for man\" and not man \"for work\"'; 'from work it derives its specific dignity' (vatican.va)",
"rerum":"Leo XIII, *Rerum Novarum* (1891): 'wages ought not to be insufficient to support a frugal and well-behaved wage-earner' (vatican.va)",
"whoburn":"WHO, ICD-11 (news release 28 May 2019): 'Burn-out is a syndrome conceptualized as resulting from chronic workplace stress that has not been successfully managed'; it 'should not be applied to describe experiences in other areas of life' (who.int)",
"wholong":"WHO and ILO, joint news release (17 May 2021): 'Long working hours led to 745 000 deaths from stroke and ischemic heart disease in 2016'; WHO Director-General: 'No job is worth the risk of stroke or heart disease.' (who.int)",
"ilo190":"ILO, Convention No. 190 (2019): 'the first international treaty to recognize the right of everyone to a world of work free from violence and harassment' (ilo.org)",
"iloai":"ILO, *Generative AI and jobs: A 2025 update*: 'Globally, one in four workers are in an occupation with some GenAI exposure'; 'transformation of jobs is the most likely impact of GenAI' (ilo.org) [Revision: ILO exposure index, 2025 update]",
"ilocare":"ILO, *Care work and care jobs for the future of decent work* (2018): the report 'analyses the ways in which unpaid care work is recognized and organized' and finds gender inequalities 'inextricably linked with care work' (ilo.org)",
"icjao":"International Court of Justice, advisory opinion (21 May 2026): 'By ten votes to four, Is of the opinion that the right to strike of workers and their organizations is protected under the Freedom of Association and Protection of the Right to Organise Convention, 1948 (No. 87)' (icj-cij.org) [Revision: advisory opinion of 21 May 2026; scope left open]",
"unstrike":"UN News (May 2026) on the ICJ opinion: the conclusion 'does not entail any determination on the precise content, scope or conditions for the exercise of that right' (news.un.org)",
"icjtomka":"ICJ, dissenting opinion of Judge Tomka (21 May 2026): 'The historical record leaves little doubt that a right to strike was not intended by the treaty's drafters or by its trade-union proponents to be included in the Convention.' (icj-cij.org)",
# European Union
"wtd":"EU Working Time Directive 2003/88/EC, Art. 6: 'the average working time for each seven-day period, including overtime, does not exceed 48 hours' (legislation.gov.uk copy of the adopted text)",
"wlb":"EU Work-Life Balance Directive (EU) 2019/1158: fathers have 'the right to paternity leave of 10 working days'; Art. 5(2): 'two months of parental leave cannot be transferred' (legislation.gov.uk copy)",
"euwb":"EU Whistleblower Directive (EU) 2019/1937, Art. 19: Member States 'shall take the necessary measures to prohibit any form of retaliation'; Art. 6: protection if 'they had reasonable grounds to believe that the information on breaches reported was true at the time of reporting' (legislation.gov.uk copy)",
"ecpay":"European Commission on the Pay Transparency Directive (EU) 2023/970: 'a prohibition to ask salary history and a prohibition of non-disclosure agreements on salaries'; 'Following the transposition deadline of 7 June 2026' (commission.europa.eu) [Revision: transposition status after 7 June 2026]",
"eppay":"European Parliament (2023): 'Women in the EU on average earn 13% less than men'; 'Companies will have to act if their gender pay gap is over 5%' (europarl.europa.eu)",
"epplat":"European Parliament on the Platform Work Directive (2024): it 'obliges EU countries to establish a rebuttable legal presumption of employment'; 'it is up to the platform to prove that there is no employment relationship' (europarl.europa.eu) [Revision: transposition due 2026]",
"ecdiv":"European Commission, diversity charters: 'By signing a diversity charter, an organisation commits to promoting diversity and equal opportunities for its staff.' (commission.europa.eu)",
# United States and other governments
"ftcnc":"US FTC press release (5 Sep 2025): 'The district court found that the FTC does lack the authority, and prohibited enforcement of the Rule.'; 'The Commission voted 3-1 to dismiss the appeal and accede to the vacatur.' (copy at business.cch.com) [Revision: no federal noncompete rule in force]",
"dolintern":"US Department of Labor, Fact Sheet #71 (via fetch): courts use the 'primary beneficiary test'; a factor is whether 'the intern's work complements, rather than displaces, the work of paid employees' (dol.gov)",
"doltip":"US Department of Labor, Fact Sheet #15 (via fetch): 'An employer must pay a tipped worker at least $2.13 per hour under the FLSA'; some states 'prohibit the taking of a tip credit' (dol.gov) [Revision: federal tip-credit figures]",
"blsunion":"US Bureau of Labor Statistics (via fetch; 18 Feb 2026): 'The union membership rate--the percent of wage and salary workers who were members of unions --was 10.0 percent in 2025'; in 1983 it 'was 20.1 percent' (bls.gov) [Revision: 2025 data, October missing]",
"eo14173":"US Executive Order 14173 (Jan 2025): institutions 'have adopted and actively use dangerous, demeaning, and immoral race- and sex-based preferences under the guise of so-called \"diversity, equity, and inclusion\" (DEI)' (whitehouse.gov) [Revision: federal DEI policy]",
"eeocdei":"US EEOC, 'What You Should Know About DEI-Related Discrimination at Work' (2025): 'an employee may be able to plausibly allege or prove that a diversity or other DEI-related training created a hostile work environment' (eeoc.gov) [Revision]",
"eeocra":"US EEOC, guidance on reasonable accommodation under the ADA: 'In general, an accommodation is any change in the work environment or in the way things are customarily done that enables an individual with a disability to enjoy equal employment opportunities.'; '\"Undue hardship\" means significant difficulty or expense' (eeoc.gov)",
"nycaedt":"New York City Local Law 144 of 2021 (DCWP): it 'prohibits employers and employment agencies from using an automated employment decision tool unless the tool has been subject to a bias audit within one year of the use of the tool' (nyc.gov)",
"fwdisc":"Australia, Fair Work Ombudsman (via fetch): 'Employees have the right to refuse to monitor, read or respond to contact, or attempted contact, outside their working hours unless doing so is unreasonable.'; the rules 'don't make out of hours contact unlawful' (fairwork.gov.au)",
"ukapp":"GOV.UK, 'Become an apprentice': 'Apprenticeships combine practical training in a job with study.'; apprentices 'be an employee earning a wage and getting holiday pay' with training of 'at least 20% of your normal working hours' (gov.uk)",
# Company and organisation claims (labelled)
"amzrto":"Company executive claim — Amazon CEO Andy Jassy (Sep 2024): 'we've decided that we're going to return to being in the office the way we were before the onset of COVID'; 'we continue to believe that the advantages of being together in the office are significant' (aboutamazon.com) [Revision]",
"fdw":"Organisation claim — 4 Day Week Global, UK results page: '92% of businesses plan to continue'; '71% decrease in employee burnout' (4dayweek.com)",
"gallup":"Company claim — Gallup, State of the Global Workplace (2026 edition): 'global employee engagement fell to 20% in 2025, its lowest level since 2020' (gallup.com) [Revision]",
"mswti":"Company claim — Microsoft and LinkedIn, 2024 Work Trend Index: '75% of global knowledge workers using it'; '78% of AI users are bringing their own AI tools to work' (microsoft.com) [Revision]",
"basecamp":"Company executive claim — Basecamp co-founder Jason Fried (2021): 'No more societal and political discussions on our company Basecamp account.' (world.hey.com)",
}
