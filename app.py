from flask import Flask, render_template, abort

app = Flask(__name__)

# --- LESSON DATA ---
# Manually extracted and structured from your "vk text book.pdf".
# You'll need to populate this list with content from all 14 lessons for a complete app.
lessons_data = [
    {
        "id": 1,
        "title": "ಪಾಠ ೧: ನಮಸ್ಕಾರ (paaTha 1: namaskaara - Greetings)",
        "source_pdf_page_start": 1,
        "source_pdf_page_end": 3,
        "dialogue": [
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ (Student): ನಮಸ್ಕಾರ ಸಾರ್ (namaskaara saar).", "english": "Namaskara Sir. "},
            {"kannada": "ಶಿಕ್ಷಕ (Teacher): ನಮಸ್ಕಾರ. ನೀವು ಯಾರು? (namaskaara. niivu yaaru?)", "english": "Namaskara. Who are you? "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ನಾನು ಎಂಜಿನಿಯರಿಂಗ್ ವಿದ್ಯಾರ್ಥಿ (naanu engg. vidyaarthi).", "english": "I am an engineering student. "},
            {"kannada": "ಶಿಕ್ಷಕ: ನಿಮ್ಮ ಹೆಸರು ಏನು? (nimma hesaru eenu?)", "english": "What is your name? "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ನನ್ನ ಹೆಸರು ವಸು. ನೀವು ಯಾರು ಸಾರ್? (nanna hesaru Vasu. niivu yaaru saar?)", "english": "My name is Vasu. Who are you? "},
            {"kannada": "ಶಿಕ್ಷಕ: ನಾನು ಕನ್ನಡ ಮೇಷ್ಟ್ರು (naanu kannaDa meeshTru).", "english": "I am a kannada teacher. "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ನಿಮ್ಮ ಹೆಸರು ಏನು? (nimma hesaru eenu?)", "english": "What is your name? "},
            {"kannada": "ಶಿಕ್ಷಕ: ನನ್ನ ಹೆಸರು ಪ್ರಸಾದ್ (nanna hesaru Prasad).", "english": "My name is Prasad. "},
            {"kannada": "ಶಿಕ್ಷಕ: ನನ್ನ ಮಾತೃಭಾಷೆ ಕನ್ನಡ (nanna matrubhaashe kannaDa).", "english": "My mother tongue is kannada. "},
            {"kannada": "ಶಿಕ್ಷಕ: ನಿಮ್ಮ ಮಾತೃಭಾಷೆ ಯಾವುದು? (nimma maatrubhaashe yaavudu?)", "english": "Which is your mother tongue? "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ನನ್ನ ಮಾತೃಭಾಷೆ ಹಿಂದಿ (nanna maatrubhaashe hindi).", "english": "My mother tongue is hindi. "},
            {"kannada": "ಶಿಕ್ಷಕ: ನಿಮ್ಮ ಊರು ಯಾವುದು? (nimma uuru yaavudu?)", "english": "Which is your native place/ hometown? "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ನನ್ನ ಊರು ದಿಲ್ಲಿ (nanna uuru dilli).", "english": "My native place is Delhi. "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ಇವರು ಯಾರು ಸಾರ್? (ivaru yaaru saar?)", "english": "Who is he sir? "},
            {"kannada": "ಶಿಕ್ಷಕ: ಇವರು ನನ್ನ ಸ್ನೇಹಿತ. ಇವರ ಹೆಸರು ಮೂರ್ತಿ (ivaru nanna sneehita. ivara hesaru Murthy).", "english": "He is my friend. His name is Murthy. "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ: ಅವರು ಯಾರು? ಅವರ ಹೆಸರು ಏನು? (avaru yaaru? avara hesaru eenu?)", "english": "Who is she? What is her name? "},
            {"kannada": "ಶಿಕ್ಷಕ: ಅವರು ನನ್ನ ಸ್ನೇಹಿತೆ. ಅವರ ಹೆಸರು ಸುಮಾ (avaru nanna sneehite. avara hesaru Suma).", "english": "She is my friend. Her name is Suma. "}
        ],
        "vocabulary": [
            {"kannada": "ನಮಸ್ಕಾರ (namaskaara)", "english": "word of greeting (good morning/afternoon/evening) "},
            {"kannada": "ನಾನು (naanu)", "english": "I "}, {"kannada": "ನಾವು (naavu)", "english": "we "},
            {"kannada": "ನೀವು (niivu)", "english": "you (honorific singular or plural) "},
            {"kannada": "ಇವರು (ivaru)", "english": "he/she/they (hon. sing. or plural-proximate) "},
            {"kannada": "ಅವರು (avaru)", "english": "he/she/they (hon. sing. or plural-remote) "},
            {"kannada": "ನನ್ನ (nanna)", "english": "my "}, {"kannada": "ನಮ್ಮ (namma)", "english": "our "},
            {"kannada": "ನಿಮ್ಮ (nimma)", "english": "your (hon. sing. or plural) "},
            {"kannada": "ಇವರ (ivara)", "english": "his/her/their (hon. sing. or plural-proximate) "},
            {"kannada": "ಅವರ (avara)", "english": "his/her/their (hon. sing. or plural-remote) "},
            {"kannada": "ವಿದ್ಯಾರ್ಥಿ (vidyaarthi)", "english": "student (male) "}, {"kannada": "ವಿದ್ಯಾರ್ಥಿನಿ (vidyaarthini)", "english": "student (female) "},
            {"kannada": "ಹೆಸರು (hesaru)", "english": "name "}, {"kannada": "ಏನು (eenu)", "english": "what "},
            {"kannada": "ಯಾವುದು (yaavudu)", "english": "which one "}, {"kannada": "ಸ್ನೇಹಿತ (sneehita)", "english": "friend (male) "},
            {"kannada": "ಸ್ನೇಹಿತೆ (sneehite)", "english": "friend (female) "}, {"kannada": "ಮೇಷ್ಟ್ರು (meeshTru)", "english": "teacher "},
            {"kannada": "ಮಾತೃಭಾಷೆ (maatrubhaashe)", "english": "mother tongue "}, {"kannada": "ಊರು (uuru)", "english": "native place/hometown "}
        ],
        "notes": [
            "namaskaara is used irrespective of the time of the day. ",
            "In Kannada, sentences can be made without copula verbs like is, am, are. ",
            "No gender distinction in third person hon. singular and plural forms. ",
            "yaaru - who (human interrogative marker). ",
            "eenu - what (non-human interrogative marker). ",
            "yaavudu - which one (non-human interrogative marker). "
        ],
        "exercises": [
            {"type": "question", "kannada": "ನೀವು ಯಾರು? (niivu yaaru?)", "english_prompt": "Who are you? "},
            {"type": "question", "kannada": "ಅವರು ಯಾರು? (avaru yaaru?)", "english_prompt": "Who is he/she (remote)? "},
            {"type": "question", "kannada": "ಇವರ ಹೆಸರು ಏನು? (ivara hesaru eenu?)", "english_prompt": "What is his/her (proximate) name? "},
            {"type": "question", "kannada": "ನಿಮ್ಮ ಸ್ನೇಹಿತರು ಯಾರು? (nimma sneehitaru yaaru?)", "english_prompt": "Who are your friends? "},
            {"type": "question", "kannada": "ನಿಮ್ಮ ಕಾಲೇಜು ಯಾವುದು? (nimma college yaavudu?)", "english_prompt": "Which is your college? "},
            {"type": "question", "kannada": "ಅವರ ಮಾತೃಭಾಷೆ ಯಾವುದು? (avara maatrubhaashe yaavudu?)", "english_prompt": "Which is his/her (remote) mother tongue? "}
        ]
    },
    {
        "id": 2,
        "title": "ಪಾಠ ೨: ನೀವು ಚೆನ್ನಾಗಿದ್ದೀರಾ? (paaTha 2: niivu cennaagiddiiraa? - Are you fine?)",
        "source_pdf_page_start": 3,
        "source_pdf_page_end": 3,
        "dialogue": [
            {"kannada": "ಶ್ರೀನಿವಾಸ್ (Srinivas): ನಮಸ್ಕಾರ ಪ್ರಸಾದ್. ಬನ್ನಿ. ಕುಳಿತುಕೊಳ್ಳಿ. ನೀವು ಚೆನ್ನಾಗಿದ್ದೀರಾ? (namaskaara Prasad. banni. kuutkoLLi. niivu cennaagiddiiraa?)", "english": "Namaskara Prasad. Please come. Please be seated. Are you fine/OK? "},
            {"kannada": "ಪ್ರಸಾದ್ (Prasad): ನಮಸ್ಕಾರ ಶ್ರೀನಿವಾಸ್. ನಾನು ಚೆನ್ನಾಗಿದ್ದೀನಿ. (namaskaara Srinivas. naanu cennaagiddiini.)", "english": "Namaskara Srinivas. I am fine. "},
            {"kannada": "ಪ್ರಸಾದ್: ನಿಮ್ಮ ತಂದೆ, ತಾಯಿ ಚೆನ್ನಾಗಿದ್ದಾರಾ? (nimma tande, taayi cennaagiddaaraa?)", "english": "How are your father, mother? "},
            {"kannada": "ಶ್ರೀನಿವಾಸ್: ನನ್ನ ತಂದೆ ಮತ್ತು ತಾಯಿ ಚೆನ್ನಾಗಿದ್ದಾರೆ. (nanna tande mattu taayi cennaagiddaare.)", "english": "My father and mother are fine. "},
            {"kannada": "ಶ್ರೀನಿವಾಸ್: ಇವತ್ತು ಹವಾ ಚೆನ್ನಾಗಿದೆಯಾ? (ivattu havaa cennaagideyaa?)", "english": "Is the weather fine today? "},
            {"kannada": "ಪ್ರಸಾದ್: ಇವತ್ತು ಹವಾ ತುಂಬಾ ಚೆನ್ನಾಗಿದೆ. (ivattu havaa tumbaa cennaagide.)", "english": "Today, weather is very fine. "},
            {"kannada": "ಶ್ರೀನಿವಾಸ್: ಆ ಸಿನಿಮಾ ಚೆನ್ನಾಗಿದೆಯಾ? (aa cinema cennaagideyaa?)", "english": "Is that cinema good? "},
            {"kannada": "ಪ್ರಸಾದ್: ಆ ಸಿನಿಮಾ ಚೆನ್ನಾಗಿಲ್ಲ. (aa cinema cennaagilla.)", "english": "That cinema is not good. "},
            {"kannada": "ಶ್ರೀನಿವಾಸ್: ಏನು ಸಮಾಚಾರ/ವಿಶೇಷ? (eenu samaacaara/viSeesha?)", "english": "What is the news/special? "},
            {"kannada": "ಪ್ರಸಾದ್: ಸಮಾಚಾರ/ವಿಶೇಷ ಏನೂ ಇಲ್ಲ. (samaacaara/viSeesha eenuu illa.)", "english": "No news/nothing special. "}
        ],
        "vocabulary": [
            {"kannada": "ಚೆನ್ನಾಗಿದ್ದೀರಾ? (cennaagiddiiraa?)", "english": "Are you fine/OK? "},
            {"kannada": "ಚೆನ್ನಾಗಿದ್ದೀನಿ (cennaagiddiini)", "english": "I am fine "},
            {"kannada": "ಚೆನ್ನಾಗಿದೆಯಾ? (cennaagideyaa?)", "english": "Is it/that fine? (for non-human) "},
            {"kannada": "ಸಮಾಚಾರ (samaachaara)", "english": "news "}, {"kannada": "ವಿಶೇಷ (viSeesha)", "english": "special "},
            {"kannada": "ಹವಾ (havaa)", "english": "weather "}, {"kannada": "ಮತ್ತು (mattu)", "english": "and "},
            {"kannada": "ಬನ್ನಿ (banni)", "english": "please come "}, {"kannada": "ಕುಳಿತುಕೊಳ್ಳಿ (kuutkoLLi)", "english": "please be seated "},
            {"kannada": "ಏನೂ ಇಲ್ಲ (eenuu illa)", "english": "nothing (non-human) "},
            {"kannada": "ಯಾರೂ ಇಲ್ಲ (yaaruu illa)", "english": "nobody is there (human) "},
            {"kannada": "ತುಂಬಾ (tumba)", "english": "very "}, {"kannada": "ತಂದೆ/ಅಪ್ಪ (tande/appa)", "english": "father "},
            {"kannada": "ತಾಯಿ/ಅಮ್ಮ (taayi/amma)", "english": "mother "}, {"kannada": "ಅಣ್ಣ (aNNa)", "english": "elder brother "},
            {"kannada": "ತಮ್ಮ (tamma)", "english": "younger brother "}, {"kannada": "ಅಕ್ಕ (akka)", "english": "elder sister "},
            {"kannada": "ತಂಗಿ (tangi)", "english": "younger sister "}, {"kannada": "ಇವತ್ತು (ivattu)", "english": "today "},
            {"kannada": "ನಾಳೆ (naaLe)", "english": "tomorrow "}, {"kannada": "ನಿನ್ನೆ (ninne)", "english": "yesterday "}
        ],
        "notes": [
            "cennaagiddiiraa? - usual way of enquiring about health/well-being of a person. ",
            "cennaagideyaa? - for a non-human being/thing. ",
            "eenu samaacaara/viSeesha? - usual way of asking about news or special thing. ",
            "eenuu illa - means nothing worth mentioning. "
        ],
        "exercises": [
            {"type": "question", "kannada": "ನೀವು ಚೆನ್ನಾಗಿದ್ದೀರಾ? (niivu cennaagiddiira?)", "english_prompt": "Are you fine? "},
            {"type": "question", "kannada": "ನಿಮ್ಮ ಸ್ನೇಹಿತರು ಚೆನ್ನಾಗಿದ್ದಾರಾ? (nimma sneehitaru cennaagiddaaraa?)", "english_prompt": "Are your friends fine? "},
            {"type": "question", "kannada": "ಬೆಂಗಳೂರು ಚೆನ್ನಾಗಿದೆಯಾ? (bengaLuuru cennaagideyaa?)", "english_prompt": "Is Bengaluru fine? "},
            {"type": "question", "kannada": "ಏನು ವಿಶೇಷ? (eenu viSeesha?)", "english_prompt": "What's special? "}
        ]
    },
    {
        "id": 3,
        "title": "ಪಾಠ ೩: ನಿಮಗೆ ಏನು ಬೇಕು? (paaTha 3: nimage eenu beeku? - What do you want?)",
        "source_pdf_page_start": 4,
        "source_pdf_page_end": 4,
        "dialogue": [
            {"kannada": "ಸಪ್ಲೈಯರ್ (Supplier): ನಿಮಗೆ ಏನು ಬೇಕು ಸಾರ್? (nimage eenu beeku saar?)", "english": "What do you want sir? "},
            {"kannada": "ಕಸ್ಟಮರ್ (Customer): ತಿಂಡಿ ಏನೇನು ಇದೆ? (tinDi eneenu ide?)", "english": "What dishes are there? "},
            {"kannada": "ಸಪ್ಲೈಯರ್: ಇಡ್ಲಿ, ವಡೆ, ದೋಸೆ ಮತ್ತು ಚಪಾತಿ ಇದೆ. (iDli, vaDe, doose mattu chapaati ide.)", "english": "Idli, vade, dose and chapaati are there. "},
            {"kannada": "ಕಸ್ಟಮರ್: ಇಡ್ಲಿ ಬಿಸಿ ಇದೆಯಾ? (iDli bisi ideyaa?)", "english": "Is idli hot? "},
            {"kannada": "ಸಪ್ಲೈಯರ್: ಹೌದು. ಇಡ್ಲಿ ತುಂಬಾ ಬಿಸಿ ಇದೆ. (haudu. iDli tumbaa bisi ide.)", "english": "Yes. Idli is very hot. "},
            {"kannada": "ಗ್ರಾಹಕ 'ಎ' (A): ನನಗೆ ಎರಡು ಇಡ್ಲಿ ಬೇಕು. (nanage eraDu iDli beeku.)", "english": "I want two idlis. "},
            {"kannada": "ಸಪ್ಲೈಯರ್: ನಿಮಗೆ ವಡೆ ಬೇಕಾ? (nimage vaDe beekaa?)", "english": "Do you want vade? "},
            {"kannada": "ಗ್ರಾಹಕ 'ಎ': ವಡೆ ಬೇಡ. ಎರಡು ಇಡ್ಲಿ ಸಾಕು. (vaDe beeDa. eraDu iDli saaku.)", "english": "I don't want vade. Two idlis are enough. "}
        ],
        "vocabulary": [
            {"kannada": "ಬೇಕು (beeku)", "english": "want "}, {"kannada": "ಬೇಡ (beeDa)", "english": "don't want "},
            {"kannada": "ತಿಂಡಿ (tinDi)", "english": "eatables/snacks "}, {"kannada": "ಇದೆ (ide)", "english": "is "},
            {"kannada": "ಬಿಸಿ (bisi)", "english": "hot "}, {"kannada": "ತಣ್ಣಗೆ (taNNage)", "english": "cold (for things) "},
            {"kannada": "ಹೌದು (havdu)", "english": "yes "}, {"kannada": "ಸ್ವಲ್ಪ (svalpa)", "english": "little "},
            {"kannada": "ಎಷ್ಟು (eshTu)", "english": "how much/how many "}, {"kannada": "ಸಾಕು (saaku)", "english": "enough "},
            {"kannada": "ಮನೆ (mane)", "english": "house "}, {"kannada": "ಹತ್ತಿರ (hattira)", "english": "near "},
            {"kannada": "ಬಾಡಿಗೆ (baaDige)", "english": "rent "}, {"kannada": "ತಿಂಗಳು (tingaLu)", "english": "month "}
        ],
        "notes": [
            "ಇಲ್ಲ (illa) - no (negation of existence) ", # PDF page 4 note is "illa-no(negation of existence);", not "illa-no; #alla-not so"
            "ಅಲ್ಲ (alla) - not (negation of a statement) "
        ],
        "exercises": [
            {"type": "question", "kannada": "ನಿಮಗೆ ಒಂದು ಚಪಾತಿ ಸಾಕ? (nimage ondu caapaati saakaa?)", "english_prompt": "Is one chapati enough for you? "},
            {"type": "question", "kannada": "ನಿಮಗೆ ಕಾಫಿ ಬೇಕಾ? (nimage coffee beekaa?)", "english_prompt": "Do you want coffee? (tea/doose/iDli/...) "},
            {"type": "question", "kannada": "ನಿಮ್ಮ ಮನೆಯ ಹತ್ತಿರ ಏನು ಇದೆ? (nimma maneya hattira eenu ide?)", "english_prompt": "What is near your house? "}
        ]
    }
]

# Placeholder for remaining lessons (4 to 14)
# For a full app, populate these with actual content from the PDF.
for i in range(4, 15):
    lesson_exists = any(l['id'] == i for l in lessons_data)
    if not lesson_exists:
        lessons_data.append({
            "id": i,
            "title": f"ಪಾಠ {i}: (บทเรียนที่ {i}: Placeholder Title)", # Using Kannada number for consistency
            "source_pdf_page_start": 0, 
            "source_pdf_page_end": 0,
            "dialogue": [{"kannada": "ಮಾದರಿ ಸಂಭಾಷಣೆ... (maadari sambhaaShaNe...)", "english": "Sample dialogue..."}],
            "vocabulary": [{"kannada": "ಶಬ್ದ (shabda)", "english": "word"}],
            "notes": ["ಮಾದರಿ ಟಿಪ್ಪಣಿ. (maadari TippaNi.) - Sample note."],
            "exercises": [{"type": "question", "kannada": "ಮಾದರಿ ಪ್ರಶ್ನೆ? (maadari prashne?)", "english_prompt": "Sample Question?"}]
        })

# --- FLASK ROUTES ---
@app.route('/')
def index():
    # Sort lessons by ID to ensure they are listed in order
    sorted_lessons = sorted(lessons_data, key=lambda x: x['id'])
    return render_template('index.html', lessons=sorted_lessons)

@app.route('/lesson/<int:lesson_id>')
def lesson_detail(lesson_id):
    lesson = next((l for l in lessons_data if l['id'] == lesson_id), None)
    if lesson is None:
        abort(404)
    return render_template('lesson_detail.html', lesson=lesson, num_lessons=len(lessons_data))

@app.route('/lesson/<int:lesson_id>/vocabulary')
def lesson_vocabulary(lesson_id):
    lesson = next((l for l in lessons_data if l['id'] == lesson_id), None)
    if lesson is None:
        abort(404)
    return render_template('vocabulary_practice.html', lesson=lesson)

@app.route('/lesson/<int:lesson_id>/exercises')
def lesson_exercises(lesson_id):
    lesson = next((l for l in lessons_data if l['id'] == lesson_id), None)
    if lesson is None:
        abort(404)
    return render_template('exercises.html', lesson=lesson)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)