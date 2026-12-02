# Formats Key-results citations from the registry verified online (cites_verified.json: Crossref for articles/chapters,
# Open Library for books; produced 2026-12-01 by philos-work/verify.py). Web/official sources in W were fetched directly.
import json, os, html
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
# Items where Crossref matched only a reprint or nothing: original publication confirmed by hand on PhilPapers/JSTOR/PDCnet/
# publisher records or a Crossref DOI lookup (2026-12-02); source of each confirmation kept in manual.json.
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        m=dict(MAN[k]); m["title"]=(A.get(k) or B.get(k))[2]; m["authors"]=[]; r=m
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=html.unescape(r["venue"]); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}'"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    y=yr if yr>0 else None
    return f"{au} ({y}) *{ti}*" if y else f"{au}, *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)
W={
"fides":"John Paul II, *Fides et Ratio* (1998), opening: 'Faith and reason are like two wings on which the human spirit rises to the contemplation of truth' (vatican.va)",
"deifilius":"First Vatican Council, *Dei Filius* (1870), ch. 2: God 'can be known with certainty from the consideration of created things, by the natural power of human reason'; ch. 4: 'there can never be any real disagreement between faith and reason' (papalencyclicals.net; EWTN library)",
"ccc2373":"*Catechism of the Catholic Church* §2373: 'Sacred Scripture and the Church's traditional practice see in large families a sign of God's blessing and the parents' generosity' (vatican.va)",
"undecl":"UN General Assembly, Pact for the Future, Annex II, *Declaration on Future Generations* (A/RES/79/1, 22 September 2024): 'resolving to ensure that present generations act with responsibility towards safeguarding the needs and interests of future generations'",
"wales":"Well-being of Future Generations (Wales) Act 2015, s. 5: public bodies must act so 'that the needs of the present are met without compromising the ability of future generations to meet their own needs' (legislation.gov.uk)",
"unesco":"UNESCO (2007), *Philosophy, a School of Freedom: Teaching Philosophy and Learning to Philosophize* (ed. M. Goucha; unesdoc.unesco.org)",
"france":"Ministère de l'Éducation nationale, *Programme de philosophie de terminale générale* (arrêté of 19 July 2019, BO spécial no. 8, 25 July 2019)",
"eef15":"Education Endowment Foundation, *Philosophy for Children* efficacy trial (Durham University evaluators, 2015)",
"eef21":"Education Endowment Foundation, *Philosophy for Children: effectiveness trial* (NFER evaluators, March 2021)",
"pew20":"Pew Research Center (20 July 2020), 'The Global God Divide'",
"pew17":"Pew Research Center (16 October 2017), 'Globally, Broad Support for Representative and Direct Democracy'",
"pew21":"Pew Research Center (18 November 2021), 'What Makes Life Meaningful? Views From 17 Advanced Economies'",
"oecd20":"OECD (2020), *Innovative Citizen Participation and New Democratic Institutions: Catching the Deliberative Wave*",
"gallup22":"Gallup (17 June 2022), 'Belief in God in U.S. Dips to 81%, a New Low'",
"wb26":"World Bank, Poverty and Inequality Platform, September 2026 global poverty update (blogs.worldbank.org, 22 September 2026)",
"gwwc":"Giving What We Can, members page (givingwhatwecan.org/about-us/members, read 1 December 2026)",
"pp20":"PhilPapers Survey 2020 results (survey2020.philpeople.org)",
}
