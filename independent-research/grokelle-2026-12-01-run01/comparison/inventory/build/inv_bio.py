SKIN = dict(short="bio", skin="biocapades-inventory", prefix="xbi", name="Biocapades — interests",
 domain="living things as something you watch, grow, study and visit",
 about="The interest layer of Biocapades. The stance map asks what you think about evolution, genes and the governance of the life sciences; this layer asks what you enjoy doing with living things: watching wildlife, growing and keeping, contributing to citizen science, reading, looking down a microscope, and visiting gardens, zoos and museums. Rate each from strong aversion to strong enthusiasm.",
 noun="biology and living things", things="nature and biology activities",
 categories=[
 ("Watching wildlife", "Looking at living things where they live.", "A local spot, a good field guide or a companion who knows names.", [
  ("Birdwatching", "How much do you enjoy birdwatching?", "Birdwatching has organised communities and tools such as the Cornell Lab of Ornithology's eBird and Merlin apps."),
  ("Insects and small creatures", "How much do you enjoy looking for insects, spiders and other small animals?", "Many naturalists record invertebrates through apps such as iNaturalist."),
  ("Rock pools and the shore", "How much do you enjoy exploring rock pools and the seashore?", "Rock-pooling and shore walks are popular naturalist activities, often run by local wildlife groups."),
  ("Wildflowers and trees", "How much do you enjoy identifying wildflowers and trees?", "Botanising with field guides and plant-identification apps is a long-standing naturalist practice."),
 ]),
 ("Growing and keeping", "Living things at home.", "Space, time and a first success.", [
  ("Gardening", "How much do you enjoy gardening?", "Gardening is a widespread hobby with its own societies, such as the Royal Horticultural Society in the UK."),
  ("Houseplants", "How much do you enjoy keeping houseplants?", "Houseplant keeping has a large community of growers and specialist nurseries."),
  ("Aquariums and terrariums", "How much do you enjoy keeping an aquarium or terrarium?", "Fishkeeping and terrarium-keeping are established hobbies with clubs and care guides."),
  ("Fermenting", "How much do you enjoy fermenting foods, such as sourdough, yoghurt or kombucha?", "Home fermentation relies on living microbial cultures, such as a sourdough starter."),
 ]),
 ("Citizen science", "Helping research as a volunteer.", "A project that shows what your contribution did.", [
  ("Recording observations", "How much do you enjoy logging wildlife sightings for science, for example on iNaturalist?", "iNaturalist, run by the California Academy of Sciences and the National Geographic Society, shares research-grade observations with biodiversity databases."),
  ("Bird counts", "How much do you enjoy taking part in organised bird counts?", "Events such as the Audubon Christmas Bird Count and eBird checklists feed long-running records."),
  ("Puzzle games for science", "How much do you enjoy science puzzle games such as Foldit?", "Foldit, from the University of Washington, lets players solve protein-folding puzzles."),
  ("BioBlitz events", "How much do you enjoy BioBlitz events, recording as many species as possible in one place and time?", "BioBlitz events are organised by parks, museums and naturalist groups."),
 ]),
 ("Reading and watching", "Biology as story and explanation.", "A recommendation that matches your level.", [
  ("Nature documentaries", "How much do you enjoy nature documentaries?", "Series such as the BBC's Planet Earth, presented by David Attenborough, are widely watched."),
  ("Books on evolution", "How much do you enjoy books on evolution?", "Popular evolution books range from Darwin's On the Origin of Species to Richard Dawkins's The Selfish Gene and Stephen Jay Gould's essays."),
  ("Books on the body and microbes", "How much do you enjoy books about the body, health and the microbial world?", "Examples include Ed Yong's I Contain Multitudes on the microbiome."),
  ("Genetics news", "How much do you enjoy following news about genetics and gene editing?", "CRISPR genome editing, recognised by the 2020 Nobel Prize in Chemistry, is a steady source of news."),
 ]),
 ("Hands-on lab", "Biology at the bench.", "Access to equipment and a guide.", [
  ("Microscopy at home", "How much do you enjoy looking at things under a microscope?", "Low-cost microscopes such as the Foldscope, a folded-paper microscope developed at Stanford, are made for amateur use."),
  ("Community biology labs", "How much do you enjoy working in a community or DIY biology lab?", "Community labs such as Genspace in New York offer classes to the public."),
  ("Anatomy and dissection classes", "How much do you enjoy anatomy or dissection classes?", "Anatomy and dissection are taught in schools, universities and some public workshops."),
  ("Exploring your own DNA results", "How much do you enjoy exploring consumer genetic-test results?", "Consumer genetic testing for ancestry and traits is sold directly to the public."),
 ]),
 ("Places", "Where living things are shown.", "A visit nearby.", [
  ("Natural history museums", "How much do you enjoy natural history museums?", "Large natural history museums, such as London's Natural History Museum and the Smithsonian's in Washington, are among the most visited museums."),
  ("Zoos and aquariums", "How much do you enjoy visiting zoos and public aquariums?", "Accredited zoos and aquariums combine public display with breeding and research programmes."),
  ("Botanic gardens", "How much do you enjoy botanic gardens?", "Botanic gardens such as the Royal Botanic Gardens, Kew, hold living collections open to visitors."),
  ("Nature reserves and parks", "How much do you enjoy visiting nature reserves and national parks?", "National parks and reserves are designated to protect habitats and are open to visitors."),
 ])],
 archetypes=[
  ("The Birder", "Up at dawn with binoculars; keeps lists.", "I know what's singing before I see it.", {0:55,1:10,2:45,3:25,4:-10,5:30}, ["Birdwatching","Bird counts"], ["Anatomy and dissection classes"]),
  ("The Grower", "Happiest with soil on their hands.", "My sourdough starter has a name.", {0:20,1:60,2:5,3:20,4:5,5:35}, ["Gardening","Fermenting","Botanic gardens"], ["Puzzle games for science"]),
  ("The Documentary Watcher", "Loves nature on screen and in books.", "Attenborough's voice is my bedtime story.", {0:10,1:-5,2:-10,3:60,4:-15,5:30}, ["Nature documentaries","Books on evolution"], ["Community biology labs"]),
  ("The Bench Tinkerer", "Wants to see cells and run experiments.", "Hand me a slide and a stain.", {0:-5,1:10,2:20,3:30,4:60,5:10}, ["Microscopy at home","Community biology labs","Genetics news"], ["Rock pools and the shore"]),
  ("The Citizen Scientist", "Logs everything and likes knowing it counts.", "Every sighting is a data point.", {0:45,1:0,2:60,3:15,4:10,5:20}, ["Recording observations","BioBlitz events"], ["Exploring your own DNA results"]),
  ("The Day Visitor", "Enjoys biology as an outing.", "Zoo in the morning, museum after lunch.", {0:20,1:5,2:-20,3:25,4:-20,5:60}, ["Zoos and aquariums","Natural history museums"], ["Aquariums and terrariums"]),
 ])
