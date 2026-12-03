# Fast: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, Open Library then Crossref for books; produced 2026-12-02 by fast-work/verifyfast.py). W = official, religious,
# company and news texts fetched directly 2026-12-02 and quoted in their own words. Company claims are labelled as claims.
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
        y=r["year"]; ven=html.unescape(r.get("venue") or ""); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)
W={
"fdacgm":"FDA news release, 5 March 2024: the Dexcom Stelo is 'the first over-the-counter (OTC) continuous glucose monitor', intended also for 'those without diabetes who want to better understand how diet and exercise may impact blood sugar levels'; 'Users should not make medical decisions based on the device's output without talking to their healthcare provider' (fda.gov). Regulator statement; the device is a company product",
"q2_184":"Qur'an 2:184: 'whoever of you is ill or on a journey, then ˹let them fast˺ an equal number of days ˹after Ramaḍân˺. For those who can only fast with extreme difficulty, compensation can be made by feeding a needy person ˹for every day not fasted˺' (Khattab, quran.com)",
"q2_185":"Qur'an 2:185: 'Allah intends ease for you, not hardship' (Khattab, quran.com)",
"q2_187":"Qur'an 2:187: '˹You may˺ eat and drink until you see the light of dawn breaking the darkness of night, then complete the fast until nightfall' (Khattab, quran.com)",
"ad2356":"Sunan Abi Dawud 2356: the Prophet 'used to break his fast before praying with some fresh dates; but if there were no fresh dates, he had a few dry dates, and if there were no dry dates, he took some mouthfuls of water' (sunnah.com)",
"bk1957":"Sahih al-Bukhari 1957: 'The people will remain on the right path as long as they hasten the breaking of the fast' (sunnah.com)",
"lev2327":"Leviticus 23:27: 'the tenth day of this seventh month is the Day of Atonement. It shall be a sacred occasion for you: you shall practice self-denial' (JPS gender-sensitive edition, Sefaria)",
"yoma85":"Mishnah Yoma 8:5: of a pregnant woman who smelled food, 'one feeds her until she recovers'; 'If a person is ill and requires food due to potential danger, one feeds him according to the advice of medical experts' (Sefaria)",
"sa618":"Shulchan Arukh, Orach Chayim 618:1: 'A sick person who needs to eat, if there is an expert doctor there, even if he is a non-Jew…' may be fed on his advice (Sefaria)",
"can1250":"Code of Canon Law, can. 1250: 'The penitential days and times in the universal Church are every Friday of the whole year and the season of Lent' (vatican.va)",
"can1251":"Code of Canon Law, can. 1251: 'Abstinence and fasting are to be observed on Ash Wednesday and Good Friday' (vatican.va)",
"can1252":"Code of Canon Law, can. 1252: 'The law of fasting binds those who have attained their majority, until the beginning of their sixtieth year' (vatican.va)",
"can919":"Code of Canon Law, can. 919 §1: 'A person who is to receive the Most Holy Eucharist is to abstain for at least one hour before holy communion from any food and drink, except for only water and medicine' (vatican.va)",
"goarch":"Greek Orthodox Archdiocese of America (Fr Stavros Akrotirianakis, 'And When You Fast'): 'It is the Tradition of the church to fast for the entirety of Great Lent and Holy Week'; 'Level nine -- The strict fast - no meat, fish, dairy products, wine or oil during the entirety of Great Lent'; 'If you've never fasted before, I would not recommend doing a strict fast' (goarch.org)",
"matt6":"Matthew 6:16–18: 'when you fast, anoint your head and wash your face, that your fasting may not be seen by men but by your Father who is in secret' (as quoted by goarch.org)",
"malta":"World Medical Association, Declaration of Malta on Hunger Strikers: 'Forced feeding is never ethically acceptable. Even if intended to benefit, feeding accompanied by threats, coercion, force or use of physical restraints is a form of inhuman and degrading treatment' (wma.net)",
"locisr":"Library of Congress Global Legal Monitor (6 Oct 2015): 'On July 29, 2015, the Knesset (Israel's parliament) passed an amendment to the Prisons Ordinance, authorizing, under prescribed circumstances, the provision of medical care to a prisoner on a hunger strike, when that action would be against his/her will' (loc.gov) [Revision: Jerusalem Post, 11 Sep 2016: 'High Court rejects appeal on law to force feed hunger strikers'; no repeal found 2026-12-02]",
"bbcsan":"BBC News (31 Aug 2015): 'India's Supreme Court has suspended an order of the Rajasthan high court banning santhara'; the high court 'had ruled that the voluntary religious practice of santhara was a form of suicide and, therefore, illegal' (bbc.com) [Revision: appeal still pending, no final Supreme Court ruling found 2026-12-02]",
"bladi":"Bladi.net (15 Mar 2025), reporting the Moroccan Public Prosecutor's annual report: 'Eighty-four people were brought before the courts for publicly breaking the fast during the year 2023'; 'Article 222 of the Penal Code strictly regulates this practice' (en.bladi.net) [Revision: latest published year found]",
"bbcpl":"BBC Sport (16 Feb 2026): 'club captains alongside match officials will find a natural pause in the game to allow Muslim players or match officials to break their fast' (bbc.com) [Revision: 2026 season procedure]",
"darhigh":"IDF-DAR 2026 risk calculator (Afandi et al.): 'patients with scores greater than 6 points are considered to be at high risk. For the health care professions, fasting is unsafe, and patients are strongly advised against fasting' (Journal of Diabetes and Endocrine Practice) [Revision: 2026 update]",
"darmod":"IDF-DAR 2026: at moderate risk 'the safety of fasting is uncertain'; 'the religious guidance stipulates that fasting is preferred; however, patients may be excused if health concerns arise' [Revision: 2026 update]",
"darpreg":"IDF-DAR 2026: 'Pregnant women with gestational diabetes or any diabetes are now classified as high risk (6.5 points)' [Revision: 2026 update]",
"aha":"American Heart Association newsroom (18 Mar 2024): '8-hour time-restricted eating linked to a 91% higher risk of cardiovascular death' (a meeting abstract, not a peer-reviewed paper); study limitations listed include 'reliance on self-reported dietary information' (newsroom.heart.org)",
"who":"World Health Organization (1 Dec 2025): 'GLP-1 therapies may be used by adults, but excluding pregnant women, for the long-term treatment of obesity'; the recommendation 'is conditional due to limited data on their long-term efficacy and safety' (who.int) [Revision: Dec 2025 guideline]",
"beatf":"Beat (UK eating-disorder charity), fundraising guidelines: activities it will not accept include 'Fasting.' and 'Weight gain or loss challenges' (beateatingdisorders.org.uk)",
"beatad":"Beat online-advertising survey (2021, n=182): harmful adverts seen included 'Weight Loss Apps (76%) and Intermittent Fasting Adverts (73%)' (beateatingdisorders.org.uk)",
"bda":"British Dietetic Association, detox fact sheet: the 'skin, gut, liver and kidney… continually \u2018detoxify\u2019 your body'; 'There are no pills or specific drinks, patches or lotions that can do a better or magic job' (bda.uk.com)",
"nice":"NICE CG32 (nutrition support in adults): people at risk include those who 'have eaten little or nothing for more than 5 days'; prescriptions must weigh 'risk of refeeding problems' (nice.org.uk)",
"ific":"IFIC 2025 Food & Health Survey (n=3,000, US): among eating patterns followed in the past year, 'calorie counting (15%), intermittent fasting (15%) and clean eating (13%)' (ific.org) [Revision: 2025 survey, published Jan 2026]",
"pew12":"Pew Research Center, 'The World's Muslims: Unity and Diversity' (Aug 2012): 'a median of 93% of Muslims saying they abstain from food and drink during the day' in Ramadan (pewresearch.org, read via search index; direct fetch blocked 2026-12-02)",
"zero":"Company claim — Zero app (zerolongevity.com): 'Zero is the leading fasting and nutrition app designed to help you lose fat, protect muscle, and build healthy habits'; it now offers a 'GLP-1 Mode' [Revision: site read 2026-12-02]",
"prolon":"Company claim — L-Nutra's Prolon (prolonfast.com): 'Shown to reduce biological age score by 2.5 years after three consecutive monthly cycles'; 'The Prolon FMD is the only nutrition program clinically proven to trigger autophagy in humans'; on GLP-1s, 'Prolon can complement them, support a transition off, or stand on its own' [Revision: site read 2026-12-02]",
"buch":"Company claim — Buchinger Wilhelmi (buchinger-wilhelmi.com): 'Your body already knows how to heal. We show you the way'; 'A family led, world-renowned therapeutic fasting clinic' [Revision: site read 2026-12-02]",
}
