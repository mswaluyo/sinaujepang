import json

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'r', encoding='utf-8') as f:
    kuda = json.load(f)

for idx in range(41, 53):
    q = kuda[idx]
    ans = q.get('answer')
    corr = q['options'][ans]['text'] if ans is not None else None
    print(f"No {q['no']} (Sesi {q['sec_no']}): Ans={corr} | Img={q.get('image')}")
    print("   Q:", q.get('question') or q.get('title'))
    print("   Opts:", [o['text'] for o in q['options']])
