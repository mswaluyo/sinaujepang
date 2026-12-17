import json

with open('public/quizzes/kudamono2612-tambahan-quiz/quiz-data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Detailkan 9 soal tambahan agar mengikuti format orimasu2-quiz lengkap dengan 3 kotak ulasan
enriched_tambahan = []

for q in data:
    no = q['no']
    sec_no = q['sec_no']
    sec = q['section']
    opts = q['options']
    ans = q['answer']
    
    # ensure opt_detail exists
    opt_detail = []
    for opt in opts:
        txt = opt['text']
        opt_detail.append({
            "kana": txt,
            "rom": "-",
            "arti": txt,
            "alasan": f"Jawaban/opsi catatan arsip untuk butir soal tambahan ini ({txt})."
        })
    
    trans = q.get('trans') or "Catatan kisi-kisi dan butir soal residu/duplikat dari ujian asli."
    analisis = f"[MNN Catatan Kisi-Kisi Ujian] Pembahasan butir soal tambahan nomor {no} ({sec}). Soal ini merupakan catatan rekaman ingatan peserta/duplikasi dari sesi ujian yang disimpan untuk referensi pengayaan kosakata dan tata bahasa Minna no Nihongo."
    
    enriched_tambahan.append({
        "no": no,
        "sec_no": sec_no,
        "section": sec,
        "image": q.get('image'),
        "audio": q.get('audio') or "",
        "title": q.get('title') or q.get('question'),
        "question": q.get('question'),
        "trans": trans,
        "trans_rom": q.get('trans_rom') or "-",
        "analisis": analisis,
        "options": opts,
        "answer": ans,
        "opt_detail": opt_detail
    })

with open('public/quizzes/kudamono2612-tambahan-quiz/quiz-data.json', 'w', encoding='utf-8') as f:
    json.dump(enriched_tambahan, f, ensure_ascii=False, indent=2)

print("SUCCESS: kudamono2612-tambahan-quiz updated!")
