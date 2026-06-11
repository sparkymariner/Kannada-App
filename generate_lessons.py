import json

def get_lesson_4():
    return {
        "id": 4,
        "title": "ಪಾಠ ೪: ನಿಮಗೆ ಕನ್ನಡ ಗೊತ್ತಾ? (paaTha 4: nimage kannaDa gottaa? - Do you know Kannada?)",
        "source_pdf_page_start": 5,
        "source_pdf_page_end": 5,
        "dialogue": [
            {"kannada": "ಎ: ನಿಮಗೆ ಕನ್ನಡ ಗೊತ್ತಾ? (A: nimage kannaDa gottaa?)", "english": "Do you know Kannada?"},
            {"kannada": "ಬಿ: ಹೌದು. ನನಗೆ ಕನ್ನಡ ಚೆನ್ನಾಗಿ ಗೊತ್ತು. ಅದು ನನ್ನ ಮಾತೃಭಾಷೆ. ನಿಮಗೆ ಕನ್ನಡ ಗೊತ್ತಾ? (B: haudu. nanage kannaDa cennaagi gottu. adu nanna maatrubhaashe. nimage kannaDa gottaa?)", "english": "Yes. I know Kannada very well. It is my mother tongue. Do you know Kannada?"},
            {"kannada": "ಎ: ನನಗೆ ಕನ್ನಡ ಗೊತ್ತಿಲ್ಲ. ನನಗೆ ಹಿಂದಿ ಚೆನ್ನಾಗಿ ಗೊತ್ತು. ಅದು ನನ್ನ ಮಾತೃಭಾಷೆ. (A: nanage kannaDa gottilla. nanage hindi cennaagi gottu. adu nanna maatrubhaashe.)", "english": "I don't know Kannada. I know Hindi very well. It is my mother tongue."},
            {"kannada": "ಬಿ: ಹೌದಾ? ತುಂಬಾ ಸಂತೋಷ. ಕನ್ನಡ ತುಂಬಾ ಸುಂದರ ಭಾಷೆ, ಸುಲಭ ಭಾಷೆ, ಸರಳ ಭಾಷೆ, ಮಧುರ ಭಾಷೆ, ಮತ್ತು ಪ್ರಾಚೀನ ಭಾಷೆ. (B: haudaa? tumba santoosha. kannaDa tumba sundara bhaaashe, sulabha bhaashe, saraLa bhaashe, madhura bhaashe, mattu praaciina bhaashe.)", "english": "Is it? Very glad/happy. Kannada is a very beautiful language, easy language, simple language, sweet language, and an ancient language."},
            {"kannada": "ಎ: ಹೌದಾ! ನಿಮಗೆ ಯಾವ ಯಾವ ಭಾಷೆ ಗೊತ್ತು? (A: haudaa! nimage yaava yaava bhaashe gottu?)", "english": "Is it so! Which are the languages you know?"},
            {"kannada": "ಬಿ: ನನಗೆ ಕನ್ನಡ ಚೆನ್ನಾಗಿ ಮಾತಾಡೋಕೆ ಗೊತ್ತು, ಇಂಗ್ಲಿಷ್ ಸುಮಾರಾಗಿ ಮಾತಾಡೋಕೆ ಗೊತ್ತು ಮತ್ತು ಹಿಂದಿ ಸ್ವಲ್ಪ ಸ್ವಲ್ಪ ಮಾತಾಡೋಕೆ ಗೊತ್ತು. (B: nanage kannaDa cennaagi maataaDooke gottu, English sumaaragi maataaDooke gottu mattu, hindi svalpa svalpa maataaDooke gottu.)", "english": "I know Kannada to speak nicely, English to speak moderately, and Hindi to speak little."},
            {"kannada": "ಎ: ನಿಮಗೆ ಹಿಂದಿ ಓದೋಕೆ ಮತ್ತು ಬರೆಯೋಕೆ ಗೊತ್ತಾ? (A: nimage hindi oodooke mattu bariyooke gottaa?)", "english": "Do you know reading and writing Hindi?"},
            {"kannada": "ಬಿ: ನನಗೆ ಹಿಂದಿ ಓದೋಕೆ ಮತ್ತು ಬರೆಯೋಕೆ ಗೊತ್ತಿಲ್ಲ. (B: nanage hindi oodooke mattu bariyooke gottilla.)", "english": "I don't know reading and writing Hindi."}
        ],
        "vocabulary": [
            {"kannada": "ಗೊತ್ತು (gottu)", "english": "know"},
            {"kannada": "ಗೊತ್ತಿಲ್ಲ (gottilla)", "english": "don't know"},
            {"kannada": "ಚೆನ್ನಾಗಿ (cennaagi)", "english": "nicely/to good extent"},
            {"kannada": "ಸುಮಾರಾಗಿ (sumaaraagi)", "english": "so so/to some extent/average"},
            {"kannada": "ಆದರೆ (aadare)", "english": "but"},
            {"kannada": "ಯಾವ (yaava)", "english": "which"},
            {"kannada": "ಸುಲಭ (sulabha)", "english": "easy"},
            {"kannada": "ಇಷ್ಟ (ishTa)", "english": "like"},
            {"kannada": "ಮಾತಾಡೋಕೆ (maataaDooke)", "english": "to speak"},
            {"kannada": "ಓದೋಕೆ (oodooke)", "english": "to read"},
            {"kannada": "ಬರೆಯೋಕೆ (bareyooke)", "english": "to write"},
            {"kannada": "ಕಲಿಯೋಕೆ (kaliyooke)", "english": "to learn"}
        ],
        "notes": [
            "beeku > beekaa?; santoosha > santooshaanaa?; raste > rasteenaa?; nadi > nadiinaa?"
        ],
        "exercises": [
            {"type": "question", "kannada": "ನಿಮಗೆ ಯಾವ ಯಾವ ಭಾಷೆ ಗೊತ್ತು? (nimage yaava yaava bhaashe gottu?)", "english_prompt": "Which languages do you know?"},
            {"type": "question", "kannada": "ನಿಮಗೆ ಕನ್ನಡ ಮಾತಾಡೋಕೆ ಚೆನ್ನಾಗಿ ಗೊತ್ತಾ? ಸ್ವಲ್ಪ ಸ್ವಲ್ಪ ಗೊತ್ತಾ? (nimage kannaDa mataaDooke cennaagi gottaa? svalpa, svalpa gottaa?)", "english_prompt": "Do you know how to speak Kannada well or a little?"},
            {"type": "question", "kannada": "ನಿಮಗೆ ಎಷ್ಟು ಭಾಷೆ ಗೊತ್ತು? (nimage eshTu bhaashe gottu?)", "english_prompt": "How many languages do you know?"}
        ]
    }

def get_lesson_5():
    return {
        "id": 5,
        "title": "ಪಾಠ ೫: ನನಗೆ ಮೇಷ್ಟ್ರ ಕೆಲಸ ಇಷ್ಟ (paaTha 5: nanage meeshTra kelasa ishTa - I like teacher's job)",
        "source_pdf_page_start": 6,
        "source_pdf_page_end": 6,
        "dialogue": [
            {"kannada": "ಎ: ನಿಮಗೆ ಎಂಜಿನಿಯರ್ ಕೆಲಸ ಇಷ್ಟಾನಾ, ಅಥವಾ ಮೇಷ್ಟ್ರ ಕೆಲಸ ಇಷ್ಟಾನಾ? (A: nimage engineer kelasa ishTaanaa, athava meeshTra kelasa ishTaanaa?)", "english": "Do you like engg. profession, or teacher’s profession?"},
            {"kannada": "ಬಿ: ನನಗೆ ಎಂಜಿನಿಯರ್ ಕೆಲಸ ಇಷ್ಟ. ಮೇಷ್ಟ್ರ ಕೆಲಸ ಇಷ್ಟ ಇಲ್ಲ. (B: nanage engineer kelasa ishTa. meesTra kelasa ishTa illa.)", "english": "I like engg. profession. I don’t like teacher’s profession."},
            {"kannada": "ಎ: ಮೇಷ್ಟ್ರ ಕೆಲಸ ಯಾಕೆ ಇಷ್ಟ ಇಲ್ಲ? (A: meeshTra kelasa yaake ishTa illa?)", "english": "Why do you not like teacher’s job?"},
            {"kannada": "ಬಿ: ಯಾಕೆ ಅಂದರೆ ಮೇಷ್ಟ್ರ ಕೆಲಸ ಕಷ್ಟ. ನಿಮಗೆ ಮೇಷ್ಟ್ರ ಕೆಲಸ ಇಷ್ಟಾನಾ? (B: yaake andare meeshTra kelasa kashTa. nimage meesTra kelasa ishTaanaa?)", "english": "Because, teacher’s job is difficult. Do you like teacher’s job?"},
            {"kannada": "ಎ: ಹೌದು. ನನಗೆ ಮೇಷ್ಟ್ರ ಕೆಲಸ ತುಂಬಾ ಇಷ್ಟ. ಯಾಕೆ ಅಂದರೆ ನನಗೆ ವಿದ್ಯಾರ್ಥಿಗಳು ಇಷ್ಟ. (A: haudu. nanage meeshTra kelasa tumbaa ishTa. yaake andare nanage vidyaarthigaLu ishTa.)", "english": "Yes. I like teacher’s job very much. Because I like students."},
            {"kannada": "ಬಿ: ನಿಮಗೆ ಕನ್ನಡ ಇಷ್ಟಾನಾ? ಇಂಗ್ಲಿಷ್ ಇಷ್ಟಾನಾ? (B: nimage kannaDa ishTaanaa? English ishTaanaa?)", "english": "Do you like Kannada or English?"},
            {"kannada": "ಎ: ನನಗೆ ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಎರಡೂ ಇಷ್ಟ. ಆದರೆ ಕನ್ನಡ ಜಾಸ್ತಿ ಇಷ್ಟ. (A: nanage kannaDa mattu english eraDuu ishta. aadare kannaDa jaasti ishTa.)", "english": "I like both Kannada and English. But I like Kannada more."},
            {"kannada": "ಬಿ: ನಿಮಗೆ ನಿಮ್ಮ ತಾಯಿ ಇಷ್ಟಾನಾ, ಅಥವಾ ನಿಮ್ಮ ತಂದೆ ಇಷ್ಟಾನಾ? (B: nimage nimma taayi ishTaanaa, athava nimma tande ishTaanaa?)", "english": "Do you like your mother or your father?"},
            {"kannada": "ಎ: ನನಗೆ ನಮ್ಮ ತಾಯಿ ಮತ್ತು ತಂದೆ ಇಬ್ಬರೂ ಇಷ್ಟ. (A: nanage namma taayi mattu tande ibbaruu ishTa.)", "english": "I like both my mother and father."}
        ],
        "vocabulary": [
            {"kannada": "ಕೆಲಸ (kelasa)", "english": "job/profession/work"},
            {"kannada": "ಮೇಷ್ಟ್ರು (meeshTru)", "english": "teacher"},
            {"kannada": "ಒಂದು (ondu)", "english": "one"},
            {"kannada": "ಒಬ್ಬರು (obbaru)", "english": "one person (human)"},
            {"kannada": "ಎರಡು (eraDu)", "english": "two"},
            {"kannada": "ಇಬ್ಬರು (ibbaru)", "english": "two persons"},
            {"kannada": "ಎರಡೂ (eraDuu)", "english": "both (non-human)"},
            {"kannada": "ಇಬ್ಬರೂ (ibbaruu)", "english": "both (human)"},
            {"kannada": "ಇಷ್ಟ (ishTa)", "english": "like"},
            {"kannada": "ಆಟ (aaTa)", "english": "game"},
            {"kannada": "ಯಾಕೆ ಅಂದರೆ (yaake andare)", "english": "why because"},
            {"kannada": "ಕಷ್ಟ (kashTa)", "english": "difficult"}
        ],
        "notes": [
            "Certain verbs and their negative forms do not take tense and personal markers like regular verbs: (eg: nanage niiru beeku; nimage eraDu iDli saakaa?; nanage kannaDa gottu; naayige haalu ishTa)",
            "Generally beeDi is used as negative form of beeku. It is hon. singular/polite/plural form.",
            "-ge is the dative case marker which denotes to or for as follows: naanu > nanage; naavu > namage; niivu > nimage; avaru > avarige",
            "All negative forms of the verbs and nouns in the interrogative forms will take -v as addition with –aa; (eg: beeDa > beeDvaa?; gottilla > gottilvaa? alla > alvaa?)"
        ],
        "exercises": [
            {"type": "question", "kannada": "ನಿಮಗೆ ಯಾವ ಆಟ ಇಷ್ಟ? (nimage yaava aaTa ishTa?)", "english_prompt": "Which game do you like?"},
            {"type": "question", "kannada": "ನಿಮಗೆ ಕನ್ನಡ ಯಾಕೆ ಇಷ್ಟ? (nimage kannaDa yaake ishTa?)", "english_prompt": "Why do you like Kannada?"},
            {"type": "question", "kannada": "ನಿಮಗೆ ಜಿಲೇಬಿ ಬೇಡ್ವಾ? (nimage jileebi beeDvaa?)", "english_prompt": "Don't you want Jalebi?"}
        ]
    }

def get_lesson_6():
    return {
        "id": 6,
        "title": "ಪಾಠ ೬: ಒಳ್ಳೆಯ ಕಾಲೇಜು (paaTha 6: oLLeya college - Good College)",
        "source_pdf_page_start": 7,
        "source_pdf_page_end": 7,
        "dialogue": [
            {"kannada": "ಎ: ಬೆಂಗಳೂರಲ್ಲಿ ಒಳ್ಳೆಯ ಎಂಜಿನಿಯರಿಂಗ್ ಕಾಲೇಜು ಯಾವುದು? (A: bengaLuuralli oLLeya engg. college yaavudu?)", "english": "In Bangalore, which is the good engineering college?"},
            {"kannada": "ಬಿ: ಬೆಂಗಳೂರಲ್ಲಿ ಆರ್ ವಿ ಸಿ ಇ (RVCE) ಒಳ್ಳೆಯ ಕಾಲೇಜು. (B: bengaLuuralli RVCE oLLeya college.)", "english": "In Bangalore, RVCE is a good college."},
            {"kannada": "ಎ: ಅದು ಹೊಸ ಕಾಲೇಜಾ ಅಥವಾ ಹಳೆಯ ಕಾಲೇಜಾ? (A: adu hosa collegeaa athava haLeya collegeaa?)", "english": "Is it a new college or an old college?"},
            {"kannada": "ಬಿ: ಅದು ತುಂಬಾ ಹಳೆಯ ಕಾಲೇಜು. (B: adu tumba haLeya college.)", "english": "It is very old college."},
            {"kannada": "ಎ: ಅದು ಚಿಕ್ಕ ಕಾಲೇಜಾ? ಅಥವಾ ದೊಡ್ಡ ಕಾಲೇಜಾ? (A: adu cikka collegeaa? athava doDDa collegeaa?)", "english": "Is it a small college or a big college?"},
            {"kannada": "ಬಿ: ಅದು ದೊಡ್ಡ ಕಾಲೇಜು. (B: adu doDDa college.)", "english": "It is a big college."},
            {"kannada": "ಎ: ಕಾಲೇಜು ವಾತಾವರಣ ಚೆನ್ನಾಗಿದೆಯಾ? (A: college vaataavaraNa cennaagideyaa?)", "english": "Is the environment of the college nice?"},
            {"kannada": "ಬಿ: ಹೌದು, ತುಂಬಾ ಚೆನ್ನಾಗಿದೆ. (B: haudu, tumba cennaagide.)", "english": "Yes, it is very fine/nice."},
            {"kannada": "ಎ: ಅಧ್ಯಾಪಕರು ಚೆನ್ನಾಗಿದ್ದಾರಾ? (A: adhyaapakaru cennaagiddaaraa?)", "english": "Are the teachers nice?"},
            {"kannada": "ಬಿ: ಹೌದು, ಅಧ್ಯಾಪಕರು ಕೂಡ ತುಂಬಾ ಚೆನ್ನಾಗಿದ್ದಾರೆ. (B: haudu, adhyaapakaru kuuDa tumbaa cennaagiddaare.)", "english": "Yes, teachers are also very good."},
            {"kannada": "ಎ: ಹೌದಾ! ತುಂಬಾ ಸಂತೋಷ. ಬೆಂಗಳೂರು ಎಂತಹ ನಗರ? (A: haudaa! tumbaa santoosha. bengaLuuru entaha nagara?)", "english": "Yes, very glad. What type/kind of a city is Bangalore?"},
            {"kannada": "ಬಿ: ಬೆಂಗಳೂರು ತುಂಬಾ ಸುಂದರ ನಗರ. (B: bengaLuuru tumba sundara nagara.)", "english": "Bangalore is a very beautiful city."}
        ],
        "vocabulary": [
            {"kannada": "ಒಳ್ಳೆಯ (oLLeya)", "english": "good"},
            {"kannada": "ಕೆಟ್ಟ (keTTa)", "english": "bad"},
            {"kannada": "ಚಿಕ್ಕ (cikka)", "english": "small"},
            {"kannada": "ದೊಡ್ಡ (doDDa)", "english": "big"},
            {"kannada": "ಹೊಸ (hosa)", "english": "new"},
            {"kannada": "ಹಳೆಯ (haLeya)", "english": "old"},
            {"kannada": "ವಾತಾವರಣ (vaataavaraNa)", "english": "environment/atmosphere"},
            {"kannada": "ಕೂಡ (kuuDa)", "english": "also"},
            {"kannada": "ಬಹಳ (bahaLa)", "english": "many"},
            {"kannada": "ಎಂತಹ (entaha)", "english": "what type of"},
            {"kannada": "ದೇಶ (deeSa)", "english": "country"},
            {"kannada": "ರಾಜ್ಯ (raajya)", "english": "state"},
            {"kannada": "ಪುಸ್ತಕ (pustaka)", "english": "book"},
            {"kannada": "ನದಿ (nadi)", "english": "river"}
        ],
        "notes": [
            "oLLeya, keTTa, hosa, haLeya – are qualitative adjectives.",
            "doDDa, chikka – are quantitative adjectives.",
            "tumba – is an intensifier.",
            "entaha – is a qualitative interrogative adjective."
        ],
        "exercises": [
            {"type": "question", "kannada": "ಭಾರತ ಎಂತಹ ದೇಶ? (bhaarata entaha deeSa?)", "english_prompt": "What kind of country is India?"},
            {"type": "question", "kannada": "ಕಾವೇರಿ ನದಿ ಚಿಕ್ಕ ನದಿನಾ? (kaaveeri nadi cikka nadiinaa?)", "english_prompt": "Is Kaveri river a small river?"},
            {"type": "question", "kannada": "ನಿಮ್ಮ ಕನ್ನಡ ತರಗತಿ ಚೆನ್ನಾಗಿದೆಯಾ? (nimma kannaDa taragati cennaagideyaa?)", "english_prompt": "Is your Kannada class good?"}
        ]
    }

def main():
    with open('lessons_data.json', 'r', encoding='utf-8') as f:
        lessons_data = json.load(f)
    
    # Check if lessons already exist
    existing_ids = [l['id'] for l in lessons_data]
    
    if 4 not in existing_ids: lessons_data.append(get_lesson_4())
    if 5 not in existing_ids: lessons_data.append(get_lesson_5())
    if 6 not in existing_ids: lessons_data.append(get_lesson_6())

    with open('lessons_data.json', 'w', encoding='utf-8') as f:
        json.dump(lessons_data, f, ensure_ascii=False, indent=4)
        
if __name__ == "__main__":
    main()
