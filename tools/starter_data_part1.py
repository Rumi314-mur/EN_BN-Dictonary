"""Starter dataset Part 1 (110 high-frequency everyday English entries, freq_rank 10..1490).

Every entry is tagged source='starter_curated' and review_status=0 (unreviewed draft)
until reviewed by a native Bangla speaker via tools/out/review.csv.
"""

# Tuple format per entry:
# (headword, freq_rank, ipa_us, ipa_uk, bn_phonetic,
#  [(pos, bn_meaning, bn_alt, en_definition, register_label, [(ex_en, ex_bn), ...]), ...],
#  [synonyms...], [antonyms...])

STARTER_ENTRIES_PART1 = [
    ("run", 45, "/rʌn/", "/rʌn/", "রান", [
        ("verb", "দৌড়ানো", "ছুটে চলা", "To move swiftly on foot so that both feet leave the ground.", None, [
            ("She runs five kilometers every morning.", "তিনি প্রতিদিন সকালে পাঁচ কিলোমিটার দৌড়ান।"),
            ("We ran to catch the last train.", "আমরা শেষ ট্রেন ধরার জন্য দৌড়েছিলাম।"),
        ]),
        ("verb", "পরিচালনা করা", "চালানো", "To manage, operate, or be in charge of an organization or system.", None, [
            ("He runs a small bookshop near the university.", "তিনি বিশ্ববিদ্যালয়ের কাছে একটি ছোট বইয়ের দোকান চালান।"),
        ]),
        ("noun", "দৌড়", "ছুটা", "An act or spell of running.", None, [
            ("I went for a short run before breakfast.", "আমি সকালের নাস্তার আগে একটু দৌড়াতে গিয়েছিলাম।"),
        ]),
    ], ["sprint", "jog", "manage", "operate"], ["walk", "stop"]),

    ("receive", 320, "/rɪˈsiːv/", "/rɪˈsiːv/", "রিসিভ", [
        ("verb", "গ্রহণ করা", "পাওয়া", "To be given, presented with, or paid something.", None, [
            ("I received your letter yesterday.", "আমি গতকাল তোমার চিঠি পেয়েছি।"),
            ("She received a scholarship for her studies.", "তিনি তার পড়াশোনার জন্য একটি বৃত্তি পেয়েছেন।"),
        ]),
        ("verb", "অভ্যর্থনা জানানো", "স্বাগত জানানো", "To greet or welcome guests formally.", "formal", [
            ("The host received the guests warmly.", "আয়োজক অতিথিদের উষ্ণ অভ্যর্থনা জানালেন।"),
        ]),
    ], ["get", "accept", "obtain"], ["send", "give", "reject"]),

    ("bet", 980, "/bɛt/", "/bet/", "বেট", [
        ("verb", "বাজি ধরা", "বাজি লাগানো", "To risk a sum of money or valued item against someone else on the basis of an outcome.", None, [
            ("I bet it will rain before evening.", "আমি বাজি ধরে বলছি সন্ধ্যার আগেই বৃষ্টি নামবে।"),
        ]),
        ("noun", "বাজি", None, "An act of risking money on the outcome of an event.", None, [
            ("He won his bet on the final match.", "সে ফাইনাল ম্যাচে তার বাজি জিতেছে।"),
        ]),
    ], ["wager", "gamble"], []),

    ("better", 120, "/ˈbɛtər/", "/ˈbetə/", "বেটার", [
        ("adjective", "আরও ভালো", "উন্নততর", "Of a more excellent or effective type or quality; comparative of good.", None, [
            ("This road is much better than the old one.", "এই রাস্তাটি পুরোনোটির চেয়ে অনেক ভালো।"),
        ]),
        ("adverb", "আরও ভালোভাবে", None, "More excellently or effectively.", None, [
            ("She speaks English better now.", "সে এখন ইংরেজি আরও ভালোভাবে বলে।"),
        ]),
    ], ["superior", "improved"], ["worse"]),

    ("good", 35, "/ɡʊd/", "/ɡʊd/", "গুড", [
        ("adjective", "ভালো", "উত্তম", "To be desired or approved of; having high quality.", None, [
            ("That was a very good decision.", "সেটা খুব ভালো একটি সিদ্ধান্ত ছিল।"),
        ]),
        ("noun", "মঙ্গল", "কল্যাণ", "That which is morally right; benefit or advantage.", None, [
            ("She always works for the common good.", "তিনি সবসময় সবার মঙ্গলের জন্য কাজ করেন।"),
        ]),
    ], ["fine", "excellent", "kind"], ["bad", "poor"]),

    ("bad", 140, "/bæd/", "/bæd/", "ব্যাড", [
        ("adjective", "খারাপ", "মন্দ", "Of poor quality or a low standard; unpleasant.", None, [
            ("Bad weather delayed the flight.", "খারাপ আবহাওয়ার কারণে ফ্লাইট দেরি হয়েছে।"),
        ]),
    ], ["poor", "awful"], ["good", "fine"]),

    ("time", 15, "/taɪm/", "/taɪm/", "টাইম", [
        ("noun", "সময়", "কাল", "The indefinite continued progress of existence and events.", None, [
            ("Please arrive on time for the exam.", "দয়া করে পরীক্ষার জন্য সময়মতো পৌঁছাবে।"),
        ]),
    ], ["period", "moment"], []),

    ("book", 90, "/bʊk/", "/bʊk/", "বুক", [
        ("noun", "বই", "পুস্তক", "A written or printed work consisting of pages bound together.", None, [
            ("This book explains grammar very clearly.", "এই বইটি ব্যাকরণ খুব পরিষ্কারভাবে বোঝায়।"),
        ]),
        ("verb", "বুক করা", "আগাম সংরক্ষণ করা", "To reserve accommodation, a ticket, or a seat in advance.", None, [
            ("We booked two train tickets online.", "আমরা অনলাইনে দুটি ট্রেনের টিকিট বুক করেছি।"),
        ]),
    ], ["volume", "reserve"], []),

    ("water", 75, "/ˈwɔːtər/", "/ˈwɔːtə/", "ওয়াটার", [
        ("noun", "পানি", "জল", "A colorless, transparent, odorless liquid essential for life.", None, [
            ("Drink plenty of clean water every day.", "প্রতিদিন পর্যাপ্ত পরিষ্কার পানি পান করো।"),
        ]),
        ("verb", "পানি দেওয়া", "সেচ দেওয়া", "To pour or sprinkle water over plants or soil.", None, [
            ("He waters the garden every evening.", "তিনি প্রতিদিন সন্ধ্যায় বাগানে পানি দেন।"),
        ]),
    ], ["liquid"], []),

    ("work", 40, "/wɜːrk/", "/wɜːk/", "ওয়ার্ক", [
        ("noun", "কাজ", "কর্ম", "Activity involving mental or physical effort done to achieve a purpose.", None, [
            ("Hard work leads to steady progress.", "কঠোর পরিশ্রম স্থায়ী উন্নতির দিকে নিয়ে যায়।"),
        ]),
        ("verb", "কাজ করা", None, "To be engaged in physical or mental activity to earn a living or complete a task.", None, [
            ("She works at a hospital in Dhaka.", "তিনি ঢাকার একটি হাসপাতালে কাজ করেন।"),
        ]),
    ], ["labor", "job", "effort"], ["rest"]),

    ("study", 210, "/ˈstʌdi/", "/ˈstʌdi/", "স্টাডি", [
        ("verb", "পড়াশোনা করা", "অধ্যয়ন করা", "To devote time and attention to gaining knowledge of a subject.", None, [
            ("He studies computer science at college.", "সে কলেজে কম্পিউটার বিজ্ঞান নিয়ে পড়াশোনা করে।"),
        ]),
        ("noun", "অধ্যয়ন", "গবেষণা", "The devotion of time and attention to acquiring knowledge.", None, [
            ("A new study examined sleep habits.", "একটি নতুন গবেষণায় ঘুমের অভ্যাস পরীক্ষা করা হয়েছে।"),
        ]),
    ], ["learn", "research"], []),

    ("learn", 165, "/lɜːrn/", "/lɜːn/", "লার্ন", [
        ("verb", "শেখা", "জ্ঞান অর্জন করা", "To gain or acquire knowledge or skill through experience or teaching.", None, [
            ("Children learn new languages quickly.", "শিশুরা দ্রুত নতুন ভাষা শেখে।"),
        ]),
    ], ["study", "master"], ["forget"]),

    ("teach", 310, "/tiːtʃ/", "/tiːtʃ/", "টিচ", [
        ("verb", "শেখানো", "শিক্ষা দেওয়া", "To impart knowledge to or instruct someone on how to do something.", None, [
            ("My aunt teaches mathematics at a high school.", "আমার খালা একটি উচ্চ বিদ্যালয়ে গণিত শেখান।"),
        ]),
    ], ["instruct", "educate"], ["learn"]),

    ("read", 110, "/riːd/", "/riːd/", "রিড", [
        ("verb", "পড়া", "পাঠ করা", "To look at and comprehend the meaning of written or printed words.", None, [
            ("I read the newspaper every morning.", "আমি প্রতিদিন সকালে সংবাদপত্র পড়ি।"),
        ]),
    ], ["peruse", "study"], ["write"]),

    ("write", 130, "/raɪt/", "/raɪt/", "রাইট", [
        ("verb", "লেখা", "রচনা করা", "To mark letters, words, or symbols on a surface or screen.", None, [
            ("Please write your full name on the form.", "দয়া করে ফর্মে তোমার পূর্ণ নাম লেখো।"),
        ]),
    ], ["compose", "record"], ["read"]),

    ("speak", 195, "/spiːk/", "/spiːk/", "স্পিক", [
        ("verb", "কথা বলা", "বলা", "To say something in order to convey information or express a feeling.", None, [
            ("Could you speak a little more slowly?", "তুমি কি একটু ধীরে কথা বলতে পারবে?"),
        ]),
    ], ["talk", "converse"], ["listen"]),

    ("listen", 240, "/ˈlɪsən/", "/ˈlɪsən/", "লিসেন", [
        ("verb", "শোনা", "মনোযোগ দিয়ে শোনা", "To give one's attention to a sound or someone speaking.", None, [
            ("Listen carefully to the instructions.", "নির্দেশনাগুলো মনোযোগ দিয়ে শোনো।"),
        ]),
    ], ["hear", "attend"], ["ignore"]),

    ("understand", 180, "/ˌʌndərˈstænd/", "/ˌʌndəˈstænd/", "আন্ডারস্ট্যান্ড", [
        ("verb", "বোঝা", "অনুধাবন করা", "To perceive the intended meaning of words, a language, or a speaker.", None, [
            ("I understand the problem completely now.", "আমি এখন সমস্যাটি সম্পূর্ণ বুঝতে পেরেছি।"),
        ]),
    ], ["comprehend", "grasp"], ["misunderstand"]),

    ("think", 55, "/θɪŋk/", "/θɪŋk/", "থিংক", [
        ("verb", "ভাবা", "চিন্তা করা", "To have a particular opinion, belief, or idea about someone or something.", None, [
            ("Think carefully before you answer.", "উত্তর দেওয়ার আগে ভালোভাবে ভেবে নাও।"),
        ]),
    ], ["consider", "reflect"], []),

    ("know", 30, "/noʊ/", "/nəʊ/", "নো", [
        ("verb", "জানা", "অবগত থাকা", "To be aware of through observation, inquiry, or information.", None, [
            ("Do you know the shortest route to the station?", "তুমি কি স্টেশনে যাওয়ার সবচেয়ে ছোট পথটা জানো?"),
        ]),
    ], ["recognize", "understand"], ["ignore"]),

    ("go", 20, "/ɡoʊ/", "/ɡəʊ/", "গো", [
        ("verb", "যাওয়া", "গমন করা", "To move from one place to another; travel.", None, [
            ("We go to the library every Saturday.", "আমরা প্রতি শনিবার লাইব্রেরিতে যাই।"),
        ]),
    ], ["travel", "depart"], ["come", "stay"]),

    ("come", 25, "/kʌm/", "/kʌm/", "কাম", [
        ("verb", "আসা", "আগমন করা", "To move or travel toward or into a place.", None, [
            ("Please come inside before it rains.", "বৃষ্টি নামার আগে দয়া করে ভেতরে এসো।"),
        ]),
    ], ["arrive", "approach"], ["go", "leave"]),

    ("make", 22, "/meɪk/", "/meɪk/", "মেক", [
        ("verb", "তৈরি করা", "বানানো", "To form something by putting parts together or combining substances.", None, [
            ("She made a cup of tea for everyone.", "তিনি সবার জন্য এক কাপ চা বানালেন।"),
        ]),
    ], ["create", "build"], ["destroy", "break"]),

    ("take", 28, "/teɪk/", "/teɪk/", "টেক", [
        ("verb", "নেওয়া", "গ্রহণ করা", "To lay hold of something with one's hands; accept or carry.", None, [
            ("Take an umbrella with you today.", "আজ সাথে একটি ছাতা নিয়ে যেও।"),
        ]),
    ], ["grab", "accept"], ["give"]),

    ("give", 50, "/ɡɪv/", "/ɡɪv/", "গিভ", [
        ("verb", "দেওয়া", "প্রদান করা", "To freely transfer the possession of something to someone.", None, [
            ("He gave me helpful advice for the interview.", "তিনি সাক্ষাৎকারের জন্য আমাকে উপকারী পরামর্শ দিলেন।"),
        ]),
    ], ["offer", "provide"], ["take", "receive"]),

    ("see", 32, "/siː/", "/siː/", "সি", [
        ("verb", "দেখা", "প্রত্যক্ষ করা", "To perceive with the eyes; discern visually.", None, [
            ("We could see the river from the balcony.", "আমরা বারান্দা থেকে নদীটি দেখতে পাচ্ছিলাম।"),
        ]),
    ], ["view", "observe"], []),

    ("find", 60, "/faɪnd/", "/faɪnd/", "ফাইন্ড", [
        ("verb", "খুঁজে পাওয়া", "আবিষ্কার করা", "To discover or perceive by chance or after searching.", None, [
            ("I finally found my lost keys.", "আমি অবশেষে আমার হারানো চাবিগুলো খুঁজে পেয়েছি।"),
        ]),
    ], ["discover", "locate"], ["lose"]),

    ("lose", 260, "/luːz/", "/luːz/", "লুজ", [
        ("verb", "হারানো", "পরাভূত হওয়া", "To be deprived of or cease to have; to fail to win.", None, [
            ("Be careful not to lose your ticket.", "তোমার টিকিট যেন হারিয়ে না যায় সেদিকে খেয়াল রেখো।"),
        ]),
    ], ["misplace"], ["find", "win"]),

    ("win", 275, "/wɪn/", "/wɪn/", "উইন", [
        ("verb", "জেতা", "জয়লাভ করা", "To be successful or victorious in a contest or conflict.", None, [
            ("Our team won the debate competition.", "আমাদের দল বিতর্ক প্রতিযোগিতায় জিতেছে।"),
        ]),
    ], ["triumph", "succeed"], ["lose"]),

    ("start", 115, "/stɑːrt/", "/stɑːt/", "স্টার্ট", [
        ("verb", "শুরু করা", "আরম্ভ করা", "To begin or be reckoned from a particular point in time or space.", None, [
            ("The class starts at nine o'clock.", "ক্লাস সকাল নয়টায় শুরু হয়।"),
        ]),
        ("noun", "শুরু", "সূচনা", "The point in time or space at which something has its origin.", None, [
            ("That was a great start to the week.", "সপ্তাহের শুরুটা দারুণ ছিল।"),
        ]),
    ], ["begin", "commence"], ["end", "finish", "stop"]),

    ("begin", 170, "/bɪˈɡɪn/", "/bɪˈɡɪn/", "বিগিন", [
        ("verb", "আরম্ভ করা", "শুরু করা", "To perform or undergo the first part of an action or activity.", None, [
            ("Let us begin the meeting now.", "চলো আমরা এখন সভা শুরু করি।"),
        ]),
    ], ["start", "initiate"], ["end", "finish"]),

    ("finish", 290, "/ˈfɪnɪʃ/", "/ˈfɪnɪʃ/", "ফিনিশ", [
        ("verb", "শেষ করা", "সমাপ্ত করা", "To bring a task or activity to an end; complete.", None, [
            ("She finished the assignment before midnight.", "সে মধ্যরাতের আগেই অ্যাসাইনমেন্টটি শেষ করেছে।"),
        ]),
    ], ["complete", "end"], ["start", "begin"]),

    ("stop", 150, "/stɑːp/", "/stɒp/", "স্টপ", [
        ("verb", "থামা", "বন্ধ করা", "To come to an end; cease to happen or move.", None, [
            ("The bus stops right outside the gate.", "বাসটি ঠিক গেটের বাইরে থামে।"),
        ]),
    ], ["halt", "cease"], ["start", "continue"]),

    ("continue", 250, "/kənˈtɪnjuː/", "/kənˈtɪnjuː/", "কন্টিনিউ", [
        ("verb", "চালিয়ে যাওয়া", "অব্যাহত রাখা", "To persist in an activity or process without stopping.", None, [
            ("Please continue reading from the next paragraph.", "দয়া করে পরের অনুচ্ছেদ থেকে পড়া চালিয়ে যাও।"),
        ]),
    ], ["proceed", "persist"], ["stop"]),

    ("help", 85, "/hɛlp/", "/help/", "হেল্প", [
        ("verb", "সাহায্য করা", "সহায়তা করা", "To make it easier or possible for someone to do something.", None, [
            ("Thank you for helping me carry these bags.", "এই ব্যাগগুলো বহন করতে সাহায্য করার জন্য ধন্যবাদ।"),
        ]),
        ("noun", "সাহায্য", "সহায়তা", "The action of helping someone to do something.", None, [
            ("We appreciate your help.", "আমরা তোমার সাহায্যের জন্য কৃতজ্ঞ।"),
        ]),
    ], ["assist", "support"], ["hinder"]),

    ("ask", 95, "/æsk/", "/ɑːsk/", "আস্ক", [
        ("verb", "জিজ্ঞাসা করা", "অনুরোধ করা", "To say something in order to obtain an answer or some information.", None, [
            ("Feel free to ask if anything is unclear.", "কিছু অস্পষ্ট থাকলে নির্দ্বিধায় জিজ্ঞাসা করো।"),
        ]),
    ], ["inquire", "request"], ["answer"]),

    ("answer", 185, "/ˈænsər/", "/ˈɑːnsə/", "অ্যানসার", [
        ("noun", "উত্তর", "জবাব", "A thing said, written, or done to deal with or as a reaction to a question.", None, [
            ("Her answer was short and accurate.", "তার উত্তর ছিল সংক্ষিপ্ত এবং সঠিক।"),
        ]),
        ("verb", "উত্তর দেওয়া", None, "To say or write something as a reaction to a question or call.", None, [
            ("He answered every question calmly.", "তিনি প্রতিটি প্রশ্নের শান্তভাবে উত্তর দিলেন।"),
        ]),
    ], ["reply", "response"], ["ask", "question"]),

    ("question", 160, "/ˈkwɛstʃən/", "/ˈkwestʃən/", "কোয়েশ্চেন", [
        ("noun", "প্রশ্ন", "জিজ্ঞাসা", "A sentence worded or expressed so as to elicit information.", None, [
            ("That is a very thoughtful question.", "এটি খুব চিন্তাপূর্ণ একটি প্রশ্ন।"),
        ]),
    ], ["inquiry", "query"], ["answer"]),

    ("friend", 125, "/frɛnd/", "/frend/", "ফ্রেন্ড", [
        ("noun", "বন্ধু", "মিত্র", "A person with whom one has a bond of mutual affection.", None, [
            ("A true friend stands by you in hard times.", "একজন প্রকৃত বন্ধু কঠিন সময়ে পাশে দাঁড়ায়।"),
        ]),
    ], ["companion", "ally"], ["enemy"]),

    ("family", 105, "/ˈfæməli/", "/ˈfæməli/", "ফ্যামিলি", [
        ("noun", "পরিবার", "স্বজন", "A group of parents and children living together or related by blood.", None, [
            ("We had dinner together as a family.", "আমরা পুরো পরিবার একসাথে রাতের খাবার খেয়েছি।"),
        ]),
    ], ["household", "kin"], []),

    ("home", 70, "/hoʊm/", "/həʊm/", "হোম", [
        ("noun", "বাড়ি", "গৃহ", "The place where one lives permanently, especially as a member of a family.", None, [
            ("It feels peaceful to return home after a long journey.", "দীর্ঘ ভ্রমণের পর বাড়ি ফিরে শান্তি লাগে।"),
        ]),
    ], ["house", "residence"], []),

    ("school", 100, "/skuːl/", "/skuːl/", "স্কুল", [
        ("noun", "বিদ্যালয়", "স্কুল", "An institution for educating children.", None, [
            ("The school opens at eight in the morning.", "বিদ্যালয়টি সকাল আটটায় খোলে।"),
        ]),
    ], ["academy"], []),

    ("student", 220, "/ˈstuːdənt/", "/ˈstjuːdənt/", "স্টুডেন্ট", [
        ("noun", "ছাত্র বা ছাত্রী", "শিক্ষার্থী", "A person who is studying at a school, college, or university.", None, [
            ("Every student in the hall stayed focused.", "হলের প্রতিটি শিক্ষার্থী মনোযোগী ছিল।"),
        ]),
    ], ["learner", "pupil"], ["teacher"]),

    ("teacher", 230, "/ˈtiːtʃər/", "/ˈtiːtʃə/", "টিচার", [
        ("noun", "শিক্ষক", "শিক্ষিকা", "A person who teaches, especially in a school.", None, [
            ("Our teacher explained the poem beautifully.", "আমাদের শিক্ষক কবিতাটি সুন্দরভাবে বুঝিয়ে দিলেন।"),
        ]),
    ], ["instructor", "educator"], ["student"]),

    ("word", 80, "/wɜːrd/", "/wɜːd/", "ওয়ার্ড", [
        ("noun", "শব্দ", "কথা", "A single distinct meaningful element of speech or writing.", None, [
            ("Look up any unfamiliar word in the dictionary.", "অপরিচিত কোনো শব্দ অভিধানে খুঁজে দেখো।"),
        ]),
    ], ["term", "expression"], []),

    ("language", 280, "/ˈlæŋɡwɪdʒ/", "/ˈlæŋɡwɪdʒ/", "ল্যাঙ্গুয়েজ", [
        ("noun", "ভাষা", None, "The principal method of human communication consisting of words used in a structured way.", None, [
            ("Bangla is one of the most widely spoken languages in the world.", "বাংলা বিশ্বের অন্যতম বহুল প্রচলিত ভাষা।"),
        ]),
    ], ["tongue", "speech"], []),

    ("meaning", 420, "/ˈmiːnɪŋ/", "/ˈmiːnɪŋ/", "মিনিং", [
        ("noun", "অর্থ", "মানে", "What is meant by a word, text, concept, or action.", None, [
            ("Context helps you guess the meaning of a word.", "প্রসঙ্গ তোমাকে একটি শব্দের অর্থ অনুমান করতে সাহায্য করে।"),
        ]),
    ], ["sense", "definition"], []),

    ("example", 245, "/ɪɡˈzæmpəl/", "/ɪɡˈzɑːmpəl/", "এক্সাম্পল", [
        ("noun", "উদাহরণ", "দৃষ্টান্ত", "A thing characteristic of its kind or illustrating a general rule.", None, [
            ("Can you give a simple example of this rule?", "তুমি কি এই নিয়মের একটি সহজ উদাহরণ দিতে পারবে?"),
        ]),
    ], ["instance", "sample"], []),

    ("life", 65, "/laɪf/", "/laɪf/", "লাইফ", [
        ("noun", "জীবন", "প্রাণ", "The condition that distinguishes living organisms; the existence of an individual.", None, [
            ("Good habits make daily life healthier.", "ভালো অভ্যাস দৈনন্দিন জীবনকে আরও সুস্থ করে।"),
        ]),
    ], ["existence"], ["death"]),

    ("world", 68, "/wɜːrld/", "/wɜːld/", "ওয়ার্ল্ড", [
        ("noun", "পৃথিবী", "বিশ্ব", "The earth, together with all of its countries and peoples.", None, [
            ("Travel broadens our view of the world.", "ভ্রমণ পৃথিবী সম্পর্কে আমাদের দৃষ্টিভঙ্গি প্রসারিত করে।"),
        ]),
    ], ["earth", "globe"], []),

    ("day", 42, "/deɪ/", "/deɪ/", "ডে", [
        ("noun", "দিন", "দিবস", "A period of twenty-four hours; the time between sunrise and sunset.", None, [
            ("Today is a bright and pleasant day.", "আজ একটি উজ্জ্বল এবং মনোরম দিন।"),
        ]),
    ], ["daytime"], ["night"]),

    ("night", 135, "/naɪt/", "/naɪt/", "নাইট", [
        ("noun", "রাত", "রাত্রি", "The period of darkness in each twenty-four hours.", None, [
            ("The stars were clearly visible at night.", "রাতে তারাগুলো স্পষ্ট দেখা যাচ্ছিল।"),
        ]),
    ], ["evening"], ["day"]),

    ("morning", 175, "/ˈmɔːrnɪŋ/", "/ˈmɔːnɪŋ/", "মর্নিং", [
        ("noun", "সকাল", "প্রভাত", "The period of time between midnight and noon, especially from sunrise to noon.", None, [
            ("The air feels cool in the morning.", "সকালে বাতাস ঠান্ডা লাগে।"),
        ]),
    ], ["dawn"], ["evening", "night"]),

    ("food", 190, "/fuːd/", "/fuːd/", "ফুড", [
        ("noun", "খাবার", "খাদ্য", "Any nutritious substance that people or animals eat or drink.", None, [
            ("Fresh home-cooked food is best for health.", "তাজা ঘরে রান্না করা খাবার স্বাস্থ্যের জন্য সবচেয়ে ভালো।"),
        ]),
    ], ["meal", "nourishment"], []),

    ("eat", 205, "/iːt/", "/iːt/", "ইট", [
        ("verb", "খাওয়া", "ভোজন করা", "To put food into the mouth and chew and swallow it.", None, [
            ("We usually eat lunch at two o'clock.", "আমরা সাধারণত দুপুর দুইটায় দুপুরের খাবার খাই।"),
        ]),
    ], ["consume", "dine"], []),

    ("drink", 295, "/drɪŋk/", "/drɪŋk/", "ড্রিংক", [
        ("verb", "পান করা", None, "To take a liquid into the mouth and swallow.", None, [
            ("She drinks warm water in the morning.", "তিনি সকালে হালকা গরম পানি পান করেন।"),
        ]),
        ("noun", "পানীয়", None, "A liquid that can be swallowed as refreshment.", None, [
            ("Would you like a cold drink?", "তুমি কি একটু ঠান্ডা পানীয় নেবে?"),
        ]),
    ], ["sip", "beverage"], []),

    ("sleep", 340, "/sliːp/", "/sliːp/", "স্লিপ", [
        ("verb", "ঘুমানো", "নিদ্রা যাওয়া", "To rest in a state of reduced consciousness.", None, [
            ("Most adults need seven to eight hours of sleep.", "অধিকাংশ প্রাপ্তবয়স্কের সাত থেকে আট ঘণ্টা ঘুম প্রয়োজন।"),
        ]),
        ("noun", "ঘুম", "নিদ্রা", "A condition of body and mind in which the nervous system rests.", None, [
            ("A good night's sleep improves focus.", "ভালো ঘুম মনোযোগ বাড়ায়।"),
        ]),
    ], ["rest", "slumber"], ["wake"]),

    ("walk", 215, "/wɔːk/", "/wɔːk/", "ওয়াক", [
        ("verb", "হাঁটা", "পদব্রজে চলা", "To move at a regular pace by lifting and setting down each foot in turn.", None, [
            ("They walk to the park every afternoon.", "তারা প্রতিদিন বিকেলে পার্কে হাঁটতে যায়।"),
        ]),
    ], ["stroll", "march"], ["run"]),

    ("open", 145, "/ˈoʊpən/", "/ˈəʊpən/", "ওপেন", [
        ("verb", "খোলা", "উন্মুক্ত করা", "To move a door, window, or cover so as to allow access or view.", None, [
            ("Please open the window for fresh air.", "তাজা বাতাসের জন্য দয়া করে জানালাটি খোলো।"),
        ]),
        ("adjective", "খোলা", "উন্মুক্ত", "Allowing access, passage, or view; not closed.", None, [
            ("The pharmacy is open until ten.", "ফার্মেসিটি রাত দশটা পর্যন্ত খোলা থাকে।"),
        ]),
    ], ["unlock", "unfold"], ["close", "shut"]),

    ("close", 155, "/kloʊz/", "/kləʊz/", "ক্লোজ", [
        ("verb", "বন্ধ করা", None, "To move so as to cover an opening; bring to an end.", None, [
            ("Remember to close the door when you leave.", "বের হওয়ার সময় দরজা বন্ধ করতে ভুলো না।"),
        ]),
        ("adjective", "কাছাকাছি", "ঘনিষ্ঠ", "Only a short distance away in space or time; intimate.", None, [
            ("The station is very close to our house.", "স্টেশনটি আমাদের বাড়ির খুব কাছে।"),
        ]),
    ], ["shut", "near"], ["open", "far"]),

    ("big", 132, "/bɪɡ/", "/bɪɡ/", "বিগ", [
        ("adjective", "বড়", "বিশাল", "Of considerable size, extent, or intensity.", None, [
            ("They moved into a big house near the lake.", "তারা লেকের কাছে একটি বড় বাড়িতে উঠেছে।"),
        ]),
    ], ["large", "huge"], ["small", "little"]),

    ("small", 138, "/smɔːl/", "/smɔːl/", "স্মল", [
        ("adjective", "ছোট", "ক্ষুদ্র", "Of a size that is less than normal or usual.", None, [
            ("Even a small effort makes a difference.", "ছোট্ট একটি প্রচেষ্টাও পার্থক্য তৈরি করে।"),
        ]),
    ], ["little", "tiny"], ["big", "large"]),

    ("fast", 305, "/fæst/", "/fɑːst/", "ফাস্ট", [
        ("adjective", "দ্রুত", "ক্ষিপ্র", "Moving or capable of moving at high speed.", None, [
            ("The new train is remarkably fast.", "নতুন ট্রেনটি অসাধারণভাবে দ্রুতগতির।"),
        ]),
        ("adverb", "দ্রুতগতিতে", None, "At high speed.", None, [
            ("Do not drive too fast on wet roads.", "ভেজা রাস্তায় খুব দ্রুত গাড়ি চালিও না।"),
        ]),
    ], ["quick", "rapid"], ["slow"]),

    ("slow", 410, "/sloʊ/", "/sləʊ/", "স্লো", [
        ("adjective", "ধীর", "মন্থর", "Moving or operating at a low speed; taking a long time.", None, [
            ("Traffic was very slow because of the rain.", "বৃষ্টির কারণে যানজট খুব ধীর ছিল।"),
        ]),
    ], ["gradual", "sluggish"], ["fast", "quick"]),

    ("happy", 265, "/ˈhæpi/", "/ˈhæpi/", "হ্যাপি", [
        ("adjective", "খুশি", "আনন্দিত", "Feeling or showing pleasure, contentment, or joy.", None, [
            ("She was happy to hear the good news.", "সুখবরটি শুনে সে খুব খুশি হয়েছিল।"),
        ]),
    ], ["glad", "joyful", "cheerful"], ["sad", "unhappy"]),

    ("sad", 460, "/sæd/", "/sæd/", "স্যাড", [
        ("adjective", "দুঃখিত", "বিষণ্ণ", "Feeling or showing sorrow; unhappy.", None, [
            ("The ending of the story made everyone sad.", "গল্পের সমাপ্তি সবাইকে দুঃখিত করেছিল।"),
        ]),
    ], ["unhappy", "sorrowful"], ["happy", "cheerful"]),

    ("easy", 235, "/ˈiːzi/", "/ˈiːzi/", "ইজি", [
        ("adjective", "সহজ", "সরল", "Achieved without great effort; presenting few difficulties.", None, [
            ("The first section of the test was easy.", "পরীক্ষার প্রথম অংশটি সহজ ছিল।"),
        ]),
    ], ["simple", "effortless"], ["difficult", "hard"]),

    ("difficult", 350, "/ˈdɪfɪkəlt/", "/ˈdɪfɪkəlt/", "ডিফিকাল্ট", [
        ("adjective", "কঠিন", "দুষ্কর", "Needing much effort or skill to accomplish, deal with, or understand.", None, [
            ("Learning a new skill is difficult at first.", "নতুন কোনো দক্ষতা শেখা শুরুতে কঠিন লাগে।"),
        ]),
    ], ["hard", "challenging"], ["easy", "simple"]),

    ("important", 178, "/ɪmˈpɔːrtənt/", "/ɪmˈpɔːtənt/", "ইম্পর্ট্যান্ট", [
        ("adjective", "গুরুত্বপূর্ণ", "জরুরি", "Of great significance or value.", None, [
            ("Honesty is an important quality in a leader.", "সততা একজন নেতার গুরুত্বপূর্ণ গুণ।"),
        ]),
    ], ["significant", "essential", "vital"], ["trivial"]),

    ("simple", 330, "/ˈsɪmpəl/", "/ˈsɪmpəl/", "সিম্পল", [
        ("adjective", "সরল", "সাধারণ", "Easily understood or done; presenting no difficulty; plain.", None, [
            ("Keep the design clean and simple.", "নকশাটি পরিচ্ছন্ন এবং সরল রাখো।"),
        ]),
    ], ["easy", "plain", "clear"], ["complex", "difficult"]),

    ("clear", 225, "/klɪr/", "/klɪə/", "ক্লিয়ার", [
        ("adjective", "পরিষ্কার", "স্পষ্ট", "Easy to perceive, understand, or interpret; transparent.", None, [
            ("Her explanation was completely clear.", "তার ব্যাখ্যাটি সম্পূর্ণ স্পষ্ট ছিল।"),
        ]),
    ], ["plain", "obvious", "transparent"], ["unclear", "vague"]),

    ("true", 200, "/truː/", "/truː/", "ট্রু", [
        ("adjective", "সত্য", "যথার্থ", "In accordance with fact or reality.", None, [
            ("Is this story really true?", "এই গল্পটি কি সত্যিই সত্য?"),
        ]),
    ], ["accurate", "genuine"], ["false"]),

    ("false", 620, "/fɔːls/", "/fɔːls/", "ফলস", [
        ("adjective", "মিথ্যা", "ভুল", "Not according with truth or fact; incorrect.", None, [
            ("Never spread false rumors online.", "অনলাইনে কখনো মিথ্যা গুজব ছড়িও না।"),
        ]),
    ], ["untrue", "incorrect"], ["true"]),

    ("new", 48, "/nuː/", "/njuː/", "নিউ", [
        ("adjective", "নতুন", "নবীন", "Produced, introduced, or discovered recently.", None, [
            ("We started a new project this month.", "আমরা এই মাসে একটি নতুন প্রকল্প শুরু করেছি।"),
        ]),
    ], ["fresh", "modern"], ["old"]),

    ("old", 92, "/oʊld/", "/əʊld/", "ওল্ড", [
        ("adjective", "পুরোনো", "বয়স্ক", "Having lived for a long time; no longer young or new.", None, [
            ("This old bridge was built a century ago.", "এই পুরোনো সেতুটি এক শতাব্দী আগে নির্মিত হয়েছিল।"),
        ]),
    ], ["ancient", "elderly"], ["new", "young"]),

    ("young", 188, "/jʌŋ/", "/jʌŋ/", "ইয়াং", [
        ("adjective", "তরুণ", "কনিষ্ঠ", "Having lived or existed for only a short time.", None, [
            ("Many young engineers joined the workshop.", "অনেক তরুণ প্রকৌশলী কর্মশালায় যোগ দিয়েছেন।"),
        ]),
    ], ["youthful"], ["old"]),

    ("strong", 270, "/strɔːŋ/", "/strɒŋ/", "স্ট্রং", [
        ("adjective", "শক্তিশালী", "দৃঢ়", "Having the power to move heavy weights or withstand great force.", None, [
            ("A strong wind blew across the field.", "মাঠের ওপর দিয়ে প্রবল বাতাস বয়ে গেল।"),
        ]),
    ], ["powerful", "sturdy"], ["weak"]),

    ("weak", 540, "/wiːk/", "/wiːk/", "উইক", [
        ("adjective", "দুর্বল", "ক্ষীণ", "Lacking the power to perform physically demanding tasks; fragile.", None, [
            ("He felt weak after the fever.", "জ্বরের পর সে দুর্বল অনুভব করছিল।"),
        ]),
    ], ["feeble", "fragile"], ["strong"]),

    ("clean", 390, "/kliːn/", "/kliːn/", "ক্লিন", [
        ("adjective", "পরিষ্কার", "পরিচ্ছন্ন", "Free from dirt, marks, or stains.", None, [
            ("Keep your desk clean and organized.", "তোমার টেবিল পরিষ্কার এবং গোছানো রাখো।"),
        ]),
        ("verb", "পরিষ্কার করা", None, "To make something free of dirt or mess.", None, [
            ("We cleaned the classroom after the event.", "অনুষ্ঠানের পর আমরা শ্রেণিকক্ষ পরিষ্কার করেছি।"),
        ]),
    ], ["tidy", "pure"], ["dirty"]),

    ("dirty", 780, "/ˈdɜːrti/", "/ˈdɜːti/", "ডার্টি", [
        ("adjective", "নোংরা", "ময়লা", "Covered or marked with an unclean substance.", None, [
            ("Wash your hands if they are dirty.", "হাত ময়লা হলে ধুয়ে নাও।"),
        ]),
    ], ["unclean", "messy"], ["clean"]),

    ("light", 198, "/laɪt/", "/laɪt/", "লাইট", [
        ("noun", "আলো", "আলোক", "The natural agent that stimulates sight and makes things visible.", None, [
            ("Morning light filled the whole room.", "সকালের আলো পুরো ঘর ভরিয়ে দিল।"),
        ]),
        ("adjective", "হালকা", None, "Of little weight; not heavy.", None, [
            ("This backpack is surprisingly light.", "এই ব্যাকপ্যাকটি আশ্চর্যজনকভাবে হালকা।"),
        ]),
    ], ["bright", "lightweight"], ["dark", "heavy"]),

    ("dark", 360, "/dɑːrk/", "/dɑːk/", "ডার্ক", [
        ("adjective", "অন্ধকার", "গাঢ়", "With little or no light; of a deep color.", None, [
            ("It gets dark early in winter.", "শীতকালে তাড়াতাড়ি অন্ধকার হয়ে যায়।"),
        ]),
    ], ["dim", "shadowy"], ["light", "bright"]),

    ("hot", 315, "/hɑːt/", "/hɒt/", "হট", [
        ("adjective", "গরম", "উষ্ণ", "Having a high degree of heat or a high temperature.", None, [
            ("Summer afternoons are very hot here.", "এখানে গ্রীষ্মের দুপুরগুলো খুব গরম হয়।"),
        ]),
    ], ["warm", "boiling"], ["cold", "cool"]),

    ("cold", 285, "/koʊld/", "/kəʊld/", "কোল্ড", [
        ("adjective", "ঠান্ডা", "শীতল", "Of or at a low or relatively low temperature.", None, [
            ("Wear a sweater; it is cold outside.", "সোয়েটার পরো; বাইরে ঠান্ডা।"),
        ]),
    ], ["chilly", "cool"], ["hot", "warm"]),

    ("money", 142, "/ˈmʌni/", "/ˈmʌni/", "মানি", [
        ("noun", "টাকা", "অর্থ", "A current medium of exchange in the form of coins and banknotes.", None, [
            ("Save some money for emergencies.", "জরুরি প্রয়োজনের জন্য কিছু টাকা জমিয়ে রাখো।"),
        ]),
    ], ["cash", "currency"], []),

    ("health", 255, "/hɛlθ/", "/helθ/", "হেলথ", [
        ("noun", "স্বাস্থ্য", "সুস্থতা", "The state of being free from illness or injury.", None, [
            ("Regular exercise is essential for good health.", "সুস্বাস্থ্যের জন্য নিয়মিত ব্যায়াম অপরিহার্য।"),
        ]),
    ], ["wellness", "fitness"], ["illness"]),

    ("peace", 470, "/piːs/", "/piːs/", "পিস", [
        ("noun", "শান্তি", "নিরবতা", "Freedom from disturbance; tranquility; absence of war.", None, [
            ("Everyone hopes to live in peace.", "সবাই শান্তিতে বসবাস করতে চায়।"),
        ]),
    ], ["calm", "harmony"], ["war", "conflict"]),

    ("hope", 268, "/hoʊp/", "/həʊp/", "হোপ", [
        ("noun", "আশা", "প্রত্যাশা", "A feeling of expectation and desire for a certain thing to happen.", None, [
            ("Never lose hope during difficult times.", "কঠিন সময়ে কখনো আশা হারিও না।"),
        ]),
        ("verb", "আশা করা", None, "To want something to happen or be the case.", None, [
            ("I hope you recover soon.", "আমি আশা করি তুমি শীঘ্রই সুস্থ হয়ে উঠবে।"),
        ]),
    ], ["optimism", "wish"], ["despair"]),

    ("love", 128, "/lʌv/", "/lʌv/", "লাভ", [
        ("noun", "ভালোবাসা", "প্রেম", "An intense feeling of deep affection.", None, [
            ("Her love for music began in childhood.", "সংগীতের প্রতি তার ভালোবাসা শৈশব থেকেই শুরু হয়েছিল।"),
        ]),
        ("verb", "ভালোবাসা", None, "To feel deep affection or great enjoyment for.", None, [
            ("They love reading poetry together.", "তারা একসাথে কবিতা পড়তে ভালোবাসে।"),
        ]),
    ], ["affection", "care"], ["hate"]),

    ("kind", 218, "/kaɪnd/", "/kaɪnd/", "কাইন্ড", [
        ("adjective", "দয়ালু", "সদয়", "Having or showing a friendly, generous, and considerate nature.", None, [
            ("It was very kind of you to wait for us.", "আমাদের জন্য অপেক্ষা করাটা তোমার খুব উদারতা ছিল।"),
        ]),
        ("noun", "ধরন", "প্রকার", "A group of people or things having similar characteristics.", None, [
            ("What kind of books do you enjoy?", "তুমি কোন ধরনের বই পছন্দ করো?"),
        ]),
    ], ["gentle", "generous", "type"], ["cruel"]),

    ("truth", 435, "/truːθ/", "/truːθ/", "ট্রুথ", [
        ("noun", "সত্য", "সত্যতা", "The quality or state of being in accordance with fact or reality.", None, [
            ("Always have the courage to speak the truth.", "সবসময় সত্য বলার সাহস রাখো।"),
        ]),
    ], ["fact", "honesty"], ["lie"]),

    ("dream", 480, "/driːm/", "/driːm/", "ড্রিম", [
        ("noun", "স্বপ্ন", "আকাঙ্ক্ষা", "A series of thoughts or images occurring during sleep; a cherished aspiration.", None, [
            ("Her dream is to become a doctor.", "তার স্বপ্ন একজন চিকিৎসক হওয়া।"),
        ]),
        ("verb", "স্বপ্ন দেখা", None, "To experience dreams during sleep; to indulge in an ambition.", None, [
            ("He dreamed of traveling across the country.", "সে সারাদেশ ভ্রমণের স্বপ্ন দেখত।"),
        ]),
    ], ["vision", "aspiration"], []),

    ("mind", 222, "/maɪnd/", "/maɪnd/", "মাইন্ড", [
        ("noun", "মন", "বুদ্ধি", "The element of a person that enables them to think, feel, and be aware.", None, [
            ("A calm mind solves problems better.", "শান্ত মন সমস্যার ভালো সমাধান করতে পারে।"),
        ]),
    ], ["intellect", "spirit"], []),

    ("heart", 242, "/hɑːrt/", "/hɑːt/", "হার্ট", [
        ("noun", "হৃদয়", "হৃৎপিণ্ড", "The organ that pumps blood; the center of emotion and affection.", None, [
            ("She thanked him from the bottom of her heart.", "তিনি অন্তরের অন্তস্তল থেকে তাকে ধন্যবাদ জানালেন।"),
        ]),
    ], ["core", "spirit"], []),

    ("hand", 98, "/hænd/", "/hænd/", "হ্যান্ড", [
        ("noun", "হাত", "হস্ত", "The end part of a person's arm beyond the wrist.", None, [
            ("Raise your hand if you know the answer.", "উত্তর জানলে হাত তোলো।"),
        ]),
    ], ["palm"], []),

    ("eye", 168, "/aɪ/", "/aɪ/", "আই", [
        ("noun", "চোখ", "নয়ন", "Each of a pair of globular organs of sight in the head.", None, [
            ("Rest your eyes after looking at a screen.", "স্ক্রিনের দিকে তাকানোর পর চোখকে বিশ্রাম দাও।"),
        ]),
    ], ["vision"], []),

    ("road", 325, "/roʊd/", "/rəʊd/", "রোড", [
        ("noun", "রাস্তা", "সড়ক", "A wide way leading from one place to another for vehicles and pedestrians.", None, [
            ("This road leads directly to the riverfront.", "এই রাস্তাটি সরাসরি নদীর পাড়ে চলে গেছে।"),
        ]),
    ], ["street", "path", "route"], []),

    ("city", 172, "/ˈsɪti/", "/ˈsɪti/", "সিটি", [
        ("noun", "শহর", "নগর", "A large town with dense population and civic administration.", None, [
            ("Chattogram is a major port city.", "চট্টগ্রাম একটি প্রধান বন্দর শহর।"),
        ]),
    ], ["town", "metropolis"], ["village"]),

    ("village", 640, "/ˈvɪlɪdʒ/", "/ˈvɪlɪdʒ/", "ভিলেজ", [
        ("noun", "গ্রাম", "পল্লী", "A group of houses and associated buildings situated in a rural area.", None, [
            ("My grandparents live in a quiet green village.", "আমার দাদা-দাদি একটি শান্ত সবুজ গ্রামে থাকেন।"),
        ]),
    ], ["hamlet"], ["city"]),

    ("river", 510, "/ˈrɪvər/", "/ˈrɪvə/", "রিভার", [
        ("noun", "নদী", "নদ", "A large natural stream of water flowing in a channel to the sea or a lake.", None, [
            ("Boats sail across the river at sunrise.", "সূর্যোদয়ের সময় নৌকাগুলো নদী পার হয়।"),
        ]),
    ], ["stream"], []),

    ("tree", 370, "/triː/", "/triː/", "ট্রি", [
        ("noun", "গাছ", "বৃক্ষ", "A woody perennial plant with a single main stem or trunk.", None, [
            ("They planted a mango tree in the courtyard.", "তারা উঠোনে একটি আম গাছ লাগিয়েছে।"),
        ]),
    ], ["plant"], []),

    ("rain", 520, "/reɪn/", "/reɪn/", "রেইন", [
        ("noun", "বৃষ্টি", "বর্ষণ", "Moisture condensed from the atmosphere that falls visibly in drops.", None, [
            ("Heavy rain cooled the entire city.", "ভারী বৃষ্টি পুরো শহরকে ঠান্ডা করে দিল।"),
        ]),
        ("verb", "বৃষ্টি হওয়া", None, "For rain to fall.", None, [
            ("It rained steadily throughout the afternoon.", "বিকেল জুড়ে একটানা বৃষ্টি হয়েছে।"),
        ]),
    ], ["shower", "downpour"], []),

    ("sun", 380, "/sʌn/", "/sʌn/", "সান", [
        ("noun", "সূর্য", "রবি", "The star around which the earth orbits, providing light and warmth.", None, [
            ("The sun rises in the east.", "সূর্য পূর্ব দিকে উদিত হয়।"),
        ]),
    ], ["star"], []),

    ("sky", 590, "/skaɪ/", "/skaɪ/", "স্কাই", [
        ("noun", "আকাশ", "গগন", "The region of the atmosphere and outer space seen from the earth.", None, [
            ("White clouds drifted across the blue sky.", "নীল আকাশে সাদা মেঘ ভেসে বেড়াচ্ছিল।"),
        ]),
    ], ["heavens"], []),

    ("music", 262, "/ˈmjuːzɪk/", "/ˈmjuːzɪk/", "মিউজিক", [
        ("noun", "সংগীত", "গানবাজনা", "Vocal or instrumental sounds combined to produce beauty of form and harmony.", None, [
            ("Soft music helps me relax after work.", "মৃদু সংগীত কাজের পর আমাকে শান্ত হতে সাহায্য করে।"),
        ]),
    ], ["melody", "song"], []),

    ("story", 212, "/ˈstɔːri/", "/ˈstɔːri/", "স্টোরি", [
        ("noun", "গল্প", "কাহিনি", "An account of imaginary or real people and events told for entertainment.", None, [
            ("Grandmother told us a folk story.", "দাদি আমাদের একটি লোকগল্প শোনালেন।"),
        ]),
    ], ["tale", "narrative"], []),

    ("plan", 232, "/plæn/", "/plæn/", "প্ল্যান", [
        ("noun", "পরিকল্পনা", "ছক", "A detailed proposal for doing or achieving something.", None, [
            ("We need a clear plan before starting.", "শুরু করার আগে আমাদের একটি স্পষ্ট পরিকল্পনা দরকার।"),
        ]),
        ("verb", "পরিকল্পনা করা", None, "To decide on and arrange in advance.", None, [
            ("They are planning a trip to Sylhet.", "তারা সিলেটে ভ্রমণের পরিকল্পনা করছে।"),
        ]),
    ], ["strategy", "scheme"], []),

    ("change", 148, "/tʃeɪndʒ/", "/tʃeɪndʒ/", "চেঞ্জ", [
        ("verb", "পরিবর্তন করা", "বদলানো", "To make or become different.", None, [
            ("Technology has changed how we communicate.", "প্রযুক্তি আমাদের যোগাযোগের ধরন বদলে দিয়েছে।"),
        ]),
        ("noun", "পরিবর্তন", None, "An act or process through which something becomes different.", None, [
            ("Positive change takes patience.", "ইতিবাচক পরিবর্তনের জন্য ধৈর্য লাগে।"),
        ]),
    ], ["alter", "modify", "shift"], ["keep"]),

    ("create", 300, "/kriˈeɪt/", "/kriˈeɪt/", "ক্রিয়েট", [
        ("verb", "সৃষ্টি করা", "তৈরি করা", "To bring something into existence.", None, [
            ("She created a helpful study guide.", "সে একটি উপকারী অধ্যয়ন নির্দেশিকা তৈরি করেছে।"),
        ]),
    ], ["make", "design", "produce"], ["destroy"]),

    ("build", 292, "/bɪld/", "/bɪld/", "বিল্ড", [
        ("verb", "নির্মাণ করা", "গড়ে তোলা", "To construct something by putting parts or material together.", None, [
            ("Trust takes years to build.", "বিশ্বাস গড়ে তুলতে বছরের পর বছর লাগে।"),
        ]),
    ], ["construct", "create"], ["destroy"]),
]
