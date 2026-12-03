SKIN = dict(short="theori", skin="theoricapades-inventory", prefix="xth", name="Theoricapades — interests",
 domain="pure mathematics as something you solve, read, watch, make and share",
 about="The interest layer of Theoricapades. The stance map asks what you think mathematics is and how it should be done. This layer asks what you enjoy doing with mathematics: puzzles and competitions, reading and videos, proof assistants and computation, mathematical art, and clubs and events. Rate each from strong aversion to strong enthusiasm.",
 noun="mathematics", things="mathematics activities",
 categories=[
 ("Puzzles and problems", "Mathematics as a challenge.", "A problem just past your level.", [
  ("Logic and number puzzles", "How much do you enjoy logic and number puzzles such as sudoku and KenKen?", "Sudoku and KenKen are logic puzzles, and puzzle columns such as Martin Gardner's Mathematical Games in Scientific American popularised recreational mathematics."),
  ("Competition problems", "How much do you enjoy olympiad-style competition problems?", "The International Mathematical Olympiad has been held since 1959, and the Art of Problem Solving community trains for it."),
  ("Programming challenges", "How much do you enjoy mathematical programming challenges such as Project Euler?", "Project Euler has posed mathematical problems meant to be solved with short programs since 2001."),
 ]),
 ("Reading", "Mathematics on the page.", "A book at the right depth.", [
  ("Popular mathematics books", "How much do you enjoy popular mathematics books?", "Examples include G. H. Hardy's A Mathematician's Apology and Simon Singh's Fermat's Last Theorem."),
  ("Textbooks for self-study", "How much do you enjoy working through mathematics textbooks on your own?", "Many self-learners use free texts and course materials such as MIT OpenCourseWare."),
  ("History of mathematics", "How much do you enjoy the history of mathematics and mathematicians?", "The MacTutor History of Mathematics archive at the University of St Andrews holds biographies of mathematicians."),
 ]),
 ("Watching and listening", "Mathematics on screen.", "A video that makes it click.", [
  ("Visual explanation videos", "How much do you enjoy visual mathematics videos such as 3Blue1Brown?", "3Blue1Brown, by Grant Sanderson, explains mathematics with animation."),
  ("Mathematician interviews", "How much do you enjoy interviews and talks with mathematicians, such as Numberphile?", "Numberphile, produced by Brady Haran, features mathematicians explaining topics on camera."),
  ("Lecture recordings", "How much do you enjoy recorded university mathematics lectures?", "Universities publish lecture series online, for example through MIT OpenCourseWare and the Institute for Advanced Study's video archive."),
 ]),
 ("Tools and computation", "Mathematics with a machine.", "A tool that checks your work.", [
  ("Proof assistants", "How much do you enjoy formalising proofs in a proof assistant such as Lean?", "Lean's mathematics library, mathlib, is a community-built library of formalised mathematics."),
  ("Computer algebra and notebooks", "How much do you enjoy exploring mathematics with computer algebra or notebooks?", "Tools include SageMath, Mathematica and Jupyter notebooks."),
  ("Graphing and geometry software", "How much do you enjoy playing with graphing and geometry software?", "GeoGebra and Desmos are free graphing and geometry tools widely used in teaching."),
 ]),
 ("Art and making", "Mathematics you can see or hold.", "A pattern you can make yourself.", [
  ("Origami and folding", "How much do you enjoy mathematical origami and paper folding?", "Robert J. Lang and others have used mathematics to design origami, and fold-and-cut problems are studied in computational geometry."),
  ("Mathematical knitting and crochet", "How much do you enjoy mathematical knitting or crochet, such as hyperbolic crochet?", "Daina Taimina's crocheted models of the hyperbolic plane, first made in 1997, are a known example."),
  ("Tilings and patterns", "How much do you enjoy tilings, tessellations and geometric patterns?", "M. C. Escher's tessellations and the 2023 discovery of the aperiodic hat tile are well-known examples."),
 ]),
 ("Clubs and events", "Mathematics with other people.", "A friendly room to join.", [
  ("Maths circles", "How much do you enjoy maths circles and problem-solving groups?", "Math circles, with roots in Eastern Europe, meet in many cities to work on problems together."),
  ("Pi Day and public events", "How much do you enjoy public mathematics events such as Pi Day?", "Pi Day on 14 March is marked by schools and museums."),
  ("Mathematics museums", "How much do you enjoy mathematics museums and exhibitions?", "The National Museum of Mathematics (MoMath) in New York opened in 2012."),
 ]),
 ],
 archetypes=[
  ("The Puzzler", "Can't leave a problem unsolved.", "One more puzzle, then sleep.", {0:60,1:10,2:20,3:15,4:10,5:25}, ["Logic and number puzzles","Competition problems"], ["Lecture recordings"]),
  ("The Self-Studier", "Works through books with a pencil.", "Chapter four, exercise twelve.", {0:20,1:60,2:30,3:25,4:-10,5:0}, ["Textbooks for self-study","Lecture recordings"], ["Pi Day and public events"]),
  ("The Video Learner", "Learns by watching it animated.", "Grant Sanderson made it click.", {0:15,1:20,2:60,3:10,4:20,5:20}, ["Visual explanation videos","Mathematician interviews"], ["Proof assistants"]),
  ("The Formaliser", "Wants the computer to check it.", "If Lean accepts it, I'm done.", {0:25,1:20,2:5,3:60,4:-15,5:-5}, ["Proof assistants","Computer algebra and notebooks","Programming challenges"], ["Mathematical knitting and crochet"]),
  ("The Pattern Maker", "Sees mathematics in craft and art.", "Hyperbolic crochet is my love language.", {0:5,1:10,2:25,3:10,4:60,5:35}, ["Mathematical knitting and crochet","Tilings and patterns","Origami and folding"], ["Competition problems"]),
 ])
