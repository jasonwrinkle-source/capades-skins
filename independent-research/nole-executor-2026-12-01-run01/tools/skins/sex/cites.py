# Sex: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by sex-work/verifyfast.py; none needed manual confirmation).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by sex-work/quotecheck.py).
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
"tommys":"Tommy's (UK pregnancy charity; the NHS sex-in-pregnancy page redirects to it; organisation guidance, fetched 2026-12-02): 'You may need to try new positions.' ... 'It is important to say what is and is not comfortable for you.'",
"whohpv":"WHO, HPV fact sheet: 'HPV vaccines should be given to all girls aged 9–14 years, before they become sexually active.'",
"nhshpv":"NHS: 'All children aged 12 to 13 (school year 8) are offered the HPV vaccine.'",
"whoprep":"WHO, HIV fact sheet: PrEP 'is an antiretroviral (ARV) medication used by HIV-negative people to reduce the risk of HIV acquisition.'",
"nhsprep":"NHS: 'It's very effective when taken correctly.'",
"spainlo":"Spain, Organic Law 10/2022 (art. 178 Criminal Code): 'Sólo se entenderá que hay consentimiento cuando se haya manifestado libremente mediante actos que, en atención a las circunstancias del caso, expresen de manera clara la voluntad de la persona.' (consent exists only when freely expressed by acts that clearly show the person's will) [Revision: Organic Law 4/2023 raised penalties after sentence reductions under the 2022 law but kept the consent definition, per its preamble as quoted in Spanish legal commentary; the consolidated BOE text was not fetched; checked 2026-12-02.]",
"amnsw":"Amnesty International (organisation claim, 2016): its policy 'recommends the decriminalization of consensual sex work, including those laws that prohibit associated activities—such as bans on buying'",
"da71":"UK Domestic Abuse Act 2021, s.71 (England and Wales): 'It is not a defence that V consented to the infliction of the serious harm for the purposes of obtaining sexual gratification'",
"da70":"UK Domestic Abuse Act 2021, s.70 (new s.75A Serious Crime Act 2015): a person commits an offence if they 'intentionally strangles another person'; 'It is a defence to an offence under this section for A to show that B consented to the strangulation or other act', but not if 'B suffers serious harm' and A intended or was reckless as to it. [Revision: in force since 2022; separately, the Crime and Policing Act 2026 s.104 made possessing or publishing pornography depicting strangulation an offence in England and Wales from 6 November 2026; checked 2026-12-02 on legislation.gov.uk.]",
"cpa104":"UK Crime and Policing Act 2026, s.104 (new s.67A Criminal Justice and Immigration Act 2008): an offence to possess or publish a pornographic image that 'portrays, in an explicit and realistic way, a person strangling or suffocating another person' [Revision: in force in England and Wales from 6 November 2026; checked 2026-12-02.]",
"sca76":"UK Serious Crime Act 2015, s.76: an offence where a person 'repeatedly or continuously engages in behaviour towards another person (B) that is controlling or coercive' and 'the behaviour has a serious effect on B'.",
"cpsbrown":"Crown Prosecution Service (England and Wales), consent guidance: section 71 'codifies the principle set out in the case of R v Brown [1993] 2 WLR 556', so a defendant 'will be unable to rely on a victim's consent to the infliction of such harm as part of any so-called 'rough sex' defence'.",
"cpsbdsm":"Crown Prosecution Service, consent guidance (rebutting a myth): 'BDSM can be explored between two consenting adults following discussion about safety and harm'; 'Consent is an ongoing act and can be subject to certain conditions.'",
"cpsdef":"Crown Prosecution Service, citing Sexual Offences Act 2003 s.74: a person consents 'if he agrees by choice, and has the freedom and capacity to make that choice'.",
}
