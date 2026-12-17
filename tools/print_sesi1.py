import json

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'r', encoding='utf-8') as f:
    kuda = json.load(f)

for idx in range(15):
    q = kuda[idx]
    print(f"=== SOAL {q['no']} (Sesi {q['sec_no']}) ===")
    print("Question/Title:", q.get('question') or q.get('title'))
    print("Answer index:", q.get('answer'), "->", q['options'][q['answer']]['text'] if q.get('answer') is not None else None)
    print("Options:", [o['text'] for o in q['options']])
