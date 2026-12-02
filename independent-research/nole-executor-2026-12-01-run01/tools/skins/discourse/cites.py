# Discourse: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by discourse-work/verifyfast.py; 1 confirmed by hand in manual.json).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by discourse-work/quotecheck.py).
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
# Classical and public-domain texts (fetched translations)
"aristotle":"Aristotle, Rhetoric I.1-2 (W. Rhys Roberts translation, MIT Internet Classics Archive, fetched 2026-12-02): 'Rhetoric is the counterpart of Dialectic'; 'Rhetoric may be defined as the faculty of observing in any given case the available means of persuasion'",
"gorgias":"Plato, Gorgias (Jowett translation, MIT Internet Classics Archive, fetched 2026-12-02): Socrates puts it to Gorgias that 'rhetoric is the artificer of persuasion', and later calls it a part of what he sums up 'under the word \"flattery\"'",
"mill":"J. S. Mill, On Liberty (1859), ch. 2 (Wikisource, fetched 2026-12-02): 'He who knows only his own side of the case, knows little of that.'",
# Universities and campus organisations
"chicago":"University of Chicago, Report of the Committee on Freedom of Expression (2015; PDF fetched 2026-12-02): 'concerns about civility and mutual respect can never be used as a justification for closing off discussion of ideas'; members 'may not obstruct or otherwise interfere with the freedom of others to express views they reject or even loathe'",
"kalven":"University of Chicago, Kalven Committee, Report on the University's Role in Political and Social Action (1967; PDF fetched 2026-12-02): 'The university is the home and sponsor of critics; it is not itself the critic.'",
"fire":"FIRE (Foundation for Individual Rights and Expression; organisation claim), adoption lists fetched 2026-12-02: institutional neutrality means colleges 'should not, as institutions, take positions on social and political issues' unless they threaten the university's mission [Revision: list as of 2 Dec 2026]",
# Schools and broadcasters
"dfe":"UK Department for Education, 'Political impartiality in schools' (gov.uk, fetched 2026-12-02): schools 'must prohibit the promotion of partisan political views' and 'should take steps to ensure the balanced presentation of opposing views on political issues'",
"dfe_ext":"UK Department for Education, 'Political impartiality in schools': schools 'should not under any circumstances work with, or use materials produced by, external agencies that take extreme political positions on these matters'",
"bbc":"BBC Editorial Guidelines, Section 4 Impartiality (fetched 2026-12-02): impartiality 'means not favouring one side over another and reflecting all relevant sides of the debate'; 'There is no requirement to give all views equal weight – false equivalence does not achieve impartiality and should be avoided.'",
"bbc_due":"BBC Editorial Guidelines, Impartiality: 'The highest level of impartiality is required in news and journalism in all its forms, giving due weight to events, opinion and the main strands of argument.'",
# Fact-checking, debates and elections
"ifcn":"International Fact-Checking Network, Code of Principles (Poynter; organisation claim, fetched 2026-12-02): 'Signatory organizations fact-check claims using the same standard for every fact check'; a signatory must not declare or show 'support for any party, any politician or political candidate'",
"cpd":"Commission on Presidential Debates (organisation claim, debates.org, fetched 2026-12-02): 'The CPD's primary mission is to ensure, for the benefit of the American electorate, that general election debates are held every four years'",
"wales":"Welsh Government, Senedd Cymru (Member Accountability and Elections) Act 2026 page (8 Jun 2026, fetched 2026-12-02): Part 3 places a duty on ministers to make provision 'prohibiting the making or publishing of false or misleading statements of fact, before or during an election, for the purpose of affecting the return of any candidate'; 'the provisions of Part 3 will come into force on 27 June 2026' [Revision: no offence made as of 2 Dec 2026]",
"nsda":"National Speech & Debate Association (organisation claim, fetched 2026-12-02): 'Public Forum Debate (PF) is a two-on-two debate that focuses on current event topics.'",
# Dialogue organisations
"braver":"Braver Angels (organisation claim, braverangels.org, fetched 2026-12-02): 'Engagement workshops bring Reds and Blues together in the same room.'; 'Self-Change workshops help you examine your own side.'",
"stanford":"Stanford Deliberative Democracy Lab page on Deliberative Polling (organisation claim, fetched 2026-12-02): 'A random, representative sample is first polled on the targeted issues'; the process 'has the statistical representativeness of a scientific sample but it also has the concreteness and immediacy of a focus group'",
"aior":"Stanford Deliberative Democracy Lab, America in One Room page, quoting Stanford News (organisation claim): 'informed and moderated discussion that transcends partisan identities – can lead to a depolarized and more democratic society, according to Stanford research'",
}
