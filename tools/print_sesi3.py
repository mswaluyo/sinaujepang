import json

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'r', encoding='utf-8') as f:
    kuda = json.load(f)

for idx in range(29, 41):
    q = kuda[idx]
    ans = q.get('answer')
    corr = q['options'][ans]['text'] if ans is not None else None
    print(f"No {q['no']} (Sesi {q['sec_no']}): Ans={corr} | Aud={q.get('audio')}")
    print("   Q:", q.get('question') or q.get('title'))
    print("   Opts:", [o['text'] for o in q['options']])
