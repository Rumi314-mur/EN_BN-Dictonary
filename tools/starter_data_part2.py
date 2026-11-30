"""Starter dataset Part 2 (110 learner/academic/exam English entries, freq_rank 1510..4950).

All entries in this file fall within freq_rank 1500..5000 and include examples so
Word of the Day has a substantial deterministic pool right out of the box.
Every entry is tagged source='starter_curated' and review_status=0 until reviewed.
"""

STARTER_ENTRIES_PART2 = [
    ("achieve", 1520, "/əˈtʃiːv/", "/əˈtʃiːv/", "অ্যাচিভ", [
        ("verb", "অর্জন করা", "সফলভাবে সম্পন্ন করা", "To successfully reach a desired objective or result by effort.", None, [
            ("Consistent practice helped her achieve her goal.", "নিয়মিত অনুশীলন তাকে তার লক্ষ্য অর্জনে সাহায্য করেছে।"),
        ]),
    ], ["accomplish", "attain"], ["fail"]),

    ("adapt", 1840, "/əˈdæpt/", "/əˈdæpt/", "অ্যাডাপ্ট", [
        ("verb", "খাপ খাইয়ে নেওয়া", "অভিযোজিত হওয়া", "To become adjusted to new conditions or modify for a new use.", None, [
            ("It takes time to adapt to a new city.", "নতুন শহরের সাথে খাপ খাইয়ে নিতে সময় লাগে।"),
        ]),
    ], ["adjust", "modify"], []),

    ("adequate", 2150, "/ˈædɪkwət/", "/ˈædɪkwət/", "অ্যাডিকুয়েট", [
        ("adjective", "পর্যাপ্ত", "যথেষ্ট", "Satisfactory or acceptable in quality or quantity.", None, [
            ("Make sure you get adequate rest before the exam.", "পরীক্ষার আগে পর্যাপ্ত বিশ্রাম নেওয়া নিশ্চিত করো।"),
        ]),
    ], ["sufficient", "enough"], ["insufficient"]),

    ("admire", 2210, "/ədˈmaɪər/", "/ədˈmaɪə/", "অ্যাডমায়ার", [
        ("verb", "প্রশংসা করা", "শ্রদ্ধা করা", "To regard with respect or warm approval.", None, [
            ("I deeply admire her dedication to teaching.", "শিক্ষকতার প্রতি তার নিষ্ঠাকে আমি গভীরভাবে প্রশংসা করি।"),
        ]),
    ], ["respect", "praise"], ["despise"]),

    ("advice", 1560, "/ədˈvaɪs/", "/ədˈvaɪs/", "অ্যাডভাইস", [
        ("noun", "উপদেশ", "পরামর্শ", "Guidance or recommendations offered regarding prudent future action.", None, [
            ("Thank you for your practical advice.", "তোমার বাস্তবসম্মত পরামর্শের জন্য ধন্যবাদ।"),
        ]),
    ], ["guidance", "counsel"], []),

    ("affect", 1590, "/əˈfɛkt/", "/əˈfekt/", "অ্যাফেক্ট", [
        ("verb", "প্রভাবিত করা", None, "To have an effect on; make a difference to.", None, [
            ("Lack of sleep can affect your concentration.", "ঘুমের অভাব তোমার মনোযোগকে প্রভাবিত করতে পারে।"),
        ]),
    ], ["influence", "impact"], []),

    ("afford", 1710, "/əˈfɔːrd/", "/əˈfɔːd/", "অ্যাফোর্ড", [
        ("verb", "সামর্থ্য থাকা", "ব্যয় বহন করা", "To have enough money or time to pay for or spare something.", None, [
            ("We cannot afford to waste any more time.", "আমাদের আর সময় নষ্ট করার সামর্থ্য নেই।"),
        ]),
    ], ["manage"], []),

    ("ambition", 2430, "/æmˈbɪʃən/", "/æmˈbɪʃən/", "অ্যাম্বিশন", [
        ("noun", "উচ্চাকাঙ্ক্ষা", "লক্ষ্য", "A strong desire to do or achieve something requiring determination.", None, [
            ("His ambition is to build affordable software.", "তার উচ্চাকাঙ্ক্ষা হলো সাশ্রয়ী সফটওয়্যার তৈরি করা।"),
        ]),
    ], ["aspiration", "goal"], []),

    ("analyze", 1680, "/ˈænəlaɪz/", "/ˈænəlaɪz/", "অ্যানালাইজ", [
        ("verb", "বিশ্লেষণ করা", None, "To examine methodically and in detail for explanation and interpretation.", None, [
            ("Let us analyze the data before deciding.", "সিদ্ধান্ত নেওয়ার আগে চলো তথ্যগুলো বিশ্লেষণ করি।"),
        ]),
    ], ["examine", "study"], []),

    ("ancient", 1920, "/ˈeɪnʃənt/", "/ˈeɪnʃənt/", "এইনশেন্ট", [
        ("adjective", "প্রাচীন", "অতি পুরোনো", "Belonging to the very distant past and no longer in existence.", None, [
            ("Archaeologists uncovered an ancient clay vessel.", "প্রত্নতাত্ত্বিকেরা একটি প্রাচীন মাটির পাত্র আবিষ্কার করেছেন।"),
        ]),
    ], ["old", "historic"], ["modern", "new"]),

    ("anxious", 2310, "/ˈæŋkʃəs/", "/ˈæŋkʃəs/", "অ্যাংশাস", [
        ("adjective", "উদ্বিগ্ন", "চিন্তিত", "Experiencing worry, unease, or nervousness about an uncertain outcome.", None, [
            ("She felt anxious while waiting for the results.", "ফলাফলের অপেক্ষায় থাকতে থাকতে সে উদ্বিগ্ন বোধ করছিল।"),
        ]),
    ], ["worried", "nervous"], ["calm"]),

    ("apparent", 2040, "/əˈpærənt/", "/əˈpærənt/", "অ্যাপ্যারেন্ট", [
        ("adjective", "স্পষ্ট", "প্রতীয়মান", "Clearly visible or understood; obvious.", None, [
            ("His enthusiasm was immediately apparent.", "তার আগ্রহ তাৎক্ষণিকভাবে স্পষ্ট ছিল।"),
        ]),
    ], ["obvious", "clear"], ["hidden"]),

    ("appreciate", 1640, "/əˈpriːʃieɪt/", "/əˈpriːʃieɪt/", "অ্যাপ্রিশিয়েট", [
        ("verb", "মূল্যায়ন করা", "কৃতজ্ঞতা প্রকাশ করা", "To recognize the full worth of; to be grateful for.", None, [
            ("We truly appreciate your patience.", "আমরা তোমার ধৈর্যের প্রতি আন্তরিকভাবে কৃতজ্ঞ।"),
        ]),
    ], ["value", "admire"], ["ignore"]),

    ("approach", 1540, "/əˈproʊtʃ/", "/əˈprəʊtʃ/", "অ্যাপ্রোচ", [
        ("verb", "কাছে আসা", "অগ্রসর হওয়া", "To come near or nearer to in distance or time.", None, [
            ("Final exams are approaching quickly.", "চূড়ান্ত পরীক্ষা দ্রুত এগিয়ে আসছে।"),
        ]),
        ("noun", "পদ্ধতি", "দৃষ্টিভঙ্গি", "A way of dealing with a situation or problem.", None, [
            ("We need a practical approach to this task.", "এই কাজের জন্য আমাদের একটি বাস্তবসম্মত পদ্ধতি দরকার।"),
        ]),
    ], ["method", "near"], []),

    ("appropriate", 1730, "/əˈproʊpriət/", "/əˈprəʊpriət/", "অ্যাপ্রোপ্রিয়েট", [
        ("adjective", "উপযুক্ত", "যথাযথ", "Suitable or proper in the circumstances.", None, [
            ("Choose an appropriate title for your essay.", "তোমার রচনার জন্য একটি উপযুক্ত শিরোনাম বেছে নাও।"),
        ]),
    ], ["suitable", "fitting"], ["inappropriate"]),

    ("argument", 1610, "/ˈɑːrɡjumənt/", "/ˈɑːɡjumənt/", "আর্গুমেন্ট", [
        ("noun", "যুক্তি", "তর্ক", "A reason or set of reasons given in support of an idea; an exchange of opposite views.", None, [
            ("She presented a convincing argument.", "তিনি একটি বিশ্বাসযোগ্য যুক্তি উপস্থাপন করেছেন।"),
        ]),
    ], ["debate", "reasoning"], ["agreement"]),

    ("arrange", 1890, "/əˈreɪndʒ/", "/əˈreɪndʒ/", "অ্যারেঞ্জ", [
        ("verb", "সাজানো", "ব্যবস্থা করা", "To put things in a neat or required order; to organize.", None, [
            ("He arranged the books alphabetically.", "তিনি বইগুলো বর্ণানুক্রমে সাজিয়ে রাখলেন।"),
        ]),
    ], ["organize", "prepare"], []),

    ("assist", 2080, "/əˈsɪst/", "/əˈsɪst/", "অ্যাসিস্ট", [
        ("verb", "সহায়তা করা", "সাহায্য করা", "To help someone, typically by doing a share of the work.", "formal", [
            ("Volunteers assisted visitors at the entrance.", "স্বেচ্ছাসেবকেরা প্রবেশপথে দর্শনার্থীদের সহায়তা করেছেন।"),
        ]),
    ], ["help", "support"], ["hinder"]),

    ("assume", 1670, "/əˈsuːm/", "/əˈsjuːm/", "অ্যাসিউম", [
        ("verb", "অনুমান করা", "ধরে নেওয়া", "To suppose to be the case without proof.", None, [
            ("Do not assume the answer without checking.", "যাচাই না করে উত্তর ধরে নিও না।"),
        ]),
    ], ["suppose", "presume"], []),

    ("attempt", 1620, "/əˈtɛmpt/", "/əˈtempt/", "অ্যাটেম্পট", [
        ("verb", "চেষ্টা করা", "প্রয়াস চালানো", "To make an effort to achieve or complete something difficult.", None, [
            ("He attempted to solve the puzzle in five minutes.", "সে পাঁচ মিনিটে ধাঁধাটি সমাধান করার চেষ্টা করেছিল।"),
        ]),
        ("noun", "প্রচেষ্টা", None, "An effort to achieve something.", None, [
            ("Her second attempt succeeded.", "তার দ্বিতীয় প্রচেষ্টা সফল হয়েছে।"),
        ]),
    ], ["try", "effort"], []),

    ("attitude", 1810, "/ˈætɪtuːd/", "/ˈætɪtjuːd/", "অ্যাটিটিউড", [
        ("noun", "মনোভাব", "দৃষ্টিভঙ্গি", "A settled way of thinking or feeling about something.", None, [
            ("A positive attitude makes teamwork enjoyable.", "ইতিবাচক মনোভাব দলগত কাজকে আনন্দদায়ক করে।"),
        ]),
    ], ["mindset", "outlook"], []),

    ("authentic", 3120, "/ɔːˈθɛntɪk/", "/ɔːˈθentɪk/", "অথেনটিক", [
        ("adjective", "খাঁটি", "প্রকৃত", "Of undisputed origin and not a copy; genuine.", None, [
            ("Verify that the certificate is authentic.", "সনদপত্রটি আসল কিনা যাচাই করো।"),
        ]),
    ], ["genuine", "real"], ["false"]),

    ("balance", 1580, "/ˈbæləns/", "/ˈbæləns/", "ব্যালেন্স", [
        ("noun", "ভারসাম্য", "সমতা", "An even distribution of weight or elements enabling stability.", None, [
            ("Try to keep a healthy balance between study and rest.", "পড়াশোনা ও বিশ্রামের মধ্যে সুস্থ ভারসাম্য রাখার চেষ্টা করো।"),
        ]),
    ], ["stability", "equilibrium"], []),

    ("barrier", 2490, "/ˈbæriər/", "/ˈbæriə/", "ব্যারিয়ার", [
        ("noun", "বাধা", "প্রতিবন্ধক", "An obstacle that prevents movement, access, or progress.", None, [
            ("Language should never be a barrier to learning.", "ভাষা কখনোই শেখার পথে বাধা হওয়া উচিত নয়।"),
        ]),
    ], ["obstacle", "hurdle"], []),

    ("benefit", 1530, "/ˈbɛnɪfɪt/", "/ˈbenɪfɪt/", "বেনিফিট", [
        ("noun", "উপকার", "সুবিধা", "An advantage or profit gained from something.", None, [
            ("Daily walking has many health benefits.", "প্রতিদিন হাঁটার অনেক স্বাস্থ্য উপকারিতা রয়েছে।"),
        ]),
    ], ["advantage", "gain"], ["harm"]),

    ("brief", 2110, "/briːf/", "/briːf/", "ব্রিফ", [
        ("adjective", "সংক্ষিপ্ত", "স্বল্পস্থায়ী", "Of short duration; concise in expression.", None, [
            ("Please give a brief summary of the chapter.", "দয়া করে অধ্যায়টির একটি সংক্ষিপ্ত সারসংক্ষেপ দাও।"),
        ]),
    ], ["short", "concise"], ["lengthy"]),

    ("brilliant", 2290, "/ˈbrɪljənt/", "/ˈbrɪljənt/", "ব্রিলিয়ান্ট", [
        ("adjective", "মেধাবী", "উজ্জ্বল", "Exceptionally clever or talented; very bright.", None, [
            ("She came up with a brilliant solution.", "সে একটি চমৎকার সমাধান বের করেছে।"),
        ]),
    ], ["bright", "clever", "outstanding"], ["dull"]),

    ("calm", 2050, "/kɑːm/", "/kɑːm/", "কাম", [
        ("adjective", "শান্ত", "স্থির", "Not showing or feeling nervousness, anger, or strong emotion.", None, [
            ("Stay calm during an emergency.", "জরুরি অবস্থায় শান্ত থাকো।"),
        ]),
    ], ["peaceful", "serene"], ["anxious"]),

    ("capable", 2180, "/ˈkeɪpəbəl/", "/ˈkeɪpəbəl/", "কেপেবল", [
        ("adjective", "সক্ষম", "দক্ষ", "Having the ability, fitness, or quality necessary to do something.", None, [
            ("She is fully capable of leading the team.", "তিনি দলটি নেতৃত্ব দিতে সম্পূর্ণ সক্ষম।"),
        ]),
    ], ["able", "competent"], ["incapable"]),

    ("cautious", 3340, "/ˈkɔːʃəs/", "/ˈkɔːʃəs/", "কশাস", [
        ("adjective", "সতর্ক", "সাবধানী", "Careful to avoid potential problems or dangers.", None, [
            ("Be cautious when crossing the busy street.", "ব্যস্ত রাস্তা পার হওয়ার সময় সতর্ক থেকো।"),
        ]),
    ], ["careful", "prudent"], ["reckless"]),

    ("challenge", 1550, "/ˈtʃælɪndʒ/", "/ˈtʃælɪndʒ/", "চ্যালেঞ্জ", [
        ("noun", "চ্যালেঞ্জ", "কঠিন পরীক্ষা", "A demanding task or situation that tests someone's abilities.", None, [
            ("Every challenge is a chance to grow.", "প্রতিটি চ্যালেঞ্জ নিজেকে গড়ে তোলার একটি সুযোগ।"),
        ]),
    ], ["difficulty", "test"], []),

    ("clarify", 2890, "/ˈklærəfaɪ/", "/ˈklærəfaɪ/", "ক্ল্যারিফাই", [
        ("verb", "স্পষ্ট করা", "ব্যাখ্যা করা", "To make a statement or situation less confused and more comprehensible.", None, [
            ("Could you clarify the second point?", "তুমি কি দ্বিতীয় বিষয়টি একটু স্পষ্ট করতে পারবে?"),
        ]),
    ], ["explain", "illuminate"], ["confuse"]),

    ("collaborate", 3410, "/kəˈlæbəreɪt/", "/kəˈlæbəreɪt/", "কোলাবরেট", [
        ("verb", "সহযোগিতা করা", "একসাথে কাজ করা", "To work jointly on an activity or project.", None, [
            ("Students collaborated to design the science poster.", "শিক্ষার্থীরা একসাথে কাজ করে বিজ্ঞানের পোস্টার তৈরি করেছে।"),
        ]),
    ], ["cooperate", "partner"], []),

    ("commit", 1860, "/kəˈmɪt/", "/kəˈmɪt/", "কমিট", [
        ("verb", "প্রতিশ্রুতিবদ্ধ হওয়া", "সংঘটিত করা", "To pledge or bind oneself to a course of action.", None, [
            ("He committed to practicing English for thirty minutes daily.", "সে প্রতিদিন ত্রিশ মিনিট ইংরেজি অনুশীলনের প্রতিশ্রুতি দিয়েছে।"),
        ]),
    ], ["dedicate", "pledge"], []),

    ("compare", 1630, "/kəmˈpɛr/", "/kəmˈpeə/", "কম্পেয়ার", [
        ("verb", "তুলনা করা", None, "To estimate, measure, or note the similarity or dissimilarity between things.", None, [
            ("Compare the two options carefully before choosing.", "বেছে নেওয়ার আগে দুটি বিকল্প ভালোভাবে তুলনা করো।"),
        ]),
    ], ["contrast", "evaluate"], []),

    ("complex", 1690, "/kəmˈplɛks/", "/ˈkɒmpleks/", "কমপ্লেক্স", [
        ("adjective", "জটিল", "মিশ্র", "Consisting of many different and connected parts; not easy to analyze.", None, [
            ("Break complex problems into smaller steps.", "জটিল সমস্যাগুলোকে ছোট ছোট ধাপে ভাগ করে নাও।"),
        ]),
    ], ["complicated", "intricate"], ["simple"]),

    ("concentrate", 2380, "/ˈkɑːnsəntreɪt/", "/ˈkɒnsəntreɪt/", "কনসেন্ট্রেট", [
        ("verb", "মনোযোগ দেওয়া", "একাগ্র হওয়া", "To focus all one's attention on a particular object or activity.", None, [
            ("Turn off notifications so you can concentrate.", "নোটিফিকেশন বন্ধ রাখো যাতে তুমি মনোযোগ দিতে পারো।"),
        ]),
    ], ["focus"], []),

    ("conclude", 2240, "/kənˈkluːd/", "/kənˈkluːd/", "কনক্লুড", [
        ("verb", "উপসংহার টানা", "সমাপ্ত করা", "To bring to an end; to arrive at a judgment by reasoning.", None, [
            ("The report concluded that early preparation helps.", "প্রতিবেদনটি উপসংহার টেনেছে যে আগাম প্রস্তুতি সহায়ক।"),
        ]),
    ], ["finish", "deduce"], ["begin"]),

    ("confident", 2090, "/ˈkɑːnfɪdənt/", "/ˈkɒnfɪdənt/", "কনফিডেন্ট", [
        ("adjective", "আত্মবিশ্বাসী", "নিশ্চিত", "Feeling or showing certainty about something or oneself.", None, [
            ("Practice will make you more confident in interviews.", "অনুশীলন তোমাকে সাক্ষাৎকারে আরও আত্মবিশ্বাসী করবে।"),
        ]),
    ], ["assured", "certain"], ["anxious"]),

    ("confirm", 1830, "/kənˈfɜːrm/", "/kənˈfɜːm/", "কনফার্ম", [
        ("verb", "নিশ্চিত করা", "যাচাই করা", "To establish the truth or correctness of something.", None, [
            ("Please confirm your attendance by email.", "দয়া করে ইমেইলে তোমার উপস্থিতি নিশ্চিত করো।"),
        ]),
    ], ["verify", "validate"], ["deny"]),

    ("conflict", 1740, "/ˈkɑːnflɪkt/", "/ˈkɒnflɪkt/", "কনফ্লিক্ট", [
        ("noun", "দ্বন্দ্ব", "সংঘাত", "A serious disagreement or argument; a clash between opposing forces.", None, [
            ("Open dialogue helps resolve conflict peacefully.", "খোলামেলা আলোচনা শান্তিপূর্ণভাবে দ্বন্দ্ব মেটাতে সাহায্য করে।"),
        ]),
    ], ["dispute", "clash"], ["peace", "harmony"]),

    ("consistent", 2420, "/kənˈsɪstənt/", "/kənˈsɪstənt/", "কনসিস্টেন্ট", [
        ("adjective", "ধারাবাহিক", "সামঞ্জস্যপূর্ণ", "Acting or done in the same way over time; free from contradiction.", None, [
            ("Consistent study beats last-minute cramming.", "ধারাবাহিক পড়াশোনা শেষ মুহূর্তের মুখস্থ করার চেয়ে ভালো।"),
        ]),
    ], ["steady", "uniform"], ["inconsistent"]),

    ("contribute", 1980, "/kənˈtrɪbjuːt/", "/kənˈtrɪbjuːt/", "কন্ট্রিবিউট", [
        ("verb", "অবদান রাখা", "সাহায্য করা", "To give something in order to help achieve or provide something.", None, [
            ("Every team member contributed useful ideas.", "দলের প্রতিটি সদস্য উপকারী ধারণা দিয়ে অবদান রেখেছে।"),
        ]),
    ], ["donate", "add"], []),

    ("convenient", 2470, "/kənˈviːniənt/", "/kənˈviːniənt/", "কনভিনিয়েন্ট", [
        ("adjective", "সুবিধাজনক", "সহজলভ্য", "Fitting in well with a person's needs, activities, and plans.", None, [
            ("An offline dictionary is convenient while traveling.", "ভ্রমণের সময় অফলাইন অভিধান ব্যবহার করা খুব সুবিধাজনক।"),
        ]),
    ], ["handy", "practical"], ["inconvenient"]),

    ("convince", 2260, "/kənˈvɪns/", "/kənˈvɪns/", "কনভিন্স", [
        ("verb", "রাজি করানো", "বিশ্বাস করানো", "To cause someone to believe firmly in the truth of something.", None, [
            ("The evidence convinced the committee.", "প্রমাণগুলো কমিটিকে বিশ্বাস করিয়েছে।"),
        ]),
    ], ["persuade"], []),

    ("courage", 2520, "/ˈkɜːrɪdʒ/", "/ˈkʌrɪdʒ/", "কারেজ", [
        ("noun", "সাহস", "বীরত্ব", "The ability to do something that frightens one; strength in the face of adversity.", None, [
            ("It takes courage to admit a mistake.", "ভুল স্বীকার করতে সাহস লাগে।"),
        ]),
    ], ["bravery", "valor"], ["fear"]),

    ("creative", 1960, "/kriˈeɪtɪv/", "/kriˈeɪtɪv/", "ক্রিয়েটিভ", [
        ("adjective", "সৃজনশীল", "উদ্ভাবনী", "Relating to or involving the use of imagination or original ideas.", None, [
            ("She found a creative way to explain the concept.", "সে ধারণাটি বোঝানোর একটি সৃজনশীল উপায় খুঁজে পেয়েছে।"),
        ]),
    ], ["imaginative", "original"], []),

    ("crucial", 2230, "/ˈkruːʃəl/", "/ˈkruːʃəl/", "ক্রুশাল", [
        ("adjective", "অত্যন্ত গুরুত্বপূর্ণ", "নির্ণায়ক", "Decisive or critical, especially in the success or failure of something.", None, [
            ("Clear communication is crucial in any project.", "যেকোনো প্রকল্পে স্পষ্ট যোগাযোগ অত্যন্ত গুরুত্বপূর্ণ।"),
        ]),
    ], ["vital", "essential", "critical"], ["trivial"]),

    ("curious", 2360, "/ˈkjʊriəs/", "/ˈkjʊəriəs/", "কিউরিয়াস", [
        ("adjective", "কৌতূহলী", "জিজ্ঞাসু", "Eager to know or learn something.", None, [
            ("Curious learners ask great questions.", "কৌতূহলী শিক্ষার্থীরা দারুণ প্রশ্ন করে।"),
        ]),
    ], ["inquisitive", "eager"], ["indifferent"]),

    ("debate", 1950, "/dɪˈbeɪt/", "/dɪˈbeɪt/", "ডিবেট", [
        ("noun", "বিতর্ক", "আলোচনা", "A formal discussion on a particular topic in which opposing arguments are put forward.", None, [
            ("The university hosted a lively debate.", "বিশ্ববিদ্যালয়টি একটি প্রাণবন্ত বিতর্কের আয়োজন করেছিল।"),
        ]),
    ], ["discussion", "argument"], []),

    ("decline", 2140, "/dɪˈklaɪn/", "/dɪˈklaɪn/", "ডিক্লাইন", [
        ("verb", "হ্রাস পাওয়া", "প্রত্যাখ্যান করা", "To become smaller, fewer, or less; to politely refuse.", None, [
            ("He politely declined the invitation.", "তিনি ভদ্রভাবে আমন্ত্রণটি প্রত্যাখ্যান করলেন।"),
        ]),
    ], ["decrease", "refuse"], ["increase", "accept"]),

    ("dedicate", 2950, "/ˈdɛdɪkeɪt/", "/ˈdedɪkeɪt/", "ডেডিকেট", [
        ("verb", "উৎসর্গ করা", "নিবেদিত করা", "To devote time or effort to a particular task or purpose.", None, [
            ("She dedicated an hour each evening to reading.", "তিনি প্রতিদিন সন্ধ্যায় এক ঘণ্টা পড়ার জন্য উৎসর্গ করতেন।"),
        ]),
    ], ["devote", "commit"], []),

    ("demonstrate", 1910, "/ˈdɛmənstreɪt/", "/ˈdemənstreɪt/", "ডেমনস্ট্রেট", [
        ("verb", "প্রদর্শন করা", "প্রমাণ করা", "To clearly show the existence or truth of something by giving proof or evidence.", None, [
            ("The teacher demonstrated how the experiment works.", "শিক্ষক পরীক্ষাটি কীভাবে কাজ করে তা দেখিয়ে দিলেন।"),
        ]),
    ], ["show", "prove"], []),

    ("depend", 1650, "/dɪˈpɛnd/", "/dɪˈpend/", "ডিপেন্ড", [
        ("verb", "নির্ভর করা", None, "To be controlled or determined by; to rely on.", None, [
            ("Our picnic plans depend on the weather.", "আমাদের পিকনিকের পরিকল্পনা আবহাওয়ার ওপর নির্ভর করছে।"),
        ]),
    ], ["rely"], []),

    ("describe", 1570, "/dɪˈskraɪb/", "/dɪˈskraɪb/", "ডিসক্রাইব", [
        ("verb", "বর্ণনা করা", None, "To give an account in words of someone or something.", None, [
            ("Describe your hometown in five sentences.", "পাঁচটি বাক্যে তোমার নিজের শহরের বর্ণনা দাও।"),
        ]),
    ], ["explain", "depict"], []),

    ("deserve", 2060, "/dɪˈzɜːrv/", "/dɪˈzɜːv/", "ডিজার্ভ", [
        ("verb", "যোগ্য হওয়া", "প্রাপ্য হওয়া", "To do something or have qualities worthy of reward or recognition.", None, [
            ("After so much effort, you deserve a break.", "এত পরিশ্রমের পর তোমার একটি বিরতি প্রাপ্য।"),
        ]),
    ], ["earn", "merit"], []),

    ("determine", 1660, "/dɪˈtɜːrmɪn/", "/dɪˈtɜːmɪn/", "ডিটারমিন", [
        ("verb", "নির্ধারণ করা", "দৃঢ়সংকল্প হওয়া", "To cause something to occur in a particular way; to ascertain or decide.", None, [
            ("Tests help determine the exact cause of the issue.", "পরীক্ষা-নিরীক্ষা সমস্যার সঠিক কারণ নির্ধারণ করতে সাহায্য করে।"),
        ]),
    ], ["decide", "establish"], []),

    ("diligent", 4420, "/ˈdɪlɪdʒənt/", "/ˈdɪlɪdʒənt/", "ডিলিজেন্ট", [
        ("adjective", "পরিশ্রমী", "অধ্যবসায়ী", "Having or showing care and conscientiousness in one's work or duties.", None, [
            ("Diligent students review their notes regularly.", "পরিশ্রমী শিক্ষার্থীরা নিয়মিত তাদের নোট পুনরালোচনা করে।"),
        ]),
    ], ["hardworking", "thorough"], ["lazy"]),

    ("distinct", 2320, "/dɪˈstɪŋkt/", "/dɪˈstɪŋkt/", "ডিস্টিংক্ট", [
        ("adjective", "স্বতন্ত্র", "স্পষ্টভাবে ভিন্ন", "Recognizably different in nature from something else of a similar type.", None, [
            ("Each region has its own distinct dialect.", "প্রতিটি অঞ্চলের নিজস্ব স্বতন্ত্র উপভাষা রয়েছে।"),
        ]),
    ], ["separate", "clear"], ["similar"]),

    ("diverse", 2480, "/daɪˈvɜːrs/", "/daɪˈvɜːs/", "ডাইভার্স", [
        ("adjective", "বৈচিত্র্যময়", "বিভিন্ন", "Showing a great deal of variety; very different.", None, [
            ("The festival celebrated diverse cultural traditions.", "উৎসবটি বৈচিত্র্যময় সাংস্কৃতিক ঐতিহ্য উদযাপন করেছে।"),
        ]),
    ], ["varied", "assorted"], ["uniform"]),

    ("efficient", 2270, "/ɪˈfɪʃənt/", "/ɪˈfɪʃənt/", "এফিশিয়েন্ট", [
        ("adjective", "দক্ষ", "কার্যকর", "Achieving maximum productivity with minimum wasted effort or expense.", None, [
            ("An indexed search is fast and efficient.", "ইনডেক্স করা অনুসন্ধান দ্রুত এবং কার্যকর।"),
        ]),
    ], ["effective", "productive"], ["inefficient"]),

    ("eloquent", 4580, "/ˈɛləkwənt/", "/ˈeləkwənt/", "এলোকুয়েন্ট", [
        ("adjective", "বাগ্মী", "প্রাঞ্জল", "Fluent or persuasive in speaking or writing.", None, [
            ("She delivered an eloquent speech at graduation.", "তিনি সমাবর্তনে একটি প্রাঞ্জল ভাষণ দিয়েছেন।"),
        ]),
    ], ["articulate", "fluent"], []),

    ("emerge", 2070, "/ɪˈmɜːrdʒ/", "/ɪˈmɜːdʒ/", "ইমার্জ", [
        ("verb", "আবির্ভূত হওয়া", "বেরিয়ে আসা", "To move out of or away from something and come into view.", None, [
            ("New opportunities emerge when you stay prepared.", "প্রস্তুত থাকলে নতুন সুযোগ সামনে আসে।"),
        ]),
    ], ["appear", "arise"], ["disappear"]),

    ("emphasis", 2280, "/ˈɛmfəsɪs/", "/ˈemfəsɪs/", "এম্ফাসিস", [
        ("noun", "জোর", "গুরুত্বারোপ", "Special importance, value, or prominence given to something.", None, [
            ("The course places strong emphasis on speaking skills.", "কোর্সটি কথা বলার দক্ষতার ওপর বিশেষ গুরুত্ব দেয়।"),
        ]),
    ], ["focus", "priority"], []),

    ("encourage", 1770, "/ɪnˈkɜːrɪdʒ/", "/ɪnˈkʌrɪdʒ/", "এনকারেজ", [
        ("verb", "উৎসাহিত করা", "অনুপ্রাণিত করা", "To give support, confidence, or hope to someone.", None, [
            ("Good mentors encourage learners to keep trying.", "ভালো পরামর্শদাতারা শিক্ষার্থীদের চেষ্টা চালিয়ে যেতে উৎসাহিত করেন।"),
        ]),
    ], ["inspire", "support"], ["discourage"]),

    ("endure", 2980, "/ɪnˈdjʊr/", "/ɪnˈdjʊə/", "এনডিউর", [
        ("verb", "সহ্য করা", "টিকে থাকা", "To suffer something painful or difficult patiently; to remain in existence.", None, [
            ("True friendships endure across distance and time.", "প্রকৃত বন্ধুত্ব দূরত্ব ও সময়ের পরেও টিকে থাকে।"),
        ]),
    ], ["persist", "withstand"], []),

    ("enhance", 2340, "/ɪnˈhæns/", "/ɪnˈhɑːns/", "এনহ্যান্স", [
        ("verb", "উন্নত করা", "বৃদ্ধি করা", "To intensify, increase, or further improve the quality or value of something.", None, [
            ("Reading widely will enhance your vocabulary.", "ব্যাপকভাবে পড়লে তোমার শব্দভান্ডার সমৃদ্ধ হবে।"),
        ]),
    ], ["improve", "boost"], ["diminish"]),

    ("enormous", 2390, "/ɪˈnɔːrməs/", "/ɪˈnɔːməs/", "ইনর্মাস", [
        ("adjective", "বিশাল", "প্রকাণ্ড", "Very large in size, quantity, or extent.", None, [
            ("Building the bridge was an enormous undertaking.", "সেতুটি নির্মাণ করা ছিল একটি বিশাল কর্মযজ্ঞ।"),
        ]),
    ], ["huge", "massive", "vast"], ["tiny", "small"]),

    ("essential", 1760, "/ɪˈsɛnʃəl/", "/ɪˈsenʃəl/", "এসেনশিয়াল", [
        ("adjective", "অপরিহার্য", "অত্যাবশ্যক", "Absolutely necessary; extremely important.", None, [
            ("Clean drinking water is essential for every community.", "পরিষ্কার পানীয় জল প্রতিটি সমাজের জন্য অপরিহার্য।"),
        ]),
    ], ["vital", "crucial", "necessary"], ["optional"]),

    ("evaluate", 2410, "/ɪˈvæljueɪt/", "/ɪˈvæljueɪt/", "ইভ্যালুয়েট", [
        ("verb", "মূল্যায়ন করা", "বিচার করা", "To form an idea of the amount, number, or value of; assess.", None, [
            ("We should evaluate the results objectively.", "আমাদের নিরপেক্ষভাবে ফলাফল মূল্যায়ন করা উচিত।"),
        ]),
    ], ["assess", "judge"], []),

    ("evidence", 1545, "/ˈɛvɪdəns/", "/ˈevɪdəns/", "এভিডেন্স", [
        ("noun", "প্রমাণ", "সাক্ষ্য", "The available body of facts or information indicating whether a belief is true.", None, [
            ("Always support your claim with clear evidence.", "সবসময় স্পষ্ট প্রমাণ দিয়ে তোমার দাবি সমর্থন করো।"),
        ]),
    ], ["proof", "data"], []),

    ("expand", 1970, "/ɪkˈspænd/", "/ɪkˈspænd/", "এক্সপ্যান্ড", [
        ("verb", "প্রসারিত করা", "বিস্তৃত হওয়া", "To become or make larger or more extensive.", None, [
            ("The library plans to expand its digital collection.", "লাইব্রেরিটি তার ডিজিটাল সংগ্রহ সম্প্রসারণের পরিকল্পনা করছে।"),
        ]),
    ], ["grow", "extend"], ["shrink"]),

    ("explore", 1850, "/ɪkˈsplɔːr/", "/ɪkˈsplɔː/", "এক্সপ্লোর", [
        ("verb", "অন্বেষণ করা", "খুঁজে দেখা", "To travel through an unfamiliar area or inquire into a subject in detail.", None, [
            ("Let us explore different ways to solve this.", "চলো এটি সমাধানের বিভিন্ন উপায় খুঁজে দেখি।"),
        ]),
    ], ["investigate", "discover"], []),

    ("flexible", 2540, "/ˈflɛksəbəl/", "/ˈfleksəbəl/", "ফ্লেক্সিবল", [
        ("adjective", "নমনীয়", "সহজে মানিয়ে নেওয়ার যোগ্য", "Capable of bending easily without breaking; able to adapt to change.", None, [
            ("A flexible schedule makes study easier to sustain.", "নমনীয় সময়সূচি পড়াশোনা চালিয়ে যাওয়া সহজ করে।"),
        ]),
    ], ["adaptable", "pliable"], ["rigid"]),

    ("fluent", 3860, "/ˈfluːənt/", "/ˈfluːənt/", "ফ্লুয়েন্ট", [
        ("adjective", "সাবলীল", "অনর্গল", "Able to express oneself easily and articulately in a language.", None, [
            ("She is fluent in both Bangla and English.", "তিনি বাংলা ও ইংরেজি উভয় ভাষাতেই সাবলীল।"),
        ]),
    ], ["articulate", "smooth"], []),

    ("fragile", 3290, "/ˈfrædʒəl/", "/ˈfrædʒaɪl/", "ফ্র্যাজাইল", [
        ("adjective", "ভঙ্গুর", "কোমল", "Easily broken, shattered, or damaged.", None, [
            ("Handle the glass bowl carefully because it is fragile.", "কাঁচের বাটিটি সাবধানে ধরো কারণ এটি ভঙ্গুর।"),
        ]),
    ], ["delicate", "weak"], ["sturdy", "strong"]),

    ("generous", 2460, "/ˈdʒɛnərəs/", "/ˈdʒenərəs/", "জেনারাস", [
        ("adjective", "উদার", "দানশীল", "Showing a readiness to give more of something than is strictly necessary.", None, [
            ("He was generous with his time and knowledge.", "তিনি তার সময় ও জ্ঞান বিলিয়ে দেওয়ার ক্ষেত্রে উদার ছিলেন।"),
        ]),
    ], ["kind", "charitable"], ["stingy"]),

    ("genuine", 2680, "/ˈdʒɛnjuɪn/", "/ˈdʒenjuɪn/", "জেনুইন", [
        ("adjective", "আসল", "অকৃত্রিম", "Truly what something is said to be; sincere.", None, [
            ("She showed genuine concern for her neighbors.", "তিনি প্রতিবেশীদের প্রতি অকৃত্রিম উদ্বেগ দেখিয়েছিলেন।"),
        ]),
    ], ["authentic", "sincere", "true"], ["false"]),

    ("gradual", 3190, "/ˈɡrædʒuəl/", "/ˈɡrædʒuəl/", "গ্র্যাজুয়াল", [
        ("adjective", "ধীরগতির", "ক্রমান্বয়ে", "Taking place or progressing slowly or by degrees.", None, [
            ("Language mastery is a gradual process.", "ভাষায় দক্ষতা অর্জন একটি ক্রমান্বয়ে ঘটে চলা প্রক্রিয়া।"),
        ]),
    ], ["steady", "slow"], ["sudden"]),

    ("grateful", 2610, "/ˈɡreɪtfəl/", "/ˈɡreɪtfəl/", "গ্রেটফুল", [
        ("adjective", "কৃতজ্ঞ", None, "Feeling or showing an appreciation of kindness; thankful.", None, [
            ("I am deeply grateful for your support.", "তোমার সহায়তার জন্য আমি গভীরভাবে কৃতজ্ঞ।"),
        ]),
    ], ["thankful", "appreciative"], ["ungrateful"]),

    ("habit", 2120, "/ˈhæbɪt/", "/ˈhæbɪt/", "হ্যাবিট", [
        ("noun", "অভ্যাস", "রীতি", "A settled or regular tendency or practice.", None, [
            ("Reading before bed is a wonderful habit.", "ঘুমানোর আগে বই পড়া একটি চমৎকার অভ্যাস।"),
        ]),
    ], ["routine", "custom"], []),

    ("harmony", 3020, "/ˈhɑːrməni/", "/ˈhɑːməni/", "হারমনি", [
        ("noun", "সম্প্রীতি", "সুরের মিল", "The quality of forming a pleasing and consistent whole; peaceful agreement.", None, [
            ("The neighbors live together in harmony.", "প্রতিবেশীরা সম্প্রীতির সাথে একসাথে বসবাস করে।"),
        ]),
    ], ["peace", "unity"], ["conflict"]),

    ("hesitate", 2790, "/ˈhɛzɪteɪt/", "/ˈhezɪteɪt/", "হেজিটেট", [
        ("verb", "দ্বিধা করা", "ইতস্তত করা", "To pause before saying or doing something, especially through uncertainty.", None, [
            ("Do not hesitate to ask for help.", "সাহায্য চাইতে দ্বিধা করো না।"),
        ]),
    ], ["pause", "waver"], []),

    ("honest", 2010, "/ˈɑːnɪst/", "/ˈɒnɪst/", "অনেস্ট", [
        ("adjective", "সৎ", "সত্যবাদী", "Free of deceit; truthful and sincere.", None, [
            ("Give me your honest opinion about this draft.", "এই খসড়াটি সম্পর্কে তোমার সৎ মতামত দাও।"),
        ]),
    ], ["truthful", "sincere"], ["dishonest"]),

    ("humble", 2940, "/ˈhʌmbəl/", "/ˈhʌmbəl/", "হাম্বল", [
        ("adjective", "বিনয়ী", "নম্র", "Having or showing a modest or low estimate of one's importance.", None, [
            ("Despite his success, he remained humble.", "সাফল্য সত্ত্বেও তিনি বিনয়ী ছিলেন।"),
        ]),
    ], ["modest"], ["arrogant"]),

    ("identify", 1600, "/aɪˈdɛntɪfaɪ/", "/aɪˈdentɪfaɪ/", "আইডেন্টিফাই", [
        ("verb", "শনাক্ত করা", "চিহ্নিত করা", "To establish or indicate who or what someone or something is.", None, [
            ("First, identify the root cause of the bug.", "প্রথমে বাগটির মূল কারণ চিহ্নিত করো।"),
        ]),
    ], ["recognize", "spot"], []),

    ("illustrate", 2560, "/ˈɪləstreɪt/", "/ˈɪləstreɪt/", "ইলাস্ট্রেট", [
        ("verb", "উদাহরণসহ ব্যাখ্যা করা", "চিত্রিত করা", "To explain or make something clear by using examples, charts, or pictures.", None, [
            ("This diagram illustrates the water cycle.", "এই চিত্রটি জলচক্র ব্যাখ্যা করে।"),
        ]),
    ], ["demonstrate", "explain"], []),

    ("implement", 2190, "/ˈɪmplɪmɛnt/", "/ˈɪmplɪment/", "ইমপ্লিমেন্ট", [
        ("verb", "বাস্তবায়ন করা", "কার্যকর করা", "To put a decision, plan, or agreement into effect.", None, [
            ("The team implemented the new search engine.", "দলটি নতুন অনুসন্ধান ইঞ্জিন বাস্তবায়ন করেছে।"),
        ]),
    ], ["execute", "apply"], []),

    ("improve", 1510, "/ɪmˈpruːv/", "/ɪmˈpruːv/", "ইম্প্রুভ", [
        ("verb", "উন্নত করা", "উন্নতি করা", "To make or become better.", None, [
            ("Daily reading will steadily improve your writing.", "প্রতিদিন পড়লে তোমার লেখা ধীরে ধীরে উন্নত হবে।"),
        ]),
    ], ["enhance", "better"], ["worsen"]),

    ("independent", 1720, "/ˌɪndɪˈpɛndənt/", "/ˌɪndɪˈpendənt/", "ইনডিপেন্ডেন্ট", [
        ("adjective", "স্বাধীন", "স্বনির্ভর", "Free from outside control; not depending on another for livelihood or authority.", None, [
            ("She is an independent researcher.", "তিনি একজন স্বাধীন গবেষক।"),
        ]),
    ], ["autonomous", "self-reliant"], ["dependent"]),

    ("inevitable", 2740, "/ɪnˈɛvɪtəbəl/", "/ɪnˈevɪtəbəl/", "ইনএভিটেবল", [
        ("adjective", "অনিবার্য", "অবশ্যম্ভাবী", "Certain to happen; unavoidable.", None, [
            ("Change is an inevitable part of life.", "পরিবর্তন জীবনের একটি অনিবার্য অংশ।"),
        ]),
    ], ["unavoidable", "certain"], ["avoidable"]),

    ("influence", 1750, "/ˈɪnfluəns/", "/ˈɪnfluəns/", "ইনফ্লুয়েন্স", [
        ("noun", "প্রভাব", None, "The capacity to have an effect on the character, development, or behavior of someone or something.", None, [
            ("Good books can have a lasting influence on young minds.", "ভালো বই তরুণ মনে দীর্ঘস্থায়ী প্রভাব ফেলতে পারে।"),
        ]),
        ("verb", "প্রভাবিত করা", None, "To have an effect on someone or something.", None, [
            ("Her mentor strongly influenced her career choice.", "তার পরামর্শদাতা তার পেশা নির্বাচনে গভীর প্রভাব ফেলেছিলেন।"),
        ]),
    ], ["impact", "affect"], []),

    ("innovative", 2870, "/ˈɪnəveɪtɪv/", "/ˈɪnəvətɪv/", "ইনোভেটিভ", [
        ("adjective", "উদ্ভাবনী", "নতুনত্বপূর্ণ", "Featuring new methods; advanced and original.", None, [
            ("The students built an innovative solar lamp.", "শিক্ষার্থীরা একটি উদ্ভাবনী সৌর বাতি তৈরি করেছে।"),
        ]),
    ], ["creative", "original"], []),

    ("insight", 2580, "/ˈɪnsaɪt/", "/ˈɪnsaɪt/", "ইনসাইট", [
        ("noun", "অন্তর্দৃষ্টি", "গভীর উপলব্ধি", "The capacity to gain an accurate and deep intuitive understanding.", None, [
            ("Her talk offered valuable insight into rural education.", "তার বক্তব্য গ্রামীণ শিক্ষা সম্পর্কে মূল্যবান অন্তর্দৃষ্টি দিয়েছে।"),
        ]),
    ], ["understanding", "perception"], []),

    ("inspire", 2440, "/ɪnˈspaɪər/", "/ɪnˈspaɪə/", "ইনস্পায়ার", [
        ("verb", "অনুপ্রাণিত করা", "উদ্বুদ্ধ করা", "To fill someone with the urge or ability to do or feel something creative or admirable.", None, [
            ("Her perseverance inspired the entire class.", "তার অধ্যবসায় পুরো শ্রেণিকে অনুপ্রাণিত করেছে।"),
        ]),
    ], ["motivate", "encourage"], ["discourage"]),

    ("integrity", 3150, "/ɪnˈtɛɡrəti/", "/ɪnˈteɡrəti/", "ইন্টিগ্রিটি", [
        ("noun", "সততা", "নৈতিক দৃঢ়তা", "The quality of being honest and having strong moral principles.", None, [
            ("A scientist must work with complete integrity.", "একজন বিজ্ঞানীকে সম্পূর্ণ সততার সাথে কাজ করতে হয়।"),
        ]),
    ], ["honesty", "uprightness"], ["dishonesty"]),

    ("interpret", 2330, "/ɪnˈtɜːrprɪt/", "/ɪnˈtɜːprɪt/", "ইন্টারপ্রেট", [
        ("verb", "ব্যাখ্যা করা", "অর্থোদ্ধার করা", "To explain the meaning of information, words, or actions.", None, [
            ("Different readers may interpret the poem differently.", "ভিন্ন ভিন্ন পাঠক কবিতাটিকে ভিন্নভাবে ব্যাখ্যা করতে পারেন।"),
        ]),
    ], ["explain", "clarify"], []),

    ("justify", 2510, "/ˈdʒʌstɪfaɪ/", "/ˈdʒʌstɪfaɪ/", "জাস্টিফাই", [
        ("verb", "যৌক্তিকতা প্রমাণ করা", "ন্যায্যতা দেওয়া", "To show or prove to be right or reasonable.", None, [
            ("Can you justify this extra expense?", "তুমি কি এই অতিরিক্ত খরচের যৌক্তিকতা দেখাতে পারবে?"),
        ]),
    ], ["defend", "validate"], []),

    ("maintain", 1645, "/meɪnˈteɪn/", "/meɪnˈteɪn/", "মেইনটেইন", [
        ("verb", "বজায় রাখা", "রক্ষণাবেক্ষণ করা", "To cause or enable a condition or state of affairs to continue.", None, [
            ("Maintain a calm tone during the discussion.", "আলোচনার সময় শান্ত স্বর বজায় রাখো।"),
        ]),
    ], ["preserve", "sustain"], ["neglect"]),

    ("motivate", 2820, "/ˈmoʊtɪveɪt/", "/ˈməʊtɪveɪt/", "মোটিভেট", [
        ("verb", "অনুপ্রাণিত করা", "উদ্বুদ্ধ করা", "To provide someone with a motive or reason for doing something.", None, [
            ("Clear goals motivate people to work harder.", "স্পষ্ট লক্ষ্য মানুষকে আরও কঠোর পরিশ্রম করতে উদ্বুদ্ধ করে।"),
        ]),
    ], ["inspire", "encourage"], ["discourage"]),

    ("negotiate", 2640, "/nɪˈɡoʊʃieɪt/", "/nɪˈɡəʊʃieɪt/", "নিগোশিয়েট", [
        ("verb", "আলোচনা করে মীমাংসা করা", "দরকষাকষি করা", "To try to reach an agreement or compromise by discussion.", None, [
            ("Both sides negotiated a fair agreement.", "উভয় পক্ষ আলোচনা করে একটি ন্যায্য চুক্তিতে পৌঁছেছে।"),
        ]),
    ], ["bargain", "discuss"], []),

    ("observe", 1990, "/əbˈzɜːrv/", "/əbˈzɜːv/", "অবজার্ভ", [
        ("verb", "পর্যবেক্ষণ করা", "লক্ষ্য করা", "To notice or perceive something and register it as significant.", None, [
            ("Observe how the leaves change color in autumn.", "শরৎকালে পাতার রঙ কীভাবে বদলায় তা লক্ষ্য করো।"),
        ]),
    ], ["watch", "notice", "see"], ["ignore"]),

    ("obstacle", 2920, "/ˈɑːbstəkəl/", "/ˈɒbstəkəl/", "অবস্ট্যাকল", [
        ("noun", "প্রতিবন্ধকতা", "বাধা", "A thing that blocks one's way or prevents or hinders progress.", None, [
            ("Determination helps you overcome every obstacle.", "দৃঢ় সংকল্প তোমাকে প্রতিটি বাধা অতিক্রম করতে সাহায্য করে।"),
        ]),
    ], ["barrier", "hurdle"], []),

    ("optimistic", 3460, "/ˌɑːptɪˈmɪstɪk/", "/ˌɒptɪˈmɪstɪk/", "অপটিমিস্টিক", [
        ("adjective", "আশাবাদী", None, "Hopeful and confident about the future.", None, [
            ("She remains optimistic about the new semester.", "সে নতুন সেমিস্টার নিয়ে আশাবাদী।"),
        ]),
    ], ["hopeful", "positive"], ["pessimistic"]),

    ("patience", 2730, "/ˈpeɪʃəns/", "/ˈpeɪʃəns/", "পেশেন্স", [
        ("noun", "ধৈর্য", "সহিষ্ণুতা", "The capacity to accept or tolerate delay, trouble, or suffering without getting angry.", None, [
            ("Teaching young children requires great patience.", "ছোট শিশুদের শেখাতে অনেক ধৈর্য লাগে।"),
        ]),
    ], ["endurance", "calm"], ["impatience"]),

    ("perseverance", 4720, "/ˌpɜːrsəˈvɪrəns/", "/ˌpɜːsɪˈvɪərəns/", "পারসিভিয়ারেন্স", [
        ("noun", "অধ্যবসায়", "দৃঢ় প্রচেষ্টা", "Persistence in doing something despite difficulty or delay in achieving success.", None, [
            ("Success often comes from quiet perseverance.", "সাফল্য প্রায়ই নীরব অধ্যবসায় থেকে আসে।"),
        ]),
    ], ["persistence", "determination"], []),

    ("perspective", 2160, "/pərˈspɛktɪv/", "/pəˈspektɪv/", "পার্সপেক্টিভ", [
        ("noun", "দৃষ্টিভঙ্গি", "প্রেক্ষাপট", "A particular attitude toward or way of regarding something; a point of view.", None, [
            ("Listening to others gives you a fresh perspective.", "অন্যদের কথা শুনলে তুমি একটি নতুন দৃষ্টিভঙ্গি পাবে।"),
        ]),
    ], ["viewpoint", "outlook"], []),

    ("pragmatic", 4650, "/præɡˈmætɪk/", "/præɡˈmætɪk/", "প্র্যাগম্যাটিক", [
        ("adjective", "বাস্তববাদী", "প্রায়োগিক", "Dealing with things sensibly and realistically rather than theoretically.", None, [
            ("They adopted a pragmatic plan to save energy.", "তারা বিদ্যুৎ সাশ্রয়ের জন্য একটি বাস্তববাদী পরিকল্পনা গ্রহণ করেছে।"),
        ]),
    ], ["practical", "realistic"], ["idealistic"]),

    ("precise", 2710, "/prɪˈsaɪs/", "/prɪˈsaɪs/", "প্রিসাইজ", [
        ("adjective", "সঠিক", "নিখুঁত", "Marked by exactness and accuracy of expression or detail.", None, [
            ("Scientific measurements must be precise.", "বৈজ্ঞানিক পরিমাপ অবশ্যই নিখুঁত হতে হবে।"),
        ]),
    ], ["exact", "accurate"], ["vague"]),

    ("resilient", 4350, "/rɪˈzɪljənt/", "/rɪˈzɪljənt/", "রিজিলিয়েন্ট", [
        ("adjective", "সহনশীল", "ঘুরে দাঁড়াতে সক্ষম", "Able to withstand or recover quickly from difficult conditions.", None, [
            ("Coastal communities are remarkably resilient.", "উপকূলীয় জনগোষ্ঠী অসাধারণভাবে সহনশীল।"),
        ]),
    ], ["tough", "adaptable"], ["fragile"]),
]
