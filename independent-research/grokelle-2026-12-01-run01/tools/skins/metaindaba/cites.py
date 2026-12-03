# Meta-Indaba: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by metaindaba-work/verifyfast.py; 1 confirmed by hand in manual.json).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by metaindaba-work/quotecheck.py).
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

W={
"quaker":"Britain Yearly Meeting, Quaker Faith & Practice ch. 3 (qfp.quaker.org.uk, fetched 2026-12-02): 'We do not vote in our meetings, because we believe that this would emphasise the divisions between differing views'; unity depends on 'a willingness to recognise and accept the sense of the meeting as recorded in the minute, knowing that our dissenting views have been heard and considered'",
"quaker_silent":"Quaker Faith & Practice ch. 3: 'those who are silent can help to develop the sense of the meeting if they listen in a spirit of worship'",
"rfc7282":"IETF, RFC 7282 'On Consensus and Humming in the IETF' (2014; rfc-editor.org, fetched 2026-12-02): 'Lack of disagreement is more important than agreement'; 'Five people for and one hundred people against might still be rough consensus'",
"wto":"WTO, Marrakesh Agreement Art. IX:1 note (wto.org, fetched 2026-12-02): a body 'shall be deemed to have decided by consensus on a matter submitted for its consideration, if no Member, present at the meeting when the decision is taken, formally objects to the proposed decision'",
"ipcc":"IPCC, Principles Governing IPCC Work (ipcc.ch, fetched 2026-12-02): the Panel 'shall use all best endeavours to reach consensus'; if consensus is not possible, for reports 'differing views shall be explained and, upon request, recorded'",
"sfa":"Sociocracy For All (organisation claim, fetched 2026-12-02): 'You can think of consent as a version of consensus'; 'The ' range of tolerance' is everything that is not our preference but also not something we would object to'",
"seeds":"Seeds for Change, consensus guide (organisation claim, fetched 2026-12-02): 'A block stops a proposal from being agreed'; 'If a few people stand aside or declare reservations, then the group could go ahead anyway'; 'Some groups also have majority voting as a backup, often requiring an overwhelming vote such as 80% or 90%'",
"seeds_block":"Seeds for Change: 'Some groups introduce a rule that the block is only to be used if a proposal goes against the core aims and principles of the group'",
"freeman":"Jo Freeman, 'The Tyranny of Structurelessness' (1972; jofreeman.com, fetched 2026-12-02): 'there is no such thing as a structureless group'; informal structure 'forms the basis for elites'",
"enb":"Earth Negotiations Bulletin, COP21 summary (via search-index text of enb.iisd.org): COP21 President Fabius set three principles: 'nothing is agreed until everything is agreed; all parties are included; and transparency is upheld', and 'announced four informal ministerial consultations, referred to as indabas'",
"reuters":"Reuters (11 Dec 2015, via search-index text), quoting South African delegate Brian Mantlana: in an indaba 'only principal elders and headmen are at the table', but 'the meeting is open to all' (reported speech and paraphrase)",
"sa1993":"Constitution of the Republic of South Africa Act 200 of 1993, postamble (gov.za, fetched 2026-12-02): 'there is a need for understanding but not for vengeance, a need for reparation but not for retaliation, a need for ubuntu but not for victimisation'",
"chatham":"Chatham House (organisation claim; via WebFetch 2026-12-02): 'participants are free to use the information received, but neither the identity nor the affiliation of the speaker(s), nor that of any other participant, may be revealed'; it 'allows people to speak as individuals'",
"wfg":"Well-being of Future Generations (Wales) Act 2015, s.5(2)(a) (legislation.gov.uk, fetched 2026-12-02): public bodies must take account of 'the importance of balancing short term needs with the need to safeguard the ability to meet long term needs'",
}
