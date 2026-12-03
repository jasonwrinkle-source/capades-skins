# Flex: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by flex-work/verifyfast.py; 1 confirmed by hand in manual.json).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by flex-work/quotecheck.py).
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
        return f"{au} ({y}, {loc}) '{ti}' "+(f"arXiv:{doi[6:]}" if doi.startswith("arXiv:") else f"doi:{doi}")
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)


FX="fetched 2026-12-02"
DOCS="FlexCapades app docs (the app's own published claim, labelled; local copy of the hosted guide/FAQ/glossary/quick start at FlexCapades HEAD 9ef60f9, read 2026-12-02)"
W={
"wcag44":f"W3C, WCAG 2.2 (W3C Recommendation; w3.org/TR/WCAG22, {FX}), SC 2.5.5 Target Size (Enhanced), Level AAA: 'The size of the target for pointer inputs is at least 44 by 44 CSS pixels'",
"wcag24":f"W3C, WCAG 2.2 ({FX}), SC 2.5.8 Target Size (Minimum), Level AA: 'The size of the target for pointer inputs is at least 24 by 24 CSS pixels'",
"wcag143":f"W3C, WCAG 2.2 ({FX}), SC 1.4.3 Contrast (Minimum), Level AA: text needs 'a contrast ratio of at least 4.5:1'",
"webaim":f"WebAIM, The WebAIM Million (2026 report; organisation claim, {FX}): '95.9% of home pages had detected WCAG 2 failures' [Revision: WebAIM Million 2026; re-check each annual report]",
"gdpr9":f"Regulation (EU) 2016/679 (GDPR) Art. 9(1) (text via legislation.gov.uk, {FX}): processing of 'data concerning a natural person's sex life or sexual orientation shall be prohibited', unless an Art. 9(2) exception such as explicit consent applies",
"gdpr25":f"GDPR Art. 25(2) ({FX}): controllers must ensure that 'by default, only personal data which are necessary for each specific purpose of the processing are processed'",
"gdpr20":f"GDPR Art. 20(1) ({FX}): a right to receive one's data 'in a structured, commonly used and machine-readable format'",
"gdpr7":f"GDPR Art. 7(3) ({FX}): 'It shall be as easy to withdraw as to give consent'",
"eprivacy":f"Directive 2002/58/EC (ePrivacy) Art. 5(3) as amended in 2009 (legislation.gov.uk, {FX}): storage or access on a device without consent only where 'strictly necessary in order for the provider of an information society service explicitly requested by the subscriber or user to provide the service'",
"apple114":f"Apple, App Review Guidelines (company rules, labelled; {FX}) 1.1.4: apps may not contain 'Overtly sexual or pornographic material'",
"appleugc":f"Apple, App Review Guidelines 1.2 (company rules, labelled): 'Apps that enable users to create, generate, upload, share, or otherwise contribute content present particular challenges'",
"applelogin":f"Apple, App Review Guidelines 5.1.1(v) (company rules, labelled): 'If your app doesn't include significant account-based features, let people use it without a login'; 'If your app supports account creation, you must also offer account deletion within the app'",
"osa81":f"UK Online Safety Act 2023, s.81(3) (legislation.gov.uk, {FX}): age verification or estimation must be 'highly effective at correctly determining whether or not a particular user is a child'",
"ofcom":"Ofcom, 'Age checks to protect children online' (16 January 2025; read via fetch and saved, as for the Tech skin): 'methods including self-declaration of age and online payments which don't require a person to be 18 are not highly effective' [Revision: Ofcom guidance as of January 2025]",
"eff":f"Electronic Frontier Foundation (advocacy organisation claim; eff.org, {FX}): 'every age-verification system is, at its core, a surveillance system'",
"aiact50":f"EU AI Act (Regulation (EU) 2024/1689) Art. 50(2) (unofficial consolidated text at artificialintelligenceact.eu, labelled; {FX}): generative systems' outputs must be 'marked in a machine-readable format and detectable as artificially generated or manipulated' [Revision: Art. 50 applies from 2 August 2026]",
"osd":f"Open Source Initiative, The Open Source Definition (organisation text; opensource.org, {FX}): 'Open source doesn't just mean access to the source code'; 'The license must not restrict anyone from making use of the program in a specific field of endeavor'",
"ccbysa":f"Creative Commons, Attribution-ShareAlike 4.0 deed (organisation text; {FX}): 'If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original'",
"covenant":f"Contributor Covenant 2.1 (community code of conduct; {FX}): members 'pledge to make participation in our community a harassment-free experience for everyone'",
"ftc255":f"US FTC Guides Concerning the Use of Endorsements and Testimonials, 16 CFR Part 255 (eCFR, {FX}): advertisers should ensure endorsers 'disclose unexpected material connections'",
"localfirst":f"Kleppmann, Wiggins, van Hardenberg and McGranaghan, 'Local-first software' (Ink & Switch essay, 2019; {FX}): 'the cloud gives us collaboration, but old-fashioned apps give us ownership'",
"nngpd":f"Jakob Nielsen, 'Progressive Disclosure' (Nielsen Norman Group article, 2006; company article, labelled; {FX}): 'Progressive disclosure defers advanced or rarely used features to a secondary screen, making applications easier to learn and less error-prone'",
"nngheur":f"Nielsen Norman Group, '10 Usability Heuristics' (company article, labelled; {FX}): 'The design should always keep users informed about what is going on'",
"sag":"SAG-AFTRA, Standards and Protocols for the Use of Intimacy Coordinators (2020; union document, search-index text of the PDF because sagaftra.org returned 403 to direct fetch, marked): a coordinator is 'an advocate, a liaison between actors and production'; the aim is that actors 'give their informed and continued consent'",
"ynm":"Scarleteen, 'Yes, No, Maybe So: A Sexual Inventory Stock List' (sex-education organisation; Tulane Campus Health PDF copy, fetched 2026-12-02): a self-inventory titled 'a sexual inventory stock list' with Yes, No and Maybe codes",
"d_local":f"{DOCS}: 'No account. No cloud. Your data never leaves your device.'",
"d_optout":f"{DOCS}, 'What the gate counts': 'There is no opt-out, because there is nothing to opt out of'; 'The anonymous survey is separate, and it asks first'",
"d_earn":f"{DOCS}, 'First run': 'The map is what you earn, not where you start.'",
"d_hide":f"{DOCS}: 'Hiding them early keeps a new user focused on the first pass'",
"d_pop":f"{DOCS}: 'Categories are ordered by synthesized popularity, most popular first'",
"d_blind":f"{DOCS}: 'Blind Comparison deletes non-matching data at import'",
"d_keys":f"{DOCS}, Scribe 5.0: 'powered by your own API keys'",
"d_vibe":f"{DOCS}, credits: the current version 'was vibe coded over 52 days' [Revision: as stated for 18 November 2026]",
"d_gate":f"{DOCS}: 'The vanilla maps are ungated' (the adult map opens behind a gate)",
"d_hard":f"{DOCS}: Scribe 'keeps anything marked as a Hard Limit' out of what it writes",
"bean":"Sean Bean, actor, on intimacy coordinators, as reported by Variety (8 August 2022) from a Times Magazine interview (reported speech; search-index text, marked): 'I think the natural way lovers behave would be ruined by someone bringing it right down to a technical exercise'",
"d_fantasy":f"{DOCS}: a 'Fantasy only' marker that 'stays distinct from a Hard Limit'",
"d_patron":f"{DOCS}: 'the site stays up because of patrons'",
"d_rights":f"{DOCS}, footer: 'All rights reserved'",
}
