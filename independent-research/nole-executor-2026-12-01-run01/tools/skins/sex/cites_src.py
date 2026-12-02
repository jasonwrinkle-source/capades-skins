# Sex registry (Nole/Grok Bot run, 2026-12-02). A: (author, year, title, doi); B: (author, year, title)
A={
"lei2020":("Lei",2020,"HPV Vaccination and the Risk of Invasive Cervical Cancer","10.1056/NEJMoa1917338"),
"mccormack2016":("McCormack",2016,"Pre-exposure prophylaxis to prevent the acquisition of HIV-1 infection (PROUD): effectiveness results from the pilot phase of a pragmatic open-label randomised trial","10.1016/S0140-6736(15)00056-2"),
"rodger2019":("Rodger",2019,"Risk of HIV transmission through condomless sex in serodifferent gay couples with the HIV-positive partner taking suppressive antiretroviral therapy (PARTNER): final results of a multicentre, prospective, observational study","10.1016/S0140-6736(19)30418-0"),
"luetkemeyer2023":("Luetkemeyer",2023,"Postexposure Doxycycline to Prevent Bacterial Sexually Transmitted Infections","10.1056/NEJMoa2211934"),
"santelli2017":("Santelli",2017,"Abstinence-Only-Until-Marriage: An Updated Review of U.S. Policies and Programs and Their Impact","10.1016/j.jadohealth.2017.05.031"),
"platt2018":("Platt",2018,"Associations between sex work laws and sex workers' health: A systematic review and meta-analysis of quantitative and qualitative studies","10.1371/journal.pmed.1002680"),
"grubbs2019":("Grubbs",2019,"Pornography Problems Due to Moral Incongruence: An Integrative Model with a Systematic Review and Meta-Analysis","10.1007/s10508-018-1248-x"),
"kraus2018":("Kraus",2018,"Compulsive sexual behaviour disorder in the ICD-11","10.1002/wps.20499"),
"twenge2017":("Twenge",2017,"Declines in Sexual Frequency among American Adults, 1989–2014","10.1007/s10508-017-0953-1"),
"ueda2020":("Ueda",2020,"Trends in Frequency of Sexual Activity and Number of Sexual Partners Among Adults Aged 18 to 44 Years in the US, 2000-2018","10.1001/jamanetworkopen.2020.3833"),
"bogaert2004":("Bogaert",2004,"Asexuality: Prevalence and associated factors in a national probability sample","10.1080/00224490409552235"),
"conley2013":("Conley",2013,"The Fewer the Merrier?: Assessing Stigma Surrounding Consensually Non-monogamous Romantic Relationships","10.1111/j.1530-2415.2012.01286.x"),
}
B={
"perry2022":("Louise Perry",2022,"The Case Against the Sexual Revolution"),
"smith2018":("Molly Smith",2018,"Revolting Prostitutes"),
"srinivasan2021":("Amia Srinivasan",2021,"The Right to Sex"),
"chen2020":("Angela Chen",2020,"Ace"),
"ryan2010":("Christopher Ryan",2010,"Sex at Dawn"),
"bindel2017":("Julie Bindel",2017,"The Pimping of Prostitution"),
}
DISPLAY={"cho2013":"Cho, Dreher & Neumayer","hilton2021":"Hilton & Lundberg","smith2018":"Molly Smith & Juno Mac","ryan2010":"Christopher Ryan & Cacilda Jethá","twenge2017":"Twenge, Sherman & Wells"}
A.update({
"reed2016":("Reed",2016,"Disorders related to sexuality and gender identity in the ICD-11: revising the ICD-10 classification based on current scientific evidence, best clinical practices, and human rights considerations","10.1002/wps.20354"),
"wismeijer2013":("Wismeijer",2013,"Psychological Characteristics of BDSM Practitioners","10.1111/jsm.12192"),
"basson2000":("Basson",2000,"The Female Sexual Response: A Different Model","10.1080/009262300278641"),
"muise2016":("Muise",2016,"Sexual Frequency Predicts Greater Well-Being, But More is Not Always Better","10.1177/1948550615616462"),
"joyal2015":("Joyal",2015,"What Exactly Is an Unusual Sexual Fantasy?","10.1111/jsm.12734"),
"sagarin2009":("Sagarin",2009,"Hormonal Changes and Couple Bonding in Consensual Sadomasochistic Activity","10.1007/s10508-008-9374-5"),
"muehlenhard2016":("Muehlenhard",2016,"The Complexities of Sexual Consent Among College Students: A Conceptual and Empirical Review","10.1080/00224499.2016.1146651"),
})
B.update({
"lehmiller2018":("Justin J. Lehmiller",2018,"Tell Me What You Want"),
"easton1997":("Dossie Easton",1997,"The Ethical Slut"),
"newmahr2011":("Staci Newmahr",2011,"Playing on the Edge"),
"nagoski2015":("Emily Nagoski",2015,"Come As You Are"),
})
DISPLAY.update({"wismeijer2013":"Wismeijer & van Assen","easton1997":"Dossie Easton & Catherine A. Liszt"})

# Positions category additions (Nole fixes 2026-12-02; verified by fixes-work/sexpos/verifyfast.py)
A.update({
"frederick2018":("Frederick",2017,"Differences in Orgasm Frequency Among Gay, Lesbian, Bisexual, and Heterosexual Men and Women in a U.S. National Sample","10.1007/s10508-017-0939-z"),
"hart2003":("Hart",2003,"Sexual behavior among HIV-positive men who have sex with men: What's in a label?","10.1080/00224490309552179"),
"moskowitz2011":("Moskowitz",2011,"The Influence of Physical Body Traits and Masculinity on Anal Sex Roles in Gay and Bisexual Men","10.1007/s10508-011-9754-0"),
"sidorkewicz2014":("Sidorkewicz",2014,"Male Spine Motion During Coitus","10.1097/BRS.0000000000000518"),
"sidorkewicz2014f":("Sidorkewicz",2014,"Documenting female spine motion during coitus with a commentary on the implications for the low back pain patient","10.1007/s00586-014-3626-y"),
"lindau2007":("Lindau",2007,"A Study of Sexuality and Health among Older Adults in the United States","10.1056/NEJMoa067423"),
"wade2005":("Wade",2005,"The Incidental Orgasm: The Presence of Clitoral Knowledge and the Absence of Orgasm for Women","10.1300/J013v42n01_07"),
"kiefer2007":("Kiefer",2007,"Scripting sexual passivity: A gender role perspective","10.1111/j.1475-6811.2007.00154.x"),
"jones2011":("Jones",2011,"Sex in pregnancy","10.1503/cmaj.091580"),
"herbenick2010":("Herbenick",2010,"Sexual Behavior in the United States: Results from a National Probability Sample of Men and Women Ages 14–94","10.1111/j.1743-6109.2010.02012.x"),
})
DISPLAY.update({'moskowitz2011':'Moskowitz & Hart','kiefer2007':'Kiefer & Sanchez','sidorkewicz2014':'Sidorkewicz & McGill','sidorkewicz2014f':'Sidorkewicz & McGill','jones2011':'Jones, Chan & Farine','wade2005':'Wade, Kremer & Brown'})
