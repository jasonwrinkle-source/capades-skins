# Dance: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles and DOI books, Open Library then Crossref for other books; produced 2026-12-02 by dance-work/verifyfast.py).
# W = official, organiser, federation and heritage texts fetched directly 2026-12-02 and quoted in their own words.
import json, os, html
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
        y=r["year"]; ven=html.unescape(r.get("venue") or r.get("publisher") or ""); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)
W={
"wdsfcpl":"WDSF Competition Rules 2026, rule D.2.1.1: 'A couple consists of a male and a female partner' (worlddancesport.org rules page, 2026 file) [Revision: 2026 rules]",
"wdsfjs":"WDSF Competition Rules 2026, rule E.8.4.2: judging can be 'Relative (WDSF RJS), according to the Skating System' or 'Absolute (WDSF AJS), according to WDSF Performance Assessment Standards'; under AJS 'Ranking & scores… can be made visible after each dance in the final' (rule E.8.6.3) [Revision: 2026 rules]",
"wdsfdope":"WDSF Competition Rules 2026: 'The WDSF recognises the Anti-Doping policies of the World Anti-Doping Agency (WADA)'; rule D.2.2.3 bars a competitor who has represented a country 'in a different DanceSport System' from switching countries for 355 days [Revision: 2026 rules]",
"wdsfdress":"WDSF Dress Regulations (part of the Competition Rules): make-up, which 'includes face make-up, artificial tan, nail polish, artificial nails, and artificial eye lashes', is 'Not allowed' for Juvenile and Junior I; for a female athlete (FA), 'A FA dress and makeup must be appropriate for her age and the level of competition' [Revision: 2026 file]",
"wdsfla28":"WDSF statement (16 Oct 2023): 'While profoundly disappointed with the LA28 decision, the WDSF is proud of all that it has accomplished, together with the Breaking community' (worlddancesport.org)",
"nbc26":"NBC Sports (21 Aug 2026), quoting WDSF President Shawn Tay: 'Our proposal for Brisbane 2032 is about securing a long-term future for our athletes… We proved in Paris that breaking belongs on the world's biggest stage' (nbcsports.com) [Revision: bid pending]",
"bitume":"Bitume (Nov 2026): 'En décembre 2026, la commission exécutive du CIO dira quels sports sont recommandés d'office… Le programme définitif sera voté à la 147e Session du CIO, en avril 2027' (bitumemag.com) [Revision: undecided at 2026-12-02]",
"ndcacpl":"NDCA Rules, II.A.7.a: a couple is 'a leader and follower without regard to the sex or gender of the dancer'; '(1) Partners may not switch roles at any time during an event' (ndca.org, July 2026 rule book) [Revision: 2026 rules]",
"ndcapa":"NDCA Rules, II.A.4: 'The term \"Pro/Am\" refers to a registered professional dancer/teacher dancing with their registered student'; the student 'competes in Ballroom dance purely as an avocation' (ndca.org, July 2026 rule book)",
"istdrole":"ISTD Modern Ballroom specification: the graded examinations 'are suitable for both genders and are designed to develop the strengths and abilities of both Leader and Follower candidates. Candidates take the examination in one role'; awards may be retaken in 'a different category e.g. \u2018couples\u2019 or \u2018opposite role\u2019' (istd.org, Sept 2026 specification)",
"istdpart":"ISTD Modern Ballroom specification (medal tests): 'Candidates must provide their own partners who may be amateur or professional'; in couples tests 'The partnership is assessed as a couple' (istd.org)",
"wsdcrole":"WSDC Registry Event Rules v2026.1B: 'Events that wish to require male/Leader and female/Follower roles must be pre-approved by the Board'; 'Competitors will be awarded points as either a Leader or Follower' (worldsdc.com) [Revision: 2026 rules]",
"wsdcjj":"WSDC Registry Event Rules v2026.1B: Jack and Jill contests 'must maintain the integrity of random and unbiased selection (i.e., rotating partners, pairing of partners, and music selection)'; 'a choice of music categories (e.g., slow blues / fast contemporary) for finals may be offered'; finals use the 'Relative Placement scoring system' (worldsdc.com) [Revision: 2026 rules]",
"mundial":"Reglamento Tango BA Mundial de Baile 2026: 'Las parejas participantes podrán estar integradas por personas físicas de cualquier nacionalidad y género, mayores de DIECIOCHO (18) años'; 'La participación en el Mundial de Baile 2026 es gratuita' (tangoba.org / Boletín Oficial de la Ciudad de Buenos Aires) [Revision: 2026 rules]",
"argcod":"Argentina, Ministry of Culture register of intangible heritage, 'Códigos de Milonga y del Baile' (included 15 Jan 2019): customary codes covering conduct and the dance itself, e.g. couples 'solo pueden ingresar a la pista de baile por las esquinas y respetando el flujo de parejas que se desplaza en sentido inverso a las agujas del reloj' (argentina.gob.ar)",
"untango":"UNESCO, Decision 4.COM 13.01 (2009): tango 'is practised in the traditional dance halls of Buenos Aires and Montevideo, spreading the spirit of its community across the globe even as it adapts to new environments and changing times' (ich.unesco.org)",
"unbach":"UNESCO, Decision 14.COM 10.b.10 (2019): 'The Dominican people consider the music and dance of Bachata as a vernacular cultural manifestation, omnipresent in community celebrations and social gatherings' (ich.unesco.org)",
"unrumba":"UNESCO, Congolese rumba (inscribed 2021, 16.COM): 'Generally danced by a male-female couple, it is a multicultural form of expression originating from an ancient dance called nkumba' (ich.unesco.org)",
"unsemba":"UNESCO, Semba (inscribed 2026, 21.COM): 'Semba is an urban musical genre and dance that evolved from masemba, a syncopated rhythm and traditional partner dance' (ich.unesco.org) [Revision: inscribed 2026]",
"digikiz":"DigiPress (16 Oct 2026): Angola's Minister of Culture discussed preparing 'a candidatura da Kizomba à Lista Representativa do Património Cultural Imaterial da Humanidade da UNESCO'; the process is described as 'com o objectivo de valorizar e salvaguardar a Kizomba como expressão da identidade cultural angolana' (press.digi.ao) [Revision: candidacy in preparation]",
"fmf":"Frankie Manning Foundation, vision: 'The Black history, culture, and values of Lindy Hop and related authentic jazz dances will be preserved and shared. Lindy Hop will be danced all over the world to live big band music'; programmes include 'Supporting programs for youth, Black dancers' (frankiemanningfoundation.org)",
"fmfhsds":"Frankie Manning Foundation: 'housed as a fiscally sponsored project within the Houston Swing Dance Society, a 501(c)(3) non-profit public charity' (frankiemanningfoundation.org)",
"herroots":"Herräng Dance Camp Code of Conduct: 'We honour the African American origins of jazz dance, credit its creators, and respect its history and living culture' (herrang.com)",
"herrno":"Herräng Dance Camp Code of Conduct: 'Everyone chooses if, when, how, and with whom they dance. A \u201cno\u201d is always okay'; 'We ask about close embrace, dips, lifts, or big moves' (herrang.com)",
"herrhealth":"Herräng Dance Camp Code of Conduct: 'We don\u2019t dance when sick or injured'; 'We notice fatigue, pain, or discomfort, and we adapt, pause, or stop when needed' (herrang.com)",
"herrtalk":"Herräng Dance Camp Code of Conduct: 'We address things directly and kindly, stick to facts, and avoid rumors'; terms: the camp 'reserves the right to refuse admittance or request departure… to any individual… who fails to comply' with the Code (herrang.com)",
"bfhask":"Black Forest Hop dance-floor etiquette: 'Ask everyone to dance'; 'Don\u2019t assume dance roles'; 'Just ask: \u201cWould you like to lead or follow?\u201d' (blackforesthop.com)",
"bfhno":"Black Forest Hop: 'Say yes': 'There is nothing better than an enthusiastic yes'; 'Say no (thank you)': 'This is your right, and it requires no explanation or apology' (blackforesthop.com)",
"bfhair":"Black Forest Hop: 'No aerials on the social floor… no airsteps, dips, lifts or drops. Keep these for jam circles and competitions \u2013 and only with your partner\u2019s verbal consent' (blackforesthop.com)",
"bfhteach":"Black Forest Hop: 'No unsolicited advice': 'Leave teaching off the social floor entirely. If someone wants your input, they will ask for it' (blackforesthop.com)",
"dunfeed":"Dunedin Swing Festival code of conduct: 'Never offer unsolicited feedback on your partner\u2019s dancing, unless something is hurting you, or is dangerous'; 'Only dance close if you\u2019re both comfortable doing so, and not everyone wants to be dipped' (dunedinswingfestival.co.nz)",
"dunrole":"Dunedin Swing Festival: 'Don\u2019t assume that someone is a leader or follower \u2013 anyone can dance either role, so take the time to ask your dance partner what their preference is' (dunedinswingfestival.co.nz)",
"cdsslang":"Country Dance & Song Society: 'Non-gendered approaches to teaching and calling\u2014including positional calling and non-gendered role terms\u2014are established branches of the living traditions we love'; 'CDSS Affiliates make their own decisions about terminology at their events' (cdss.org)",
"cdsstool":"CDSS Community Culture and Safety Toolkit, Part 6 (2024): 'CDSS is not recommending any specific resolution'; one view it records: 'Gendered roles are easier for everyone\u2014new and experienced dancers'; by spring 2024 'Larks and Robins' 'seems to be the most consistent choice' (cdss.org)",
"cdssone":"CDSS Toolkit, Part 6: 'Most callers encourage beginners to pick one role and stick with it, until things become more automatic' (cdss.org)",
"cdsscoc":"CDSS Toolkit, Part 2 (2024): a code of conduct is 'the set of absolute requirements… which are grounds for immediate strong response, including banning'; for courtesy and etiquette 'education, training, awareness, and support are the recommended first steps, and banning someone… would only be a final resort' (cdss.org)",
"cdssproc":"CDSS Toolkit, Part 4, Complaint Procedures: covers 'Whom to complain to', 'Confidentiality', 'Due process', 'Levels of severity' and 'Pathways for improvement and pathways for ultimate removal' (cdss.org)",
"safesport":"U.S. Center for SafeSport: the SafeSport Code 'applies to all individuals who participate in sport within the Olympic and Paralympic Movements' and 'provides the rules and procedures for the investigation and resolution of reported incidents'; NGB members with regular contact with minors 'are required to renew their training every 365 days' (uscenterforsafesport.org)",
"usopc":"USOPC affiliate list: USA Dance is listed among 'Recognized Sport Organizations' for DanceSport (usopc.org)",
"nysf":"New Year\u2019s Swing Fling registration: 'Role-balanced Couple and solo Leader registrations will automatically be accepted. Follower registrations without a leader will be placed on a waitlist'; 'We do not permit a change a role to secure a ticket' (nysf.uk) [Revision: 2026 event]",
"dcratio":"DanceCloud organiser docs: a target ratio 'determines the maximum acceptable balance between leads and follows at the activity' (docs.dancecloud.com)",
"dcl":"Dancing Classrooms: 'launched in 1994 by world-renowned ballroom dancer Pierre Dulaine'; 'This program is about more than dance, it is about teaching children to take a bow' (Dulaine and Marceau, dancingclassrooms.org)",
}
# Added 2026-12-02 after the freeze (owner decision, give/receive topics): one new fetched text.
W["ithaca"]="'Lifts - Dips - Aerials: Kurt's Guidelines & Risk Categories' (page title; Ithaca Swing Dance Club site, by Kurt Lichtmann): 'Work with a practice-partner.'; beyond a few simple dips, 'partners MUST inform each other what move is coming up! AND to verify agreement!'; of throws, 'Follower assumes sole responsibility for landing safely. Not abortable (once airborne).'; 'Leaders should maintain a protective (rather than a cavalier) attitude towards the follower at all times during these moves' (ithacadance.com; one dancer's guideline, not a rule)"
