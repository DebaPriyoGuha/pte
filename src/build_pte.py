"""PTE Academic model test 1 (22 question types, Pearson format from 7 August 2025). Writes ../../PTE/github/pte/data.js"""
import json, os, random

def mc(q, opts, ans, why, skill, passage=None, listen=None, voice=None, speakers=None):
    order = list(range(len(opts))); random.Random("pte" + q[:30] + opts[ans] + (listen or passage or "")[:40]).shuffle(order)
    d = {"skill": skill, "q": q, "opts": [opts[i] for i in order], "ans": order.index(ans), "why": why}
    for k, v in (("passage", passage), ("listen", listen), ("voice", voice), ("speakers", speakers)):
        if v: d[k] = v
    return d
def multi(q, opts, ans, why, skill, passage=None, listen=None, voice=None):
    order = list(range(len(opts))); random.Random("ptem" + q[:30] + opts[0] + (listen or passage or "")[:40]).shuffle(order)
    d = {"skill": skill, "kind": "multi", "q": q, "opts": [opts[i] for i in order], "ans": sorted(order.index(a) for a in ans), "why": why}
    if passage: d["passage"] = passage
    if listen: d["listen"] = listen; d["voice"] = voice or "f"
    return d
def speak(skill, q, sample, secs, passage=None, listen=None, voice=None, speakers=None, prep=None):
    d = {"skill": skill, "kind": "speak", "q": q, "sample": sample, "secs": secs}
    for k, v in (("passage", passage), ("listen", listen), ("voice", voice), ("speakers", speakers), ("prep", prep)):
        if v: d[k] = v
    return d
def write(skill, q, sample, words, passage=None, listen=None, voice=None):
    d = {"skill": skill, "kind": "write", "q": q, "sample": sample, "words": words}
    if passage: d["passage"] = passage
    if listen: d["listen"] = listen; d["voice"] = voice or "f"
    return d
def fill(skill, q, ans, why, passage=None, listen=None, voice=None):
    d = {"skill": skill, "kind": "fill", "q": q, "ans": ans if isinstance(ans, list) else [ans], "why": why}
    if passage: d["passage"] = passage
    if listen: d["listen"] = listen; d["voice"] = voice or "f"
    return d

# ---------------- Part 1: Speaking & Writing ----------------
SW = [speak("Personal Introduction (not scored)", "<b>Personal Introduction.</b> Introduce yourself: your name, where you are from, what you study or do, and your plans. In the real test this is sent to universities but not scored.",
            "Hello, my name is Rafi. I'm from Dhaka, Bangladesh. I recently finished a degree in civil engineering, and I plan to do a master's in environmental engineering in Australia.", 30, prep=25)]
RA = ["Coral reefs cover a very small part of the ocean floor, yet they support about a quarter of all marine species. Protecting them is important for fishing communities around the world.",
      "Public libraries have changed a great deal in recent years. Besides lending books, many now offer free internet access, language classes and quiet spaces for students to work.",
      "Regular exercise improves both physical and mental health. Even a short walk each day can lower stress, improve sleep and reduce the risk of heart disease.",
      "The invention of the printing press in the fifteenth century made books cheaper and faster to produce. As a result, ideas spread more quickly across Europe.",
      "Many cities are planting more trees along their streets. Trees provide shade, clean the air and can lower summer temperatures by several degrees.",
      "Learning a second language can strengthen memory and attention. Studies also suggest that bilingual people may be better at switching between different tasks."]
for t in RA:
    SW.append(speak("Read Aloud", "<b>Read Aloud.</b> Read the text aloud as naturally and clearly as you can. You have 30 to 40 seconds to prepare.", "Read it at an even pace, with clear stress on key words and natural pauses at commas and full stops.", 40, passage=t, prep=35))
RS = ["The library will be closed for repairs next week.", "Please submit your assignment before the end of the month.", "Most students prefer to study in small groups.",
      "The lecture has been moved to the main hall.", "You can find the reading list on the course website.", "The experiment needs to be repeated three times.",
      "Remember to bring your student card to the exam.", "Climate change affects farmers in many different ways.", "The bus to the city center leaves every twenty minutes.",
      "Our tutor gave us useful feedback on the first draft."]
for t in RS:
    SW.append(speak("Repeat Sentence", "<b>Repeat Sentence.</b> Play the sentence, then repeat it exactly as you heard it.", f"\"{t}\"", 15, listen=t, voice="m"))
def bars(title, labels, vals, unit=""):
    mx = max(vals)
    g = "".join(f'<rect x="{40 + i * 60}" y="{170 - v / mx * 130:.0f}" width="38" height="{v / mx * 130:.0f}" fill="#1F7A4D"/><text x="{59 + i * 60}" y="{164 - v / mx * 130:.0f}" font-size="11" text-anchor="middle">{v}{unit}</text><text x="{59 + i * 60}" y="186" font-size="11" text-anchor="middle">{l}</text>' for i, (l, v) in enumerate(zip(labels, vals)))
    return f'<svg viewBox="0 0 {60 * len(vals) + 50} 200" style="max-width:100%;background:#fff"><text x="10" y="16" font-size="12" font-weight="bold">{title}</text><line x1="30" y1="170" x2="{60 * len(vals) + 40}" y2="170" stroke="#333"/>{g}</svg>'
DI = [(bars("Students using the library each day", ["Mon", "Tue", "Wed", "Thu", "Fri"], [420, 380, 510, 460, 300]), "The bar chart shows how many students used the library each day from Monday to Friday. Wednesday was the busiest day, with about 510 students, while Friday was the quietest, with only 300. Numbers were fairly steady from Monday to Thursday. Overall, use fell sharply at the end of the week."),
      (bars("Share of energy from renewable sources", ["2000", "2005", "2010", "2015", "2020"], [8, 11, 15, 22, 30], "%"), "The chart shows the share of energy from renewable sources between 2000 and 2020. It rose steadily from 8 percent in 2000 to 30 percent in 2020. The fastest growth came after 2010. In conclusion, renewable energy almost quadrupled over twenty years."),
      (bars("Average monthly rainfall (mm)", ["Jan", "Mar", "May", "Jul", "Sep"], [20, 45, 160, 310, 190]), "This chart compares average rainfall in five months. January is the driest month, with about 20 millimeters. Rainfall rises sharply from May and peaks in July at around 310 millimeters, then falls to 190 in September. This shows a clear wet season in the middle of the year.")]
for svg, sample in DI:
    SW.append(speak("Describe Image", "<b>Describe Image.</b> Study the image for 25 seconds, then describe it in detail. You have 40 seconds.", sample, 40, passage=svg, prep=25))
RL = [("Today I want to talk about why sleep matters for learning. When we sleep, the brain replays what we learned during the day and moves it into long-term memory. Students who sleep well after studying usually remember more than those who stay up late. So pulling an all-nighter before an exam is often a poor strategy.", "The lecture explained that sleep helps learning because the brain replays new information and stores it in long-term memory. Students who sleep after studying remember more, so staying up all night before an exam is usually a bad idea."),
      ("Let's look at the history of the bicycle. Early bicycles in the 1800s had no pedals; riders pushed them along with their feet. Later designs had a huge front wheel, which made them fast but dangerous. The modern safety bicycle, with two wheels of equal size and a chain, appeared in the 1880s and quickly became popular.", "The speaker described how the bicycle developed. Early models had no pedals, then bikes with a very large front wheel were fast but unsafe. In the 1880s the safety bicycle, with equal wheels and a chain, appeared and became popular.")]
for t, sample in RL:
    SW.append(speak("Retell Lecture", "<b>Retell Lecture.</b> Play the lecture (up to 90 seconds), then retell it in your own words. You have 10 seconds to prepare and 40 seconds to speak.", sample, 40, listen=t, voice="m", prep=10))
ASQ = [("What do we call a person who writes books?", "An author (or a writer)."), ("How many days are there in a leap year?", "366."), ("What instrument do we use to look at very small things, such as cells?", "A microscope."),
       ("Which season comes after summer?", "Autumn (or fall)."), ("What do you call the money you pay to live in a house you do not own?", "Rent.")]
for q, a in ASQ:
    SW.append(speak("Answer Short Question", "<b>Answer Short Question.</b> Play the question, then answer with one word or a few words.", a, 10, listen=q, voice="f"))
SGD = [("Anna: I think universities should make all lectures available online.\nBen: I agree, it helps students who work part-time.\nAnna: Exactly, and students can review difficult parts.\nCarla: But if lectures are online, fewer students may come to class, and discussions get weaker.\nBen: Maybe recordings could be released a week later, so people still attend.",
        {"Anna": "f", "Ben": "m", "Carla": "f"}, "The speakers discussed putting lectures online. Anna and Ben support it because it helps working students and allows review. Carla worries attendance and class discussion will suffer. Ben suggests releasing recordings a week later as a compromise."),
       ("Dev: Our city should build more bike lanes.\nEmma: Yes, cycling is cheap and healthy, and it reduces traffic.\nFrank: But many people live too far from work to cycle.\nEmma: That's true, but bike lanes could connect to train stations.\nDev: Good point. Then people could cycle part of the way.",
        {"Dev": "m", "Emma": "f", "Frank": "m"}, "The group talked about building more bike lanes. Dev and Emma said cycling is cheap, healthy and reduces traffic. Frank noted that many people live too far away. Emma suggested linking bike lanes to train stations, and Dev agreed people could cycle part of the journey.")]
for t, sp, sample in SGD:
    SW.append(speak("Summarize Group Discussion", "<b>Summarize Group Discussion.</b> Play the discussion, then summarize the main points and each speaker's view. You have 10 seconds to prepare and 2 minutes to speak.", sample, 120, listen=t, speakers=sp, prep=10))
RTS = [("You booked a study room in the library for 2 p.m., but when you arrive, another group is using it. Speak to the librarian about the problem.", "Excuse me, I booked study room 3 for two o'clock today, but there's another group using it. Here's my booking confirmation. Could you help me sort this out, or is there another free room we could use?"),
       ("Your classmate missed today's lecture because she was sick. Leave her a voice message explaining what she missed and how she can catch up.", "Hi Mia, I hope you're feeling better. In today's lecture we covered chapter five on supply and demand. The professor also said the essay is now due next Friday. I'll send you my notes tonight, and the slides are on the course website.")]
for t, sample in RTS:
    SW.append(speak("Respond to a Situation", "<b>Respond to a Situation.</b> Read the situation, then respond as you would in real life. You have 40 seconds to speak.", sample, 40, passage=t, prep=10))
SWT = [("Many people believe that working from home always increases productivity. However, research shows a more mixed picture. Employees who work from home often save time on travel and report fewer distractions from colleagues. At the same time, some workers find it hard to separate work from family life, and teams can lose the informal conversations that help new ideas develop. Companies that combine home and office work, with clear rules about communication, often get the best of both arrangements.",
        "Working from home saves travel time and reduces distractions, but it can blur work and family life and weaken team communication, so a mix of home and office work with clear rules often works best."),
       ("Plastic pollution in the oceans is a growing problem. Each year, millions of tonnes of plastic enter the sea, mostly from rivers in densely populated areas. Large pieces harm sea animals that swallow them or become trapped, while tiny particles called microplastics enter the food chain. Cleaning the oceans is extremely difficult, so experts argue that the most effective solution is to stop plastic from reaching the water in the first place, through better waste collection and less single-use packaging.",
        "Millions of tonnes of plastic, largely carried by rivers, harm sea life and enter the food chain as microplastics, so experts say preventing plastic from reaching the sea through better waste collection and less packaging is the best solution.")]
for t, sample in SWT:
    SW.append(write("Summarize Written Text", "<b>Summarize Written Text.</b> Read the passage and write ONE sentence (5 to 75 words) that summarizes it. You have 10 minutes.", sample, 30, passage=t))
SW.append(write("Write Essay", "<b>Write Essay.</b> You have 20 minutes. Write 200 to 300 words.<br><i>Some people think that university education should be free for all students. Others believe students should pay part of the cost. Discuss both views and give your opinion.</i>",
                "Whether university should be free is widely debated. Supporters argue that free education gives every talented student a chance, regardless of family income. It can also benefit society, since graduates usually earn more, pay more tax and contribute new ideas. Countries such as Germany show that free tuition can work.<br>On the other hand, critics say that free education is very expensive for governments, and the cost is paid by all taxpayers, including people who never attend university. They also argue that when students pay part of the cost, they choose courses more carefully and take their studies seriously.<br>In my opinion, the best approach is a middle path. Tuition should be free or very low for students from low-income families, while others could pay a moderate fee through loans that are repaid only when graduates earn above a certain salary. This system keeps university open to everyone and shares the cost fairly between students and society.<br>In conclusion, although free education has clear benefits, a mixed system of support and fair repayment is more sustainable.", 200))

# ---------------- Part 2: Reading ----------------
RD = []
FD1 = "Many students find it difficult to ___(1)___ a balance between study and part-time work. Working too many hours can ___(2)___ their grades, but a job can also teach useful skills. Universities often ___(3)___ advice services that help students plan their time. The key is to ___(4)___ realistic goals each week."
for k, (opts, a, why) in enumerate([(["strike", "hit", "beat", "touch"], 0, "'Strike a balance' is a fixed phrase."), (["affect", "effect", "infect", "defect"], 0, "Working too much can affect (harm) grades."),
                                    (["offer", "give up", "turn down", "take off"], 0, "Universities offer advice services."), (["set", "put", "make up", "lay"], 0, "We set goals.")], 1):
    RD.append(mc(f"Reading and Writing Fill in the Blanks: choose the best word for blank ({k}).", opts, a, why, "Fill in the Blanks (Dropdown)", passage=FD1))
FD2 = "The discovery of penicillin was partly an ___(1)___. In 1928, Alexander Fleming returned from holiday and noticed that mold had ___(2)___ on one of his dishes, killing the bacteria around it. It took more than ten years before scientists could produce the drug in large ___(3)___, but it went on to ___(4)___ millions of lives."
for k, (opts, a, why) in enumerate([(["accident", "accidental", "incident", "accent"], 0, "A noun is needed: 'partly an accident'."), (["grown", "grew", "growing", "grow"], 0, "'Had' + past participle: had grown."),
                                    (["quantities", "qualities", "quarters", "quotes"], 0, "'In large quantities' means in big amounts."), (["save", "spend", "keep up", "earn"], 0, "Penicillin went on to save lives.")], 1):
    RD.append(mc(f"Reading and Writing Fill in the Blanks: choose the best word for blank ({k}).", opts, a, why, "Fill in the Blanks (Dropdown)", passage=FD2))
MCM1 = "Honeybees communicate using a 'waggle dance'. When a bee finds a good source of food, it returns to the hive and moves in a figure-eight pattern. The angle of the dance shows the direction of the food relative to the sun, and the length of the waggle part shows the distance. Other bees watch the dance and then fly directly to the food. Researchers have found that bees can adjust the dance as the sun moves across the sky during the day."
RD.append(multi("According to the passage, which TWO pieces of information does the waggle dance give?", ["the direction of the food", "the type of flower", "the distance to the food", "the number of bees needed", "the time of day"], [0, 2], "Angle shows direction, length shows distance.", "Multiple Choice, Multiple Answers", passage=MCM1))
MCM2 = "Remote sensing satellites help farmers in several ways. By measuring the light reflected from fields, satellites can show which areas of a crop are stressed by lack of water. Farmers can then water only those areas, saving both water and money. Satellite data can also be used to predict harvest sizes, which helps governments plan food supplies. However, cloudy weather can block some types of satellite images."
RD.append(multi("Which TWO benefits of satellites are mentioned?", ["finding areas that need water", "removing pests", "predicting harvest sizes", "changing the weather", "planting seeds"], [0, 2], "Stressed areas can be watered, and harvests can be predicted.", "Multiple Choice, Multiple Answers", passage=MCM2))
RO1 = ["(A) Then the mixture is poured into molds and left to cool.", "(B) First, the cocoa beans are roasted to bring out their flavor.", "(C) Next, the shells are removed and the beans are ground into a paste.", "(D) Finally, the hardened chocolate is wrapped and packed."]
RD.append(mc("Re-order Paragraphs: put the sentences in the correct order.", ["B, C, A, D", "B, A, C, D", "C, B, A, D", "A, B, C, D"], 0, "First (B), Next (C), Then (A), Finally (D).", "Reorder Paragraph", passage="<br>".join(RO1)))
RO2 = ["(A) As a result, the town's population doubled within ten years.", "(B) In 1850, gold was discovered in the hills near the small town.", "(C) Thousands of people arrived, hoping to become rich.", "(D) When the gold ran out, however, most of them left again."]
RD.append(mc("Re-order Paragraphs: put the sentences in the correct order.", ["B, C, A, D", "B, A, D, C", "C, B, D, A", "B, D, C, A"], 0, "Cause (B), arrivals (C), result (A), later change (D).", "Reorder Paragraph", passage="<br>".join(RO2)))
DD1 = "Word bank: <b>reduce, demand, cheaper, rely</b><br>Solar panels have become much ___(1)___ over the last decade. As prices fall, ___(2)___ for them has grown. Many homes now ___(3)___ on the sun for part of their electricity, which helps ___(4)___ energy bills."
for k, (a, why) in enumerate([("cheaper", "Prices fell, so panels became cheaper."), ("demand", "'Demand for them has grown.'"), ("rely", "'Rely on the sun.'"), ("reduce", "'Helps reduce energy bills.'")], 1):
    opts = ["reduce", "demand", "cheaper", "rely"]
    RD.append(mc(f"Reading Fill in the Blanks (drag and drop): which word from the bank goes in blank ({k})?", opts, opts.index(a), why, "Fill in the Blanks (Drag and Drop)", passage=DD1))
DD2 = "Word bank: <b>evidence, ancient, carved, settled</b><br>Archaeologists have found ___(1)___ that people ___(2)___ in the valley more than 8,000 years ago. Tools ___(3)___ from stone were discovered near the river, along with the remains of ___(4)___ houses."
for k, (a, why) in enumerate([("evidence", "'Found evidence that...'"), ("settled", "People settled (came to live) there."), ("carved", "Tools carved from stone."), ("ancient", "'Ancient houses' means very old houses.")], 1):
    opts = ["evidence", "ancient", "carved", "settled"]
    RD.append(mc(f"Reading Fill in the Blanks (drag and drop): which word from the bank goes in blank ({k})?", opts, opts.index(a), why, "Fill in the Blanks (Drag and Drop)", passage=DD2))
RD.append(mc("What is the main purpose of the passage?", ["to explain why some birds migrate at night", "to describe how birds build nests", "to compare birds and bats", "to warn about city lights"], 0, "It explains reasons for night migration.", "Multiple Choice, Single Answer",
             passage="Many songbirds migrate at night. Flying in the dark helps them avoid predators such as hawks, and the cooler air reduces the risk of overheating. Night flight also leaves the daytime free for feeding. Scientists believe birds navigate partly by using the stars."))
RD.append(mc("According to the passage, why did the company change its delivery system?", ["Customers complained about late deliveries.", "Fuel became cheaper.", "It hired more drivers.", "It wanted to reduce packaging."], 0, "Complaints about late deliveries led to the change.", "Multiple Choice, Single Answer",
             passage="Last year the company received hundreds of complaints from customers whose parcels arrived late. To solve the problem, it introduced a new tracking system and divided the city into smaller delivery zones. Within six months, the number of late deliveries had fallen by almost half."))
assert len(RD) == 22, len(RD)

# ---------------- Part 3: Listening ----------------
LS = []
LS.append(write("Summarize Spoken Text", "<b>Summarize Spoken Text.</b> Play the recording, then write a summary of 50 to 70 words. You have 10 minutes.", "The speaker explains that bamboo is a fast-growing plant that can be harvested every few years without replanting, unlike most trees. It is strong and light, so it is used for building, furniture and even bicycles. However, processing bamboo into products such as fabric can use harmful chemicals, so its environmental benefits depend on how it is processed.", 50,
                listen="Bamboo is one of the fastest-growing plants on Earth. Some types can grow almost a meter in a single day. Unlike most trees, bamboo can be harvested every three to five years without being replanted, because new shoots grow from the same roots. It is strong but light, so it's used for building, furniture and even bicycle frames. However, turning bamboo into products like fabric often uses harmful chemicals. So whether bamboo is really an environmentally friendly material depends a lot on how it's processed.", voice="m"))
LS.append(multi("According to the speaker, which TWO are reasons cities are building green roofs?", ["to reduce flooding", "to attract tourists", "to cool buildings", "to grow cheap food", "to replace parks"], [0, 2], "Green roofs hold rainwater and keep buildings cooler.", "Multiple Choice, Multiple Answers",
                listen="More and more cities are encouraging green roofs, which are roofs covered with soil and plants. One reason is that the plants and soil hold rainwater, so less water rushes into the streets during storms, which reduces flooding. Another benefit is temperature. A green roof keeps the building below cooler in summer, so less energy is needed for air conditioning.", voice="f"))
LS.append(multi("Which TWO points does the speaker make about online reviews?", ["Many reviews are written by people paid to write them.", "Reviews are always accurate.", "Readers should look at many reviews, not one.", "Only negative reviews are useful.", "Reviews are banned in some countries."], [0, 2], "Some reviews are paid; read many to get a balanced view.", "Multiple Choice, Multiple Answers",
                listen="Online reviews influence what millions of people buy. But you should be careful. Studies suggest that a noticeable share of reviews are fake, written by people who are paid to praise a product. So rather than trusting a single review, it's better to read many and look for patterns.", voice="m"))
FIBL = [("Scientists have found that regular reading can improve ___(1)___ and reduce stress. Even six minutes of reading may lower the ___(2)___ rate. Researchers say the effect is strongest with ___(3)___ books.",
         "Scientists have found that regular reading can improve concentration and reduce stress. Even six minutes of reading may lower the heart rate. Researchers say the effect is strongest with printed books.", ["concentration", "heart", "printed"]),
        ("The city's new bus network will start in ___(1)___. Buses will run every ten minutes on main roads, and fares will be ___(2)___ for students. The council hopes the changes will ___(3)___ traffic in the center.",
         "The city's new bus network will start in March. Buses will run every ten minutes on main roads, and fares will be halved for students. The council hopes the changes will reduce traffic in the center.", ["March", "halved", "reduce"])]
for gapped, full, answers in FIBL:
    for k, a in enumerate(answers, 1):
        LS.append(fill("Fill in the Blanks (Type In)", f"Listening Fill in the Blanks: type the missing word for blank ({k}).", a, f"The speaker says: \"{full}\"", passage=gapped, listen=full, voice="f"))
LS.append(mc("Which summary best matches the recording?", ["Volunteering can improve health and help people find jobs.", "Volunteering is only for retired people.", "Most volunteers work in hospitals.", "Volunteering always pays a small salary."], 0, "The speaker mentions health benefits and job skills.", "Highlight Correct Summary",
             listen="Volunteering does more than help others. Research shows that volunteers often report better mental health and lower stress. Young people who volunteer also gain skills and contacts that can help them find jobs later.", voice="m"))
LS.append(mc("Which summary best matches the recording?", ["Rising sea levels threaten coastal cities, which are building defenses.", "Sea levels are falling in most places.", "Coastal cities are moving inland.", "Only small islands face flooding."], 0, "Sea levels rise; cities build barriers and restore wetlands.", "Highlight Correct Summary",
             listen="As the climate warms, sea levels are rising, putting many coastal cities at risk of flooding. In response, cities such as Rotterdam are building sea walls and restoring wetlands that absorb storm water.", voice="f"))
LS.append(mc("What is the speaker's main point?", ["Breakfast habits matter less than overall diet.", "Everyone must eat breakfast.", "Breakfast causes weight gain.", "Children should skip breakfast."], 0, "Overall diet matters more than one meal.", "Multiple Choice, Single Answer",
             listen="People often say breakfast is the most important meal of the day. But recent studies suggest that what matters most is the quality of your diet overall, not whether you eat in the morning.", voice="m"))
LS.append(mc("Why did the museum change its opening hours?", ["To attract working visitors in the evening", "To save money on staff", "Because of building repairs", "Because tourists stopped coming"], 0, "Late opening serves people who work during the day.", "Multiple Choice, Single Answer",
             listen="From next month, the museum will stay open until nine on Thursdays. The aim is to make it easier for people who work during the day to visit.", voice="f"))
LS.append(mc("Which word or phrase best completes the recording?", ["more slowly", "faster", "in the dark", "without water"], 0, "Cold slows chemical reactions, so food spoils more slowly.", "Select Missing Word",
             listen="Fridges keep food fresh because low temperatures slow down the growth of bacteria. In other words, in a cold place, food spoils...", voice="m"))
LS.append(mc("Which word or phrase best completes the recording?", ["renewable", "expensive", "dangerous", "imported"], 0, "Wind and sun never run out, so they are renewable.", "Select Missing Word",
             listen="Unlike coal and oil, wind and sunlight will never run out. That is why they are called...", voice="f"))
HIW = [("The museum opened in 1995 and now receives about two hundred thousand visitors a year, most of them students.",
        "The museum opened in 1985 and now receives about two hundred thousand visitors a month, most of them students.", ["1985", "month"]),
       ("Researchers tested the new medicine on three hundred patients over six months, and most reported fewer headaches.",
        "Researchers tested the new medicine on three hundred patients over six weeks, and most reported fewer headaches.", ["weeks"])]
for true, shown, wrong in HIW:
    words = [w.strip(".,") for w in shown.split()]
    cand = sorted(set(wrong + [w for w in words if len(w) > 3 and w not in wrong][:4]), key=lambda w: words.index(w))
    LS.append(multi("Highlight Incorrect Words: the transcript below has words that differ from what the speaker says. Choose the words that are different.", cand, [cand.index(w) for w in wrong],
                    f"The speaker says: \"{true}\"", "Highlight Incorrect Words", passage=shown, listen=true, voice="m"))
for s in ["The deadline for applications is the end of June.", "Students must complete the safety training before using the lab.", "The results of the survey will be published next week.", "Most of the lecture notes are available online."]:
    LS.append(fill("Write from Dictation", "<b>Write from Dictation.</b> Play the sentence, then type it exactly as you heard it.", s, f"\"{s}\"", listen=s, voice="f"))
assert len(LS) == 21, len(LS)

SECS = [{"name": "Speaking & Writing", "minutes": 80, "intro": "Personal Introduction, Read Aloud, Repeat Sentence, Describe Image, Retell Lecture, Answer Short Question, Summarize Group Discussion, Respond to a Situation, Summarize Written Text and Write Essay. Speak aloud or record yourself, then compare with the samples."},
        {"name": "Reading", "minutes": 28, "intro": "Fill in the Blanks (dropdown and drag and drop), Multiple Choice (single and multiple answers) and Reorder Paragraph."},
        {"name": "Listening", "minutes": 35, "intro": "Use headphones if you can. In the real test each recording plays once."}]
TESTS = [{"name": "Model Test 1", "sections": [dict(sec, items=it) for sec, it in zip(SECS, (SW, RD, LS))]}]

# ---------------- tests 2-10 from the banks ----------------
LET = "ABCDE"
def reorder(sents, seed):
    """sents in the right order; shown with shuffled letters; options = right order + 3 wrong orders"""
    n = len(sents); rnd = random.Random(seed); lab = list(LET[:n]); rnd.shuffle(lab)   # lab[i] = letter of sentence i
    shown = sorted(range(n), key=lambda i: lab[i]); passage = "<br>".join(f"({lab[i]}) {sents[i]}" for i in shown)
    right = [lab[i] for i in range(n)]; wrongs = []
    for a, b in ((1, 2), (2, 3), (0, 1), (0, 3), (1, 3)):
        w = right[:]; w[a], w[b] = w[b], w[a]
        if w not in wrongs: wrongs.append(w)
        if len(wrongs) == 3: break
    return passage, [", ".join(right)] + [", ".join(w) for w in wrongs]
def build_bank(b, tn):
    SW = [speak("Personal Introduction (not scored)", SW_PI_Q, b["pi"], 30, prep=25)]
    SW += [speak("Read Aloud", "<b>Read Aloud.</b> Read the text aloud as naturally and clearly as you can. You have 30 to 40 seconds to prepare.", "Read it at an even pace, with clear stress on key words and natural pauses at commas and full stops.", 40, passage=t, prep=35) for t in b["ra"]]
    SW += [speak("Repeat Sentence", "<b>Repeat Sentence.</b> Play the sentence, then repeat it exactly as you heard it.", f"\"{t}\"", 15, listen=t, voice="m") for t in b["rs"]]
    SW += [speak("Describe Image", "<b>Describe Image.</b> Study the image for 25 seconds, then describe it in detail. You have 40 seconds.", smp, 40, passage=bars(*ch), prep=25) for ch, smp in b["di"]]
    SW += [speak("Retell Lecture", "<b>Retell Lecture.</b> Play the lecture (up to 90 seconds), then retell it in your own words. You have 10 seconds to prepare and 40 seconds to speak.", smp, 40, listen=t, voice="m", prep=10) for t, smp in b["rl"]]
    SW += [speak("Answer Short Question", "<b>Answer Short Question.</b> Play the question, then answer with one word or a few words.", a, 10, listen=q, voice="f") for q, a in b["asq"]]
    SW += [speak("Summarize Group Discussion", "<b>Summarize Group Discussion.</b> Play the discussion, then summarize the main points and each speaker's view. You have 10 seconds to prepare and 2 minutes to speak.", smp, 120, listen=t, speakers=sp, prep=10) for t, sp, smp in b["sgd"]]
    SW += [speak("Respond to a Situation", "<b>Respond to a Situation.</b> Read the situation, then respond as you would in real life. You have 40 seconds to speak.", smp, 40, passage=t, prep=10) for t, smp in b["rts"]]
    SW += [write("Summarize Written Text", "<b>Summarize Written Text.</b> Read the passage and write ONE sentence (5 to 75 words) that summarizes it. You have 10 minutes.", smp, 30, passage=t) for t, smp in b["swt"]]
    SW.append(write("Write Essay", f"<b>Write Essay.</b> You have 20 minutes. Write 200 to 300 words.<br><i>{b['essay'][0]}</i>", b["essay"][1], 200))
    RD = []
    for text, blanks in b["fd"]:
        for k, (right, wrongs, why) in enumerate(blanks, 1):
            RD.append(mc(f"Reading and Writing Fill in the Blanks: choose the best word for blank ({k}).", [right] + wrongs, 0, why, "Fill in the Blanks (Dropdown)", passage=text))
    for text, q, opts, ans, why in b["mcm"]:
        RD.append(multi(q, opts, ans, why, "Multiple Choice, Multiple Answers", passage=text))
    for j, sents in enumerate(b["ro"]):
        passage, opts = reorder(sents, f"ro{tn}{j}")
        RD.append(mc("Re-order Paragraphs: put the sentences in the correct order.", opts, 0, f"Correct order: {opts[0]}. Follow the time words and links between sentences.", "Reorder Paragraph", passage=passage))
    for bank, text, answers in b["dd"]:
        for k, (a, why) in enumerate(answers, 1):
            RD.append(mc(f"Reading Fill in the Blanks (drag and drop): which word from the bank goes in blank ({k})?", bank, bank.index(a), why, "Fill in the Blanks (Drag and Drop)", passage=f"Word bank: <b>{', '.join(bank)}</b><br>{text}"))
    for text, q, right, wrongs, why in b["mcs"]:
        RD.append(mc(q, [right] + wrongs, 0, why, "Multiple Choice, Single Answer", passage=text))
    LS = [write("Summarize Spoken Text", "<b>Summarize Spoken Text.</b> Play the recording, then write a summary of 50 to 70 words. You have 10 minutes.", b["sst"][1], 50, listen=b["sst"][0], voice="m")]
    for j, (text, q, opts, ans, why) in enumerate(b["lmcm"]):
        LS.append(multi(q, opts, ans, why, "Multiple Choice, Multiple Answers", listen=text, voice="fm"[j % 2]))
    for full, answers in b["fibl"]:
        gapped = full
        for k, a in enumerate(answers, 1): gapped = re.sub(r"\b" + re.escape(a) + r"\b", f"___({k})___", gapped, count=1)
        for k, a in enumerate(answers, 1):
            LS.append(fill("Fill in the Blanks (Type In)", f"Listening Fill in the Blanks: type the missing word for blank ({k}).", a, f"The speaker says: \"{full}\"", passage=gapped, listen=full, voice="f"))
    for j, (text, right, wrongs) in enumerate(b["hcs"]):
        LS.append(mc("Which summary best matches the recording?", [right] + wrongs, 0, "This summary covers the main points; the others add or change facts.", "Highlight Correct Summary", listen=text, voice="mf"[j % 2]))
    for j, (text, q, right, wrongs, why) in enumerate(b["lmcs"]):
        LS.append(mc(q, [right] + wrongs, 0, why, "Multiple Choice, Single Answer", listen=text, voice="fm"[j % 2]))
    for j, (text, right, wrongs, why) in enumerate(b["smw"]):
        LS.append(mc("Which word or phrase best completes the recording?", [right] + wrongs, 0, why, "Select Missing Word", listen=text, voice="mf"[j % 2]))
    for true, shown, wrong in b["hiw"]:
        words = [w.strip(".,") for w in shown.split()]
        cand = sorted(set(wrong + [w for w in words if len(w) > 3 and w not in wrong][:4]), key=lambda w: words.index(w))
        LS.append(multi("Highlight Incorrect Words: the transcript below has words that differ from what the speaker says. Choose the words that are different.", cand, [cand.index(w) for w in wrong], f"The speaker says: \"{true}\"", "Highlight Incorrect Words", passage=shown, listen=true, voice="m"))
    LS += [fill("Write from Dictation", "<b>Write from Dictation.</b> Play the sentence, then type it exactly as you heard it.", s, f"\"{s}\"", listen=s, voice="f") for s in b["wfd"]]
    assert (len(SW), len(RD), len(LS)) == (34, 22, 21), (tn, len(SW), len(RD), len(LS))
    return [dict(sec, items=it) for sec, it in zip(SECS, (SW, RD, LS))]
import re
SW_PI_Q = SW[0]["q"]
BANK = {}
for mod in ("pte_bank_a", "pte_bank_b", "pte_bank_c", "pte_bank_d", "pte_bank_e", "pte_bank_f"):
    try: BANK.update(__import__(mod).T)
    except ModuleNotFoundError: pass
for n in sorted(BANK):
    TESTS.append({"name": f"Model Test {n}", "sections": build_bank(BANK[n], n)})
FULL = len(TESTS) >= 10
NUMW = {10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen", 17: "Seventeen", 18: "Eighteen", 19: "Nineteen", 20: "Twenty"}
EXAM = {"tests": TESTS, "beta": not FULL, "voiceBase": 1, "id": "pte", "title": "PTE Academic", "short": "PTE", "version": "2026.12.29.2", "accent": "en-GB", "voiceVariant": 1,
        "intro": f"{NUMW.get(len(TESTS), len(TESTS))} full model tests in the PTE Academic format (22 question types, updated 7 August 2025), about 2 hours each: Speaking & Writing, Reading and Listening. Pearson does not publish exact item counts, so the number of each type here follows common patterns.",
        "scoreNote": "This is a raw count of correct Reading and Listening answers, not an official PTE score (10 to 90)."}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "PTE", "github", "pte", "data.js")
open(out, "w", encoding="utf-8").write("window.EXAM = " + json.dumps(EXAM, ensure_ascii=False) + ";\n")
print("wrote", out, len(TESTS), [[len(s["items"]) for s in t["sections"]] for t in TESTS])
