import json

path = 'public/quizzes/kudamono2612-quiz/quiz-data.json'
with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for q in data:
    if q.get('no') == 7:
        print('Before:', q['answer'], q['kunci_id'], [o['text'] for o in q['options']])
        for i, opt in enumerate(q['options']):
            if opt['text'] == 'いきませんか':
                opt['is_correct'] = True
                q['answer'] = i
                q['kunci_id'] = opt['text']
            else:
                opt['is_correct'] = False
        
        q['trans'] = "A: Yamada-san, besok maukah pergi makan bersama di restoran?\nB: Kalau begitu, ayo kita pergi!"
        q['trans_rom'] = "A: Yamada-san, ashita wa resutoran de issho ni tabe ni ikimasen ka.\nB: Ja, ikimashou."
        q['analisis'] = "[MNN Bab 6 & Bab 13 - Ajakan Sopan (~masen ka)] Pola kalimat ajakan sopan untuk menawarkan kegiatan bersama kepada lawan bicara adalah bentuk kata kerja ~masen ka (～ませんか) yang berarti 'maukah...?'. Kalimat A: '一緒に食べに行きませんか' (Maukah pergi makan bersama?). Respon pembicara B menyetujui ajakan tersebut dengan: 'じゃ、行きましょう' (Kalau begitu, ayo pergi!). Pilihan yang benar adalah いきませんか."
        
        q['opt_detail'] = [
            {
                'kana': 'いってもいいですか [ 行ってもいいですか ]',
                'rom': 'itte mo ii desu ka',
                'arti': 'apakah boleh pergi?',
                'alasan': 'Merupakan ungkapan meminta izin (~te mo ii desu ka), bukan mengajak orang lain melakukan kegiatan bersama.'
            },
            {
                'kana': 'いきましょう [ 行きましょう ]',
                'rom': 'ikimashou',
                'arti': 'ayo kita pergi',
                'alasan': 'Merupakan bentuk ajakan langsung / respon persetujuan oleh B, bukan pertanyaan pembuka ajakan A.'
            },
            {
                'kana': 'いきませんか [ 行きませんか ]',
                'rom': 'ikimasen ka',
                'arti': 'maukah pergi?',
                'alasan': 'Benar. Pola ajakan sopan (~masen ka) berpasangan dengan tujuan ~ni ikimasu (食べに行きませんか), disambut B dengan ~mashou.'
            }
        ]
        print('After:', q['answer'], q['kunci_id'], [o['text'] for o in q['options'] if o['is_correct']])

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('Updated successfully')
