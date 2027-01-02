"""One place for every title, description and caption, so all posts look the same.

Every post follows the same shape:
  Title:   <what> – <hook> | Daily English [#shorts]
  Body:    header line · Vietnamese line · details · call to action · schedule line · hashtags
YouTube gets title + body (+ #shorts for Shorts). Facebook/Instagram get the body as the caption.
"""

BRAND = "Daily English"
CTA = "🔁 Listen, repeat out loud, and write your own sentence in the comments!"
SCHEDULE = "📅 New word every day at 6 PM, speaking tip at 12 PM · Từ mới lúc 18:00, sửa lỗi nói lúc 12:00"
SCHEDULE_PROBLEM = "📅 New videos every day at 12 PM and 6 PM · Video mới lúc 12:00 và 18:00"   # true with or without the 18:00 test
PLAY = "🧩 Đố bạn đoán được từ hôm qua! Daily word puzzle: https://phongmanh.github.io/daily-english-videos/play/"
HASHTAGS = "#DailyEnglish #LearnEnglish #EnglishVocabulary #EnglishPronunciation #HocTiengAnh #TuVungTiengAnh"
TAGS = ["daily english", "learn english", "english vocabulary", "english pronunciation",
        "học tiếng anh", "từ vựng tiếng anh", "phát âm tiếng anh"]

def _vi_short(wd):
    return wd["vi"].split(",")[0].strip()

def _sounds_like(wd):
    return "".join(s for s, _ in wd["like"])

def _fit(title, limit=100):
    return title if len(title) <= limit else title[:limit - 1].rstrip() + "…"

def _body(lines, shorts):
    tags = HASHTAGS + (" #shorts" if shorts else "")
    return "\n".join(lines + ["", PLAY, CTA, SCHEDULE, "", tags])

def word_meta(wd):
    w = wd["word"]
    lines = [f"🇻🇳 {w} nghĩa là gì? → {wd['vi']}",
             f"📖 Word of the Day: {w} {wd['ipa']} ({wd['pos']})",
             f"💡 Meaning: {wd['meaning']}",
             f"✏️ Example: {wd['example']}",
             f"🗣️ Sounds like: {_sounds_like(wd)}"]
    # Vietnamese search phrasing first: most viewers are Vietnamese learners searching "<word> nghĩa là gì"
    return {"title": _fit(f"{w} nghĩa là gì? Cách phát âm {w} chuẩn | {BRAND} #shorts"),
            "description": _body(lines, shorts=True),
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + [w, f"how to pronounce {w}", f"{w} meaning", f"{w} nghĩa là gì"]}

def quiz_meta(words):
    names = [w["word"] for w in words]
    lines = ["🧠 Weekly Quiz: Can you get 3/3?",
             "🇻🇳 Kiểm tra từ vựng tuần này – bạn được mấy điểm?",
             f"📝 This week's words: {' · '.join(names)}",
             "💬 Comment your score: 0, 1, 2 or 3!"]
    return {"title": _fit(f"Quiz: {', '.join(names[:3])}… – Can You Get 3/3? | {BRAND} #shorts"),
            "description": _body(lines, shorts=True),
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + ["english quiz", "vocabulary quiz"] + names}

def long_meta(words, chapters):
    names = [w["word"] for w in words]
    n = len(words)
    chap = [f"{int(s // 60)}:{int(s % 60):02d} {label}" for s, label in chapters]
    lines = [f"📚 Weekly Review: {n} English words with pronunciation, meaning and examples",
             f"🇻🇳 Ôn tập {n} từ vựng tiếng Anh tuần này: phát âm, nghĩa và ví dụ",
             ""] + [f"• {w['word']} {w['ipa']} – {w['vi']}" for w in words] + ["", "⏱️ Chapters"] + chap
    return {"title": _fit(f"{n} English Words – {', '.join(names)} | {BRAND} Weekly"),
            "description": _body(lines, shorts=False),
            "facebook_title": f"{n} English Words – {BRAND} Weekly",
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + names}

def listen_meta(words, chapters, duration):
    """Relaxing listening video (long, horizontal): every word so far, slow, with review rounds."""
    names = [w["word"] for w in words]
    n, mins = len(words), max(1, round(duration / 60))
    chap = [f"{int(s // 60)}:{int(s % 60):02d} {label}" for s, label in chapters]
    lines = [f"🎧 {mins} phút nghe tiếng Anh thư giãn: {n} từ vựng thông dụng, đọc chậm, có nghĩa tiếng Việt",
             f"🌿 Relaxing English listening: {n} everyday words, slow and calm. Listen and repeat, "
             "or just play it in the background while you study, work or rest.",
             "",
             "How it works · Cách học:",
             "1. Listen to each word slowly · Nghe từng từ thật chậm",
             "2. Repeat in the pauses · Đọc theo trong khoảng lặng",
             "3. Every 5 words: \"Do you remember?\" · Sau mỗi 5 từ: ôn tập",
             ""] + [f"• {w['word']} {w['ipa']} – {w['vi']}" for w in words] + ["", "⏱️ Chapters"] + chap + \
            ["", "🔔 Subscribe for a new word every day · Đăng ký kênh để học từ mới mỗi ngày"]
    return {"title": _fit(f"{mins} phút nghe từ vựng tiếng Anh thư giãn – {n} từ, đọc chậm | Relaxing English Listening"),
            "description": _body(lines, shorts=False),
            "facebook_title": f"{mins} phút nghe từ vựng tiếng Anh thư giãn – {n} từ",
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + ["relaxing english", "english listening", "learn english while sleeping",
                            "english listening practice", "luyện nghe tiếng anh", "nghe tiếng anh thư giãn",
                            "từ vựng tiếng anh thông dụng"] + names}

def review_meta(style, words):
    """style: 'recall' (do you remember?) or 'quiz' (A/B/C). Posted at 12:00."""
    names = [w["word"] for w in words]
    if style == "recall":
        lines = ["🇻🇳 Ôn tập: bạn còn nhớ nghĩa của những từ này không?",
                 "🧠 Daily Review: Do you still remember these words?", ""] + \
                [f"• {w['word']} {w['ipa']}" for w in words] + \
                ["", f"💬 Comment how many you remembered: 0 to {len(words)}!"]
        title = f"Bạn còn nhớ {' và '.join(names)} nghĩa là gì? Ôn từ vựng | {BRAND} #shorts"
    else:
        lines = ["🇻🇳 Đố vui từ vựng tiếng Anh – bạn được mấy điểm?",
                 "🧠 Quick Quiz: Can you get 3/3?",
                 f"📝 Words: {' · '.join(sorted(names))}",
                 "💬 Comment your score: 0, 1, 2 or 3!"]
        title = f"Đố vui từ vựng tiếng Anh – Bạn được 3/3 không? | {BRAND} #shorts"
    return {"title": _fit(title),
            "description": _body(lines, shorts=True),
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + ["english review", "english quiz", "vocabulary quiz"] + names}

def story_meta(story, words):
    """Story Short: a tiny story that uses words we already taught (posted in the 12:00 slot)."""
    names = [w["word"] for w in words]
    lines = ["🇻🇳 Nghe một câu chuyện ngắn và tìm những từ bạn đã học!",
             f"📖 Story time: {story['title']}", ""] + \
            [f"• {w['word']} {w['ipa']} – {w['vi']}" for w in words] + \
            ["", "💬 Which word do you like most? Write your own sentence with it!"]
    return {"title": _fit(f"Truyện ngắn tiếng Anh: {story['title']} ({', '.join(names)}) | {BRAND} #shorts"),
            "description": _body(lines, shorts=True),
            "facebook_description": _body(lines, shorts=False),
            "tags": TAGS + ["english story", "short english story", "learn english with stories"] + names}

def problem_meta(tp):
    """Problem-first Short: a sentence learners often say wrong, and what to say instead (12:00, and 18:00 during the test)."""
    wrong, right = tp["wrong"].rstrip("."), tp["right"].rstrip(".")
    lines = [f"🇻🇳 Bạn có hay nói “{wrong}” không?",
             f"✅ Say: {right} → {tp['right_vi']}", ""] + \
            [f"• {e['en']} – {e['vi']}" for e in tp["examples"]] + \
            ["", f"💬 Đến lượt bạn: “{tp['quiz']['vi']}” nói tiếng Anh thế nào? Viết vào bình luận nhé!"]
    # "fine": the sentence is correct, just overused
    hook = f"Đừng nói hoài “{wrong}”! Nói sao cho hay?" if tp.get("fine") else f"Đừng nói “{wrong}”! Nói sao cho đúng?"
    return {"title": _fit(f"{hook} | {BRAND} #shorts"),
            "description": _body(lines, shorts=True).replace(SCHEDULE, SCHEDULE_PROBLEM),
            "facebook_description": _body(lines, shorts=False).replace(SCHEDULE, SCHEDULE_PROBLEM),
            "tags": TAGS + ["lỗi sai tiếng anh", "tiếng anh giao tiếp", "common english mistakes", right]}
