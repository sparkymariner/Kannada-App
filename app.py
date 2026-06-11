from flask import Flask, render_template, abort

app = Flask(__name__)

# --- LESSON DATA ---
import json
import os

data_file = os.path.join(os.path.dirname(__file__), 'lessons_data.json')
with open(data_file, 'r', encoding='utf-8') as f:
    lessons_data = json.load(f)

# Placeholder for remaining lessons (7 to 14)
# For a full app, populate these with actual content from the PDF.
for i in range(7, 15):
    lesson_exists = any(l['id'] == i for l in lessons_data)
    if not lesson_exists:
        lessons_data.append({
            "id": i,
            "title": f"ಪಾಠ {i}: (Lesson {i}: Placeholder Title)", # Using Kannada number for consistency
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

import random
@app.route('/lesson/<int:lesson_id>/exercises')
def lesson_exercises(lesson_id):
    lesson = next((l for l in lessons_data if l['id'] == lesson_id), None)
    if lesson is None:
        abort(404)
        
    challenges = []
    import re
    
    # 1. Vocab translation (English to Kannada transliteration)
    for v in lesson.get("vocabulary", []):
        k_full = v["kannada"]
        m = re.search(r'\((.*?)\)', k_full)
        translit = m.group(1).strip() if m else k_full
        
        challenges.append({
            "type": "translate",
            "prompt": f"Translate to Kannada: {v['english']}",
            "expected": translit,
            "kannada_script": k_full.split('(')[0].strip()
        })
        
    # 2. Dialogue translation
    for d in lesson.get("dialogue", []):
        k_full = d["kannada"]
        m = re.search(r'\((.*?)\)', k_full)
        if m:
            translit = m.group(1).strip()
            translit = re.sub(r'^[A-Za-z]+:\s*', '', translit)
        else:
            translit = k_full
            
        challenges.append({
            "type": "translate",
            "prompt": f"Translate: {d['english']}",
            "expected": translit,
            "kannada_script": k_full.split('(')[0].strip()
        })
        
    random.shuffle(challenges)
    challenges = challenges[:10] # limit to 10 questions per session
    
    return render_template('exercises.html', lesson=lesson, challenges_json=json.dumps(challenges))

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)