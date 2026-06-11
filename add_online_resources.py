import json

def get_lesson_7():
    return {
        "id": 7,
        "title": "ಪಾಠ ೭: ದೈನಂದಿನ ಅವಶ್ಯಕ ವಾಕ್ಯಗಳು (paaTha 7: dainandina avaSyaka vaakyagaLu - Daily Survival Phrases)",
        "source_pdf_page_start": 0,
        "source_pdf_page_end": 0,
        "dialogue": [
            {"kannada": "ಎ: ಇದು ಎಷ್ಟು? (A: idu eshTu?)", "english": "How much is this?"},
            {"kannada": "ಎ: ಸ್ವಲ್ಪ ಕಡಿಮೆ ಮಾಡಿ. (A: svalpa kaDime maaDi.)", "english": "Please reduce it a little. (Bargaining)"},
            {"kannada": "ಎ: ಬಸ್ ಸ್ಟಾಪ್ ಎಲ್ಲಿದೆ? (A: bus stop ellide?)", "english": "Where is the bus stop?"},
            {"kannada": "ಎ: ನನಗೆ ಕನ್ನಡ ಗೊತ್ತಿಲ್ಲ. (A: nanage kannaDa gottilla.)", "english": "I don't know Kannada."},
            {"kannada": "ಎ: ನೀವು ಇಂಗ್ಲಿಷ್ ಮಾತಾಡ್ತೀರಾ? (A: niivu english maataaDtiiraa?)", "english": "Do you speak English?"},
            {"kannada": "ಎ: ದಯವಿಟ್ಟು ನಿಧಾನವಾಗಿ ಮಾತಾಡಿ. (A: dayaviTTu nidhaanavaagi maataaDi.)", "english": "Please speak slowly."},
            {"kannada": "ಎ: ಊಟ ಆಯ್ತಾ? (A: uuTa aaythaa?)", "english": "Had your lunch/dinner?"}
        ],
        "vocabulary": [
            {"kannada": "ಹೌದು (haudu)", "english": "yes"},
            {"kannada": "ಇಲ್ಲ (illa)", "english": "no"},
            {"kannada": "ಧನ್ಯವಾದಗಳು (dhanyavaadagaLu)", "english": "thank you"},
            {"kannada": "ದಯವಿಟ್ಟು (dayaviTTu)", "english": "please"},
            {"kannada": "ಕ್ಷಮಿಸಿ (kshamisi)", "english": "sorry/excuse me"},
            {"kannada": "ನೀರು (niiru)", "english": "water"},
            {"kannada": "ಊಟ (uuTa)", "english": "food/meal"},
            {"kannada": "ಹೋಗೋಣ (hoogooNa)", "english": "let's go"}
        ],
        "notes": [
            "These sentences are sourced from high-frequency phrase lists for surviving in Bangalore.",
            "'uuTa aaythaa?' is practically a greeting in Kannada, much like 'how are you?'"
        ],
        "exercises": [
            {"type": "question", "kannada": "ನೀವು ಇಂಗ್ಲಿಷ್ ಮಾತಾಡ್ತೀರಾ? (niivu english maataaDtiiraa?)", "english_prompt": "Translate 'Do you speak English?'"},
            {"type": "question", "kannada": "ದಯವಿಟ್ಟು ನಿಧಾನವಾಗಿ ಮಾತಾಡಿ. (dayaviTTu nidhaanavaagi maataaDi.)", "english_prompt": "Translate 'Please speak slowly.'"}
        ]
    }

def main():
    with open('lessons_data.json', 'r', encoding='utf-8') as f:
        lessons_data = json.load(f)
    
    existing_ids = [l['id'] for l in lessons_data]
    if 7 not in existing_ids:
        lessons_data.append(get_lesson_7())

    with open('lessons_data.json', 'w', encoding='utf-8') as f:
        json.dump(lessons_data, f, ensure_ascii=False, indent=4)
        
if __name__ == "__main__":
    main()
