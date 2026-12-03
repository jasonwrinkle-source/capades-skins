SKIN = dict(short="chem", skin="chemcapades-inventory", prefix="xch", name="Chemcapades — interests",
 domain="chemistry as something you cook, make, watch, read and visit",
 about="The interest layer of Chemcapades. The stance map asks what you think about the nature of chemistry, its models and its ethics. This layer asks what you enjoy doing with chemistry: in the kitchen, at a hobby bench, in crafts, on screen and in museums. Rate each from strong aversion to strong enthusiasm.",
 noun="chemistry", things="chemistry activities",
 categories=[
 ("Kitchen chemistry", "Chemistry you can eat.", "A recipe that explains the why.", [
  ("Food science cooking", "How much do you enjoy cooking that explains the science behind recipes?", "Harold McGee's On Food and Cooking and J. Kenji López-Alt's The Food Lab explain cooking through chemistry and physics."),
  ("Home brewing", "How much do you enjoy brewing beer, cider or wine at home?", "Home brewing has organised clubs and competitions, such as those run by the American Homebrewers Association."),
  ("Molecular gastronomy", "How much do you enjoy molecular gastronomy, such as spherification and foams?", "The term was coined by Nicholas Kurti and Hervé This in 1988 for the scientific study of cooking."),
 ]),
 ("Hobby bench", "Experiments at home or in a club.", "Safe kit and a clear guide.", [
  ("Chemistry sets and kits", "How much do you enjoy chemistry sets and experiment kits?", "Chemistry sets have been sold for home use since the early twentieth century, for example by A. C. Gilbert in the US."),
  ("Crystal growing", "How much do you enjoy growing crystals?", "Crystal growing from solutions such as alum or copper sulfate is a classic home and classroom project, and the International Year of Crystallography in 2014 ran a crystal-growing competition for schools."),
  ("Amateur chemistry forums", "How much do you enjoy amateur chemistry communities and forums?", "Amateur chemists share procedures and safety advice on forums such as Sciencemadness."),
 ]),
 ("Making and crafts", "Chemistry inside a craft.", "A workshop that shows the reactions.", [
  ("Soap making", "How much do you enjoy making soap?", "Cold-process soap making relies on saponification, the reaction of fats with lye."),
  ("Glazes and ceramics", "How much do you enjoy mixing glazes or firing ceramics?", "Potters formulate glazes from oxides, often with tools such as the Glazy open recipe database."),
  ("Film photography and darkroom", "How much do you enjoy developing film or printing in a darkroom?", "Film developing uses chemical developers and fixers, and community darkrooms keep the practice going."),
 ]),
 ("Reading and watching", "Chemistry as story and explanation.", "A recommendation at the right level.", [
  ("Chemistry videos", "How much do you enjoy chemistry videos, such as Periodic Videos?", "Periodic Videos, made at the University of Nottingham with Martyn Poliakoff, has a video for every element."),
  ("Popular chemistry books", "How much do you enjoy popular chemistry books?", "Examples include Primo Levi's The Periodic Table and Sam Kean's The Disappearing Spoon."),
  ("Chemistry news", "How much do you enjoy following chemistry news and new discoveries?", "Outlets such as Chemistry World (Royal Society of Chemistry) and C&EN (American Chemical Society) report chemistry news."),
 ]),
 ("Puzzles and collecting", "Chemistry as a game or a collection.", "Something to complete.", [
  ("Element collecting", "How much do you enjoy collecting element samples?", "Element collectors assemble periodic-table displays, documented by sites such as Theodore Gray's periodictable.com."),
  ("Mineral collecting", "How much do you enjoy collecting minerals?", "Mineral collecting has clubs and shows, such as the Tucson Gem and Mineral Show."),
  ("Chemistry olympiads and quizzes", "How much do you enjoy chemistry quizzes, olympiads and problem sets?", "The International Chemistry Olympiad has been held for secondary-school students since 1968."),
 ]),
 ("Places and events", "Where chemistry is shown live.", "A visit or a lecture nearby.", [
  ("Science museums", "How much do you enjoy science museums with chemistry exhibits?", "Museums such as the Science History Institute in Philadelphia hold chemistry collections."),
  ("Public lectures and demonstrations", "How much do you enjoy public chemistry lectures and demonstrations?", "The Royal Institution's Christmas Lectures, begun by Michael Faraday in 1825, are broadcast each year."),
  ("Lab open days", "How much do you enjoy lab open days and tours?", "Universities and research labs run open days, often during national science weeks."),
 ]),
 ],
 archetypes=[
  ("The Kitchen Chemist", "Learns chemistry through food.", "Browning is just the Maillard reaction doing its thing.", {0:60,1:10,2:20,3:30,4:-10,5:15}, ["Food science cooking","Home brewing"], ["Chemistry olympiads and quizzes"]),
  ("The Bench Hobbyist", "Wants to mix things and watch them react.", "Safety glasses on, let's go.", {0:10,1:60,2:30,3:25,4:30,5:10}, ["Chemistry sets and kits","Crystal growing","Amateur chemistry forums"], ["Molecular gastronomy"]),
  ("The Maker", "Chemistry is how the craft works.", "My glaze notebook is longer than my diary.", {0:20,1:15,2:60,3:10,4:15,5:5}, ["Soap making","Glazes and ceramics"], ["Chemistry news"]),
  ("The Armchair Chemist", "Reads and watches more than mixes.", "One more Periodic Video before bed.", {0:5,1:-15,2:-10,3:60,4:15,5:35}, ["Chemistry videos","Popular chemistry books"], ["Amateur chemistry forums"]),
  ("The Collector", "Wants the whole table on a shelf.", "Still missing a decent osmium sample.", {0:-10,1:20,2:5,3:30,4:60,5:30}, ["Element collecting","Mineral collecting"], ["Home brewing"]),
 ])
