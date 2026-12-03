SKIN = dict(short="matter", skin="mattercapades-inventory", prefix="xma", name="Mattercapades — interests",
 domain="applied physics, materials and quantum technology as something you build, try, follow and visit",
 about="The interest layer of Mattercapades. The stance map asks what you think about applied-physics strategy, quantum hardware, energy and materials. This layer asks what you enjoy doing with them: building electronics, trying quantum computers online, home energy projects, materials and fabrication, following the news, and visiting labs and shows. Rate each from strong aversion to strong enthusiasm.",
 noun="applied physics and technology", things="applied physics and technology activities",
 categories=[
 ("Electronics and building", "Hardware on your own bench.", "A kit that works first time.", [
  ("Electronics kits and microcontrollers", "How much do you enjoy building with microcontrollers such as Arduino or Raspberry Pi?", "Arduino boards and the Raspberry Pi are widely used by hobbyists and schools."),
  ("Amateur radio", "How much do you enjoy amateur radio?", "Amateur radio operators are licensed by national regulators, and clubs such as the ARRL in the US support them."),
  ("Repairing devices", "How much do you enjoy repairing electronics and devices?", "Repair Cafés, begun in Amsterdam in 2009, and iFixit's repair guides help people fix their own devices."),
 ]),
 ("Quantum, hands on", "Quantum technology you can try.", "A tutorial with real hardware at the end.", [
  ("Programming real quantum computers", "How much do you enjoy running programs on real quantum computers through the cloud?", "IBM has offered public cloud access to quantum processors since 2016."),
  ("Quantum games and simulators", "How much do you enjoy quantum games and simulators?", "Examples include the browser simulator Quirk and Quantum Moves, a citizen-science game from Aarhus University."),
  ("Quantum courses", "How much do you enjoy online courses on quantum computing?", "Open materials include the Qiskit textbook and university courses on platforms such as edX."),
 ]),
 ("Energy at home", "Energy you can see on your own meter.", "Numbers from your own house.", [
  ("Home solar and batteries", "How much do you enjoy planning or monitoring home solar panels and batteries?", "Rooftop solar owners often track generation with inverter apps and community tools such as PVOutput."),
  ("Energy monitoring", "How much do you enjoy measuring and cutting your home energy use?", "Smart meters and open projects such as OpenEnergyMonitor let households log their energy use."),
  ("Electric vehicles and e-bikes", "How much do you enjoy electric vehicles and e-bikes as technology?", "EV and e-bike owner communities share data on range, charging and batteries."),
 ]),
 ("Materials and fabrication", "Making things from stuff.", "Access to a machine and a mentor.", [
  ("3D printing", "How much do you enjoy 3D printing?", "Desktop 3D printing grew after the RepRap project, started at the University of Bath in 2005."),
  ("Makerspaces", "How much do you enjoy working in a makerspace or fab lab?", "The Fab Lab network began at MIT's Center for Bits and Atoms in the early 2000s."),
  ("Metalwork and casting", "How much do you enjoy metalwork, forging or casting?", "Hobby metalwork, blacksmithing and casting are taught in community workshops and colleges."),
 ]),
 ("Following the field", "Keeping up with new technology.", "A source you trust.", [
  ("Technology news", "How much do you enjoy following news on chips, batteries and quantum hardware?", "Outlets such as IEEE Spectrum and Physics World cover applied physics and engineering."),
  ("Engineering explainer videos", "How much do you enjoy engineering and materials explainer videos?", "Channels such as Applied Science, by Ben Krasnow, and Practical Engineering explain technology on video."),
  ("Lab and company talks", "How much do you enjoy talks from labs and companies about their technology?", "National labs and companies publish talks and lab tours online, for example CERN's and NIST's public channels."),
 ]),
 ("Places and events", "Where technology is shown.", "A visit nearby.", [
  ("Science and technology museums", "How much do you enjoy science and technology museums?", "Museums such as the Deutsches Museum in Munich and the Science Museum in London show technology collections."),
  ("Lab open days", "How much do you enjoy lab open days, such as at CERN or national laboratories?", "CERN and many national laboratories hold public open days and run guided visits."),
  ("Maker Faires and trade shows", "How much do you enjoy Maker Faires and technology shows?", "Maker Faire began in 2006 in San Mateo, California, and the CES trade show is held each year in Las Vegas."),
 ]),
 ],
 archetypes=[
  ("The Tinkerer", "Solder smoke is a happy smell.", "If it has a circuit, I can fix it.", {0:60,1:15,2:20,3:35,4:20,5:20}, ["Electronics kits and microcontrollers","Repairing devices"], ["Lab and company talks"]),
  ("The Quantum Curious", "Wants to run a real qubit.", "My first Bell state ran on a real chip.", {0:20,1:60,2:-5,3:5,4:35,5:20}, ["Programming real quantum computers","Quantum courses"], ["Metalwork and casting"]),
  ("The Home Energy Optimiser", "Watches the meter like a stock price.", "The battery paid for itself this month.", {0:20,1:-10,2:60,3:10,4:25,5:5}, ["Home solar and batteries","Energy monitoring"], ["Quantum games and simulators"]),
  ("The Fabricator", "Prints, cuts and casts.", "The makerspace knows me by name.", {0:30,1:-5,2:10,3:60,4:15,5:30}, ["3D printing","Makerspaces","Metalwork and casting"], ["Technology news"]),
  ("The Tech Spectator", "Loves technology at one remove.", "Show me the lab tour.", {0:-10,1:20,2:10,3:-5,4:60,5:50}, ["Engineering explainer videos","Lab open days"], ["Amateur radio"]),
 ])
