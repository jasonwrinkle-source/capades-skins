SKIN = dict(short="fores", skin="forescapades-inventory", prefix="xfo", name="Forescapades — interests",
 domain="the Abrahamic faiths as practice and interest: worship, study, music, community, places and conversation",
 about="The interest layer of Forescapades. The stance map asks what you hold about God, scripture, authority and salvation. This layer asks what you enjoy or value taking part in, whether you belong to a faith or are curious about one: worship, study, music and art, community life, pilgrimage and sacred places, and conversation across traditions. Rate each from strong aversion to strong enthusiasm. A high rating does not imply belief, and a low one does not imply rejection.",
 noun="the Abrahamic faiths", things="faith-related activities",
 categories=[
 ("Worship and prayer", "Taking part in worship.", "A welcoming service at a time that works.", [
  ("Congregational worship", "How much do you enjoy attending congregational worship, such as a church service, synagogue service or Friday prayers?", "Weekly congregational worship is central in many communities: Sunday services in Christianity, Shabbat services in Judaism and Jumu'ah prayers in Islam."),
  ("Personal prayer", "How much do you value a habit of personal prayer?", "Each tradition has fixed personal prayers, such as the Shema, the Lord's Prayer and the five daily salat."),
  ("Festivals and holy days", "How much do you enjoy religious festivals and holy days?", "Major festivals include Passover, Easter, Christmas, Ramadan with Eid al-Fitr, and Eid al-Adha."),
 ]),
 ("Study", "Reading and learning.", "A teacher or group at your level.", [
  ("Scripture study groups", "How much do you enjoy studying scripture in a group, such as a Bible study, Torah study or Qur'an circle?", "Group study is an established practice: Bible study groups, chavruta and Torah study, and Qur'an study circles (halaqa)."),
  ("Commentary and theology reading", "How much do you enjoy reading commentary and theology?", "Each tradition has major commentators, such as Rashi on the Torah, Augustine and Aquinas in Christianity, and al-Tabari on the Qur'an."),
  ("Learning a sacred language", "How much do you enjoy learning a sacred language, such as Biblical Hebrew, Koine Greek or Classical Arabic?", "These languages are taught in seminaries, yeshivas, madrasas and university departments."),
 ]),
 ("Music and art", "Faith in sound and image.", "A concert or a museum room.", [
  ("Sacred music", "How much do you enjoy sacred music, such as choral works, gospel, cantorial music or Qur'an recitation?", "Examples include Bach's Mass in B minor, gospel choirs, hazzanut and tajwid recitation."),
  ("Religious art and calligraphy", "How much do you enjoy religious art and calligraphy?", "Examples include Christian icons, illuminated Hebrew manuscripts and Islamic calligraphy, shown in collections such as the British Museum's."),
  ("Sacred architecture", "How much do you enjoy visiting churches, synagogues and mosques for their architecture?", "Examples include Hagia Sophia in Istanbul and the Great Mosque of Córdoba."),
 ]),
 ("Community life", "Faith with other people.", "A group that needs a hand.", [
  ("Shared meals", "How much do you enjoy shared religious meals, such as a Shabbat dinner, an iftar or a church supper?", "Shared meals mark many traditions' calendars, including Shabbat dinners, iftars during Ramadan and church potlucks."),
  ("Faith-based volunteering", "How much do you enjoy volunteering through a religious group?", "Faith groups run food banks, shelters and relief agencies, such as Catholic Charities, Islamic Relief and Jewish community federations."),
  ("Youth and fellowship groups", "How much do you enjoy fellowship and youth groups?", "Congregations commonly host youth groups, study fellowships and social clubs."),
 ]),
 ("Places and pilgrimage", "Journeys to sacred places.", "A route and a reason.", [
  ("Pilgrimage", "How much do you value going on a pilgrimage, such as the Hajj, the Camino de Santiago or a visit to Jerusalem?", "The Hajj to Mecca is a pillar of Islam, and Christian pilgrims walk routes such as the Camino de Santiago."),
  ("Holy Land travel", "How much do you enjoy travelling to biblical and historic religious sites?", "Jerusalem holds sites sacred to all three faiths, including the Western Wall, the Church of the Holy Sepulchre and the al-Aqsa Mosque."),
  ("Retreats", "How much do you enjoy religious retreats?", "Retreat houses and monasteries host retreats, for example the Ignatian Spiritual Exercises."),
 ]),
 ("Conversation and history", "Talking and learning about faith.", "A respectful room.", [
  ("Interfaith dialogue", "How much do you enjoy interfaith events and conversation?", "Organisations such as the Parliament of the World's Religions, first held in Chicago in 1893, host interfaith gatherings."),
  ("History of religion", "How much do you enjoy the history of the Abrahamic faiths?", "Popular histories include Karen Armstrong's A History of God."),
  ("Religion podcasts and talks", "How much do you enjoy podcasts and talks about religion?", "Podcasts and lecture series on religion are produced by universities, faith organisations and independent hosts."),
 ]),
 ],
 note="Neutral framing: topics name practices from Judaism, Christianity and Islam side by side and ask how much the user enjoys or values taking part. They do not ask which is true or right. People outside the faiths can rate them as interests, so a rating says nothing about belief.",
 archetypes=[
  ("The Regular Worshipper", "Rarely misses the weekly gathering.", "My week is shaped around it.", {0:60,1:25,2:30,3:40,4:20,5:5}, ["Congregational worship","Personal prayer","Festivals and holy days"], ["Religion podcasts and talks"]),
  ("The Scholar", "Studies the texts closely.", "Give me the commentary and the original language.", {0:20,1:60,2:20,3:5,4:15,5:35}, ["Scripture study groups","Learning a sacred language"], ["Youth and fellowship groups"]),
  ("The Culture Lover", "Drawn by music, art and buildings.", "Choral evensong and a cathedral roof.", {0:-5,1:5,2:60,3:10,4:30,5:30}, ["Sacred music","Sacred architecture"], ["Personal prayer"]),
  ("The Community Helper", "Faith shows up as service.", "Iftar for the neighbourhood is the best night of the year.", {0:30,1:5,2:10,3:60,4:5,5:25}, ["Faith-based volunteering","Shared meals"], ["Learning a sacred language"]),
  ("The Curious Traveller", "Interested from outside or the edges.", "I want to see where it all happened.", {0:-20,1:-5,2:30,3:0,4:60,5:50}, ["Holy Land travel","Interfaith dialogue","History of religion"], ["Congregational worship"]),
 ])
