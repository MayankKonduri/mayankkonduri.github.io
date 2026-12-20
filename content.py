"""All the text on the website. Edit it here, then run:  python build.py"""

# False: anyone with the link can open the site, but Google and other search engines
# are asked not to list it. Change to True (then run build.py and push) when you want
# the site to show up when people search your name.
SHOW_IN_SEARCH = False

# The Résumé button. True: it opens Mayank-Konduri-Resume.pdf (put that file in this folder first). False: it shows RESUME_NOTE
# in a pop-up instead ({email} becomes your clickable UT email). Run build.py and push after changing.
RESUME_ON = False
RESUME_NOTE = 'Sorry, I pulled down the résumé this week and am making several updates. If critical, please email {email} for the résumé. Thanks!'

GH = 'https://github.com/MayankKonduri'
GH_PROFILE = GH + '?tab=repositories'   # where the GitHub button on the home page goes
LINKEDIN = 'https://www.linkedin.com/in/mayank-konduri/'
ORCID = 'https://orcid.org/0009-0006-6622-0411'
LINKS = [('LinkedIn', LINKEDIN), ('Email', 'mailto:mayank.konduri@utexas.edu')]

BIO = "Hi there, thanks for stopping by! I'm a junior in the Electrical and Computer Engineering Honors program at UT Austin, minoring in robotics. I build hardware and embedded systems, and I use AI to make them smarter and easier to test."
DESC = "Mayank Konduri is an Electrical and Computer Engineering Honors and Robotics Honors student at UT Austin. See his projects, research, experience and résumé."

# address, name, tagline, short text, picture, picture description, when, who,
# page text, [(picture, description, caption)], [(button, link)]
PROJECTS = [
('chip-test-agent', 'Chip Test Agent', 'AI that hunts for chip defects',
 'An AI agent searches 112,500 simulated test results for the cause of failing chips. I measured how its tools limit what it can find.',
 'chip-report.jpg', 'First page of a report the agent wrote', 'Summer 2026', 'Independent project',
 '''<p>Companies that design chips often get only test data back from the factory. When too many chips fail, an engineer has to find the cause by deciding what to look at next: the lot, the wafer, the temperature, the voltage, or the position on the wafer.</p>
<h2>What I built</h2><p>I made an AI agent that does that search. It asks questions of the data, reads the answers and decides what to ask next. I tested it on 112,500 simulated measurements with a hidden defect that only shows up when four conditions happen together.</p>
<h2>What I studied</h2><p>Across 40 runs, I changed only the tools the agent could use. The model, instructions and data stayed the same. With too few tools, the agent missed causes it had no way to see. It also sometimes reported a cause when nothing was wrong, which is why an engineer should check its work. I wrote it up as an 8-page paper.</p>''',
 [], [('Code on GitHub', GH + '/ate-agent-triage'), ('Paper (PDF)', GH + '/ate-agent-triage/blob/main/docs/Mayank_Konduri_AI-Assisted_Root-Cause_Triage.pdf'), ('Agent Report (PDF)', GH + '/ate-agent-triage/blob/main/results/full_defect_4d.pdf')]),
('read-the-room', 'Read the Room', 'A robot that knows when to talk',
 'It watches and listens, then decides if it is polite to start a conversation. 70 people rated it above a rule-based robot on every question.',
 'demo-greet.jpg', 'Mayank Konduri stopping in front of the robot in the lab, inside the green box the robot draws around a person it sees', 'Summer / Fall 2026', 'With Jenna Lee, Arjun Rao, Trisha Darure and Swathi Karthikeyan',
 '''<p>A robot that greets everyone gets annoying fast. Read the Room lets a robot look at the situation first, then choose to greet, answer, wait or stay quiet. We built it in the Living with Robots Lab at Texas Robotics, as part of the Freshman Research Initiative.</p>
<h2>How it works</h2><p>A camera and microphones measure how far away a person is, which way they face, how they move and how loud the room is. That becomes a short text description. Once a second, an AI decision model reads it and picks an action. Nobody wrote social rules for it.</p>
<h2>What we found</h2><p>The model decides in about 131 milliseconds, around seven times faster than the large language model we compared it with. In our study, 70 people watched videos of a robot in seven hallway scenes. Half saw ours, and half saw one that follows fixed rules. Ours scored higher on every question. On whether the robot did the right thing, it averaged 6.1 out of 7, against 4.3.</p><p>The gap came from the tricky scenes, like someone walking past on a phone call. In simple scenes, where both robots made the same choice, ours had no advantage.</p>''',
 [('room-system.jpg', 'Diagram of the system from sensors to decision to speech', 'The whole system, from sensors to speech'),
  ('room-playground.jpg', 'Testing page with scene controls and robot replies', "The page we used to test the robot's decisions"),
  ('demo-walk.jpg', 'A person walking past the robot in the lab without looking at it', 'Walking past without looking: the robot stays quiet'),
  ('room-speed.jpg', 'Bar chart: Jev decides in 131 ms, the large language model in 966 to 1031 ms', 'Jev decides in 131 ms, about 7 times faster than a large language model'),
  ('room-ratings.jpg', 'Chart comparing ratings of the two robots in seven hallway scenes', 'How people rated each robot in seven hallway scenes')],
 [('Code on GitHub', GH + '/read-the-room'), ('Paper (PDF)', 'docs/read-the-room-paper.pdf'), ('Slides (PDF)', GH + '/read-the-room/blob/main/docs/ReadTheRoom_slides.pdf')]),
('excel-with-dell', 'Product Risk Detector', 'Spotting bad products before ratings drop',
 'A dashboard that reads customer reviews and warns a company early. My team of five placed 3rd nationwide in the Excel with Dell program.',
 'dell-dashboard.jpg', 'Dashboard showing a product flagged about two months before people noticed', 'January to May 2026', 'With Daniel Omoregie, Makena Brown, Landon Rodrigues and Sathvik Dantuluri',
 '''<p>Star ratings drop after the damage is done. Our dashboard reads the reviews themselves and spots trouble while there is still time to fix it. I led the technical work on a team of five students from four universities.</p>
<h2>How it works</h2><p>The system measures how negative recent reviews are, how quickly the mood is changing and whether complaints are spiking. It combines those into a risk score for each product, and alerts people when a score gets too high.</p>
<h2>The result</h2><p>We replayed 16 past product problems, and the system flagged 15 of them early, by about 1.6 months on average. We estimated that would protect $5.8 million in revenue for the company in our case study. We presented to Dell executives in April 2026 and placed 3rd nationwide.</p>''',
 [('dell-problem.jpg', 'Slide: customer feedback reaches product teams through slow manual summaries', 'The problem: customer feedback was not analyzed quickly enough'),
  ('dell-signal.jpg', 'Slide: chart of a laptop whose risk score rose before its average rating fell', 'The risk score spiked a month before the issue was found by hand'),
  ('dell-risk.jpg', 'Diagram of how reviews become product risk scores', 'How reviews turn into a risk score'),
  ('dell-chatbot.jpg', 'Slide: the chatbot answering an engineering employee and a marketing employee', 'The chatbot tailors its answer to each team'),
  ('dell-impact.jpg', 'Slide: how much revenue early detection would have protected', 'Estimated result: 15 of 16 problem products flagged early, 1.63 months ahead on average')],
 [('Code on GitHub', GH + '/ExcelwithDell-Team7'), ('Slides (PDF)', 'docs/dell-slides.pdf')]),
('maven', 'MAVEN', 'A hands-free TV remote',
 'It understands your voice and hand gestures, so people who find small buttons hard to press can control a TV. I designed the circuit board, the software and the app. Patent pending.',
 'maven.jpg', 'The finished MAVEN device: a green circuit board on a Raspberry Pi', 'June 2026 to now', 'Founder and builder',
 '''<p>MAVEN stands for Multimodal Ambient Vision-Embedded Navigator. It helps older people and people with limited mobility control a TV without a remote. You can say “volume up” or hold up an open palm, and MAVEN sends the TV the same infrared signal your remote would.</p>
<h2>How it works</h2><p>A camera and a microphone connect to a Raspberry Pi. Small AI models on the Pi turn speech into text and track 21 points on your hand. MAVEN matches what you said or did to a button, then an infrared light sends that button's signal. The AI runs on the device, so your voice and video stay private.</p>
<h2>What I built</h2><p>I started with loose wires on a breadboard, then designed my own circuit board to replace them. I also wrote the software and a phone app that connects to MAVEN and teaches it the buttons from any infrared remote.</p>
<h2>Where it is now</h2><p>MAVEN is patent pending (U.S. Provisional Application No. 64/077,329). It took me to Y Combinator's Startup School 2026, chosen from more than 30,000 applicants, with $25,000 in computing credits. It was also accepted for presentation at the SIAM MDS ’26 conference.</p>''',
 [('maven-steps.jpg', 'Three steps: initial setup, user input and TV control', 'From learning your remote to controlling the TV'),
  ('maven-breadboard.jpg', 'Raspberry Pi and camera wired by hand to a breadboard', 'The first version, wired by hand'),
  ('maven-board.jpg', 'Bare green circuit board labeled MAVEN v2.0', 'The circuit board I designed'),
  ('maven-hand.jpg', 'Open hand with 21 numbered tracking points', 'MAVEN tracks 21 points on a hand'),
  ('maven-app-1.jpg', 'Phone app showing MAVEN found', 'The app finds MAVEN on your Wi-Fi'),
  ('maven-app-2.jpg', 'Phone app listing buttons to learn', 'Teaching it the buttons on a remote'),
  ('yc-ticket.jpg', 'Orange ticket to Y Combinator Startup School 2026', 'My Startup School 2026 ticket')],
 [('Code on GitHub', GH + '/maven'), ('Presentation (PDF)', GH + '/maven/blob/main/docs/MAVEN-Presentation-Summer-2026.pdf')]),
('brain-tumor-simulation', 'Brain Tumor Simulation', "Reading a tumor's speed from one picture",
 'A neural network works out how fast a simulated tumor is spreading. Research with Prof. Andreas Mang at the University of Houston.',
 'tumor.jpg', 'Brain scans leading to a predicted tumor', 'March 2023 to September 2025', 'With Prof. Andreas Mang, SCOPA Lab, University of Houston',
 '''<p>A scan shows what a tumor looks like today, but not how quickly its cells are spreading. I worked on finding that hidden speed with AI, in research funded by the National Science Foundation (CAREER Award #2145845).</p>
<h2>How it works</h2><p>A math model grows thousands of simulated tumors, each with different settings. A neural network sees the finished tumors and learns to work back to the settings that made them. All of the data is simulated. The brain scans above are an illustration from our poster.</p>
<h2>What we found</h2><p>It works very well on clean data and gets harder as the data gets noisier. Building the physics into the training made the answers more accurate, but training took about 43 times longer.</p><p>We made posters of this work for SIAM meetings in 2024 and 2025.</p>''',
 [('poster-tumor.jpg', 'Poster: Model-Constrained Deep Learning for Parameter Estimation in Semi-Linear Parabolic PDEs', 'Our 2025 poster'),
  ('poster-tumor-2024.jpg', 'Poster: DNNs for Parameter Identification in Semi-Linear Parabolic PDEs', 'Our 2024 poster'),
  ('mayank-siam-2024.jpg', 'Mayank Konduri standing beside the 2024 research poster', 'With our poster at the 2024 SIAM meeting at Baylor University')],
 [('Code on GitHub', GH + '/scopa-lab-brain-tumor-simulation'), ('2025 poster (PDF)', GH + '/scopa-lab-brain-tumor-simulation/blob/main/docs/poster-2025.pdf')]),
('neural-network-geometry', 'Geometry of Neural Networks', 'Seeing how AI sorts data',
 'I ran more than 1,000 experiments on how simple neural networks fold and separate data. Research with Dr. Thomas Chen at UT Austin.',
 'relu-data.jpg', 'Four 3D plots of colored data points used in the experiments', 'April 2025 to May 2026', 'With Dr. Thomas Chen and Patrícia Muñoz Ewald, UT Austin Mathematics',
 '''<p>Neural networks are often treated as black boxes. This project looks inside one common kind, called a ReLU network, to see how it pulls different groups of data apart, layer by layer.</p>
<h2>What I did</h2><p>I created test data with known shapes, trained networks on it and drew what happened to the data at every layer. Many of the patterns look like cones. I also built a Python package to make these pictures.</p>
<h2>What we found</h2><p>In more than 1,000 experiments, networks could start 10 to 15 percent away from an ideal setup and still learn to separate the data. That could help cut the computing power needed for training.</p><p>I presented this work at SciML ’25 and CBMS ’25, and was invited to give a lecture at the SIAM AN26 conference. The Oden Institute interviewed me for <a href="https://oden.utexas.edu/news-and-events/news/Annual-Workshop-Brings-Together-Experts-Intersection-of-Scientific-Machine-Learning/">its article on the workshop</a>.</p>''',
 [('poster-relu.jpg', 'Poster: Neural Collapse in ReLU Networks through Cone Geometry', 'Our research poster'),
    ('mayank-sciml-2025.jpg', 'Mayank Konduri standing beside the research poster', 'With our poster at the SciML workshop')], []),
('lupus-biomarkers', 'Lupus Biomarkers', 'Finding proteins that signal kidney disease',
 'Machine learning that picks out a few proteins to tell active lupus kidney disease from inactive lupus. Internship at the University of Houston.',
 'lupus.jpg', 'Charts of test results and the most useful proteins', 'June to December 2024', 'Mohan Lab, University of Houston',
 '''<p>Lupus can attack the kidneys, and doctors need better ways to tell when that is happening. During my internship in the Mohan Lab, I used machine learning to search a set of protein measurements for the most useful ones.</p>
<h2>How it works</h2><p>A method called Lasso regression scores each protein and drops the ones that don't help. A second model then checks how well small groups of proteins sort the patients.</p>
<h2>What I found</h2><p>Three proteins did most of the work: L-selectin, ferritin and TWEAK. The model sorted 10 of 11 test samples correctly, and the group beat any single protein.</p><p>This is an early result from a small study of 43 patient samples. It is research, not a medical test.</p>''',
 [('lupus-overview.jpg', 'Slide listing the three parts of the internship: Lasso regression, BayesiaLab and public database plots', 'What I worked on: Lasso regression, Bayesian networks and public databases'),
  ('lupus-network.jpg', 'Slide: a network of proteins, demographics and clinical measures in lupus patients, with correlation values on each link', 'How proteins, demographics and clinical measures relate in lupus patients, from a Bayesian network'),
  ('lupus-databases.jpg', 'Slide: a grid of plots collected from Humphrey\'s Lab, the Broad Institute and Nephroseq', 'Plots from three public databases showing where lupus proteins appear in the kidney')],
 [('Code on GitHub', GH + '/lupus-biomarkers'), ('Presentation (PDF)', GH + '/lupus-biomarkers/blob/main/docs/MohanLab_Internship_Presentation.pdf')]),
('satellite-signals', 'Satellite Signal Receiver', 'Three songs hidden in one noisy signal',
 'A MATLAB receiver that pulls three separate songs out of one noisy recording, like a phone hearing several satellites at once.',
 'satellite-signals.jpg', 'Graph of three pairs of signals at different frequencies', 'Fall 2026', 'With Luka Vukmirica and Devansh Joshi, ECE 313',
 '''<p>A phone can receive several satellite signals at the same time. This project recreates that problem with three songs, each hidden at its own frequency in a single noisy recording.</p>
<h2>How it works</h2><p>First, a set of filters removes the two songs you don't want. Then the remaining song is shifted back to its normal pitch. A last filter cleans up the leftover high frequencies.</p>
<h2>The result</h2><p>We recovered all three songs clearly enough to name them: Joplin's <i>The Entertainer</i>, Chopin's <i>Nocturne Op. 9 No. 2</i> and a piece from Tchaikovsky's <i>Swan Lake</i>.</p>''',
[('sat-blocks.jpg', 'Block diagram: a song is mixed onto a carrier, sent with noise, then filtered, demodulated and lowpass filtered at the receiver', 'From transmitter to receiver'),
  ('sat-filter.jpg', 'Graph of a filter response with two deep notches, at 15 and 19.9 kHz', 'A notch filter I designed to remove the other two songs, shown for Song 1'),
  ('sat-song1.jpg', 'Graph of Song 1 alone after filtering, one pair of peaks', 'Song 1 after filtering, with the other songs gone'),
  ('sat-lowpass.jpg', 'Graph of a lowpass filter response that cuts off above about 3 kHz', 'The final lowpass filter, which keeps only the audio'),
  ('sat-recovered.jpg', 'Three graphs, each showing one recovered song centered at zero frequency', 'The three songs, recovered one by one')],
 [('Code and audio on GitHub', GH + '/satellite-signal-demodulation'), ('Report (PDF)', GH + '/satellite-signal-demodulation/blob/main/docs/report.pdf')]),
('embedded-systems', 'Embedded Systems Lab', 'Nine programs that run right on a chip',
 'Firmware for a Texas Instruments microcontroller, from basic input and output to a final project with two chips and two screens.',
 'embedded-cover.jpg', 'Two breadboards with small screens running the final lab', 'January to May 2026', 'Advised by Dr. Ramesh Yerraballi, UT Austin',
 '''<p>In this lab series, I wrote nine programs that run directly on a Texas Instruments MSPM0G3507 chip, with no operating system in between.</p>
<h2>What I built</h2><p>I wrote the code that lets the chip work with inputs, outputs, sensors and timers, and talk to other devices. I also designed a simple way for two systems to send each other data.</p>
<h2>What I learned</h2><p>There was no easy way to print messages while the programs ran. To find bugs, I paused the chip and read its memory directly.</p>''',
 [], [('Watch the final lab video', 'https://drive.google.com/file/d/1mshUTGZS0mSHkL9QjvCiWGIY2di5X5ma/view')]),
]

# logo, role, where, when, what
JOBS = [
('texas-ece', 'ECE 406 Technical Mentor', 'UT Austin, Electrical and Computer Engineering', 'Aug – Dec 2026', ['Guide undergraduates through programming and design exercises', 'Co-create exam-prep materials with faculty']),
('texas-robotics', 'Student Researcher, Living with Robots Lab', 'Texas Robotics', 'Jan – Dec 2026', ['Co-developed Read the Room, a ROS 2 pipeline deciding when a robot speaks, 7× faster than an LLM', 'First-authored a doorway HRI paper using YOLO and FaceNet, cutting response time by 35%']),
('yc', 'Founder, MAVEN', 'Y Combinator Startup School 2026', 'Jun 2026 – now', ['Built a hands-free TV controller with on-device gesture and speech recognition', 'Selected from 30K+ applicants for YC Startup School; awarded $25K in compute']),
('dell', 'AI and Business Strategy Fellow', 'Dell Technologies, Excel with Dell Program', 'Jan – May 2026', ['Selected as 1 of 50 students from 450+ applicants', 'Led a product risk engine projecting $5.8M in revenue protection; placed 3rd nationwide']),
('texas-science', 'Theoretical Machine Learning Research Assistant', 'UT Austin, College of Natural Sciences', 'Apr 2025 – May 2026', ['Ran 1K+ SGD experiments on initializations, finding a 10–15% noise tolerance', 'Presented at SciML ’25 and CBMS ’25; invited to lecture at SIAM AN26']),
('uh', 'Computational Oncology Research Assistant', 'University of Houston', 'Mar 2023 – Sep 2025', ['Built a DNN for parameter estimation in PDE tumor models (NSF-funded)', 'Cut MSE by 20% with a physics-consistent custom loss']),
]
# Experience roles that have a project page on this site: role logo name -> project address.
JOBLINK = {'texas-robotics': 'read-the-room', 'yc': 'maven', 'dell': 'excel-with-dell', 'texas-science': 'neural-network-geometry', 'uh': 'brain-tumor-simulation'}

SCHOOL = [
('texas-engineering', 'The University of Texas at Austin', 'B.S. in Electrical and Computer Engineering Honors, minor in Robotics', 'Expected spring 2028', ['Cockrell Fellowship in Engineering', 'Texas Robotics Honors Program']),
('tompkins', 'Tompkins High School', 'High school diploma, STEM', 'Graduated with High Honors', ['National Honor Society, Mu Alpha Theta', 'Varsity tennis']),
]
AWARDS = [
('2026', 'University Honors ×3', 'The University of Texas at Austin'),
('2026', '3rd nationwide, Excel with Dell', 'In a program of 50 students chosen from more than 450'),
('2026', 'Y Combinator Startup School', 'Chosen from more than 30,000 applicants'),
('2025', 'Virginia and Ernest Cockrell, Jr. Fellowship in Engineering', '$36,000 merit scholarship'),
('2025', 'Texas Robotics Honors Program', 'One of 50 chosen from 3,500 applicants'),
('2024', 'Runner-up, Most Valuable Summer Research Intern', 'Mohan Lab, University of Houston'),
]
# short name, certification, who and when, link to check it
CERTS = [
('amd', 'AMD ROCm Certified Associate', 'AMD, October 2026', 'https://www.credly.com/badges/b5a524f0-7ae7-4e0a-a197-37981c6e3be3'),
('nvidia', 'AI Infrastructure and Operations Fundamentals', 'NVIDIA, August 2026', 'https://www.coursera.org/account/accomplishments/certificate/Q9GKQNYN87DG'),
('aws', 'AWS Certified Cloud Practitioner', 'Amazon Web Services, May 2025', ''),
('autodesk', 'Autodesk Certified User: AutoCAD', 'Autodesk, April 2022', ''),
('oracle', 'Oracle Certified Foundations Associate, Java', 'Oracle, August 2021', ''),
]
SKILLS = [
('Hardware', 'Verilog, RTL and FSM design, FPGA, timing analysis, PCB design, electronic test equipment, SPI, UART'),
('Software', 'C, C++, Python, Assembly, Java, MATLAB, Linux, shell scripting, Vivado, SolidWorks, ROS 2'),
('Courses', 'VLSI Testing, Digital Logic Design, Embedded Systems Honors, Circuit Theory, Linear Systems and Signals, Software Design, Autonomous Robots'),
]
# title, authors and year, page on this site
# Papers: (title, authors, where the title links, tags, [(link label, link)]).
PAPERS = [
('Low-Latency Conversation Initiation for Service Robots Using a Pretrained Decision Model', 'M. Konduri, J. Lee, A. Rao, T. Darure, S. Karthikeyan. 2026.', 'projects/read-the-room/',
 ['First author', 'HRI', 'Robotics', 'LLMs'], [('PDF', 'docs/read-the-room-paper.pdf'), ('Project', 'projects/read-the-room/')]),
('Does Tool Schema Design Bound the Root-Cause Discovery Rate of a Tool-Calling LLM Agent on Post-Silicon ATE Data?', 'M. Konduri. 2026.', 'projects/chip-test-agent/',
 ['Sole author', 'LLM agents', 'Chip testing'], [('PDF', GH + '/ate-agent-triage/blob/main/docs/Mayank_Konduri_AI-Assisted_Root-Cause_Triage.pdf'), ('Project', 'projects/chip-test-agent/')]),
('Integrating Facial Recognition and Conversational AI for Human-Robot Doorway Interaction', 'M. Konduri, R. Palivela, D. Rayas, A. Slanin, J. Hart. 2026.', 'docs/doorway-interaction-paper.pdf',
 ['First author', 'HRI', 'Computer vision'], [('PDF', 'docs/doorway-interaction-paper.pdf')]),
('Optimizing the Influence of Temporal Dynamics, Network Topologies, and Semantics on Unsupervised NLP Algorithms', 'M. Konduri. International Journal of Scientific Research and Engineering Trends, 2024.', '',
 ['Sole author', 'Peer-reviewed', 'NLP'], []),
]

# Longer technical title, shown small under the tagline on a project's page.
SUBTITLE = {'read-the-room': 'Low-Latency Conversation Initiation for Service Robots Using a Pretrained Decision Model'}

# Home page project cards: (topics, tools shown on the card).
STACK = {
    'chip-test-agent': (['ai', 'hardware'], ['Python', 'LLM agents', 'Chip test data']),
    'read-the-room': (['ai', 'research'], ['ROS 2', 'YOLO11', 'Python']),
    'excel-with-dell': (['ai'], ['Python', 'NLP', 'Flask']),
    'maven': (['hardware', 'ai'], ['PCB design', 'Raspberry Pi', 'Edge AI']),
    'brain-tumor-simulation': (['ai', 'research'], ['Python', 'Deep learning', 'PDEs']),
    'neural-network-geometry': (['ai', 'research'], ['Python', 'Neural networks', 'Geometry']),
    'lupus-biomarkers': (['ai', 'research'], ['Python', 'Lasso regression', 'Bayesian networks']),
    'satellite-signals': (['signals'], ['MATLAB', 'FIR filters', 'DSP']),
    'embedded-systems': (['hardware'], ['C', 'ARM assembly', 'TI MSPM0']),
}
