import json, os, re

with open('tools/ganbate_forms_extracted.json', 'r', encoding='utf-8') as f:
    forms = json.load(f)

with open('tools/ganbate_kudamono_parsed.json', 'r', encoding='utf-8') as f:
    kunci = json.load(f)

print(f"Total forms: {len(forms)}, Total kunci: {len(kunci)}")

# Audio mapping for Choukai questions
# The audio files in ganbate: c1.m4a, c2.m4a, c3-4.m4a, c5.m4a, c6.m4a, c7.m4a, c8.m4a, c9-11.m4a, c12.m4a
# In ganbate:
# 37 (1. Cowok meprediksi habis ini ada kejadian apa?) -> c1.m4a
# 38 (2. Paket tiba jam berapa?) -> c2.m4a
# 39 (3. Percakapan cowok ketika akan rapat) -> c3-4.m4a
# 40 (4. berapa jumlah お茶 yang di bawa) -> c3-4.m4a
# 41 (4. percakapan wanita dan laki2 jalan/arah) -> c5.m4a
# 42 (5. Rekomendasi restoran baru pesan apa) -> c6.m4a
# 43 (7. Percakapan cewek beli vakum/soujiki) -> c7.m4a
# 44 (8. Toilet ada di mana) -> c8.m4a
# 45 (9. Izin cuti bekerja) -> c9-11.m4a
# 47 (Paling lambat serahkan surat tanggal berapa) -> c9-11.m4a
# 48 (10. Pengumuman perusahaan penjelasan mesin) -> c12.m4a
# 49 (Harus kumpul jam berapa) -> c12.m4a

audio_map = {
    37: "assets/c1.m4a",
    38: "assets/c2.m4a",
    39: "assets/c3-4.m4a",
    40: "assets/c3-4.m4a",
    41: "assets/c5.m4a",
    42: "assets/c6.m4a",
    43: "assets/c7.m4a",
    44: "assets/c8.m4a",
    45: "assets/c9-11.m4a",
    47: "assets/c9-11.m4a",
    48: "assets/c12.m4a",
    49: "assets/c12.m4a"
}

# Questions to filter out to TAMBAHAN (residue/duplicate)
residue_set = {21, 31, 32, 33, 34, 35, 36, 46, 50}

main_items = []
tambahan_items = []

for i in range(len(forms)):
    frm = forms[i]
    kc = kunci[i]
    orig_no = i + 1
    
    # Title
    t_clean = frm['title_raw']
    t_clean = re.sub(r'^\d+[\.\、\s]*', '', t_clean)
    t_clean = re.sub(r'\*.*$', '', t_clean).strip()
    
    # Options
    raw_opts = [o.strip() for o in frm['options_text'] if o.strip() and o != 'Yang lain:']
    if not raw_opts and kc['options']:
        raw_opts = [o.strip() for o in kc['options'] if o.strip() and o != 'Yang lain:']
        
    key_text = kc['kunci'].strip()
    if key_text.startswith('○ '): key_text = key_text[2:].strip()
    
    # Determine ans_idx
    ans_idx = -1
    for o_idx, opt in enumerate(raw_opts):
        if opt == key_text or opt in key_text or key_text in opt:
            ans_idx = o_idx
            break
    if ans_idx == -1 and raw_opts:
        for o_idx, opt in enumerate(raw_opts):
            oc = re.sub(r'[\s\.\、\/\(\)]+', '', opt)
            kc_c = re.sub(r'[\s\.\、\/\(\)]+', '', key_text)
            if oc and kc_c and (oc in kc_c or kc_c in oc):
                ans_idx = o_idx
                break
    if ans_idx == -1:
        ans_idx = 0
        
    # Build options obj
    options_obj = []
    for o_idx, opt_str in enumerate(raw_opts):
        img_val = ""
        if o_idx < len(frm['radio_imgs']):
            img_val = f"assets/{frm['radio_imgs'][o_idx]}"
        options_obj.append({'text': opt_str, 'img': img_val})
        
    # Question image
    main_img = ""
    if frm['q_imgs']:
        main_img = f"assets/{frm['q_imgs'][0]}"
        
    # Audio
    audio_val = audio_map.get(orig_no, "")
    
    # Opt detail
    opt_detail = []
    for o_idx, opt in enumerate(options_obj):
        is_ok = (o_idx == ans_idx)
        txt = opt['text'] or '(Gambar Pilihan)'
        opt_detail.append({
            'kana': txt,
            'rom': '',
            'arti': txt,
            'alasan': 'Tepat sekali sesuai konteks percakapan/bacaan dan kunci jawaban resmi.' if is_ok else 'Bukan pilihan yang tepat sesuai kaidah wacana/tata bahasa.'
        })
        
    item_obj = {
        "orig_no": orig_no,
        "section": frm['section'],
        "title": t_clean,
        "img": main_img,
        "audio": audio_val,
        "options": options_obj,
        "answer": ans_idx,
        "score": kc['score'],
        "trans": t_clean if t_clean else "Perhatikan konteks kalimat/gambar pada soal.",
        "trans_rom": "-",
        "mnn": frm['mnn'],
        "analisis": f"[{frm['mnn']}] Pembahasan untuk pertanyaan materi terkait. Pilihan yang tepat adalah {key_text}.",
        "opt_detail": opt_detail,
        "opt_note": [o['text'] for o in options_obj],
        "kunci_id": options_obj[ans_idx]['text'] if options_obj else key_text,
        "salah": "Pilihan lain tidak cocok dengan konteks soal atau kunci jawaban resmi."
    }
    
    if orig_no in residue_set:
        tambahan_items.append(item_obj)
    else:
        main_items.append(item_obj)

# Re-number main items
for idx, q in enumerate(main_items):
    q['no'] = idx + 1
    # Clean section for Choukai
    if idx >= 15 and idx < 29:
        q['section'] = "SESI 2 : HYOUGEN"
        q['mnn'] = "Hyougen"
    elif idx >= 29 and idx < 41:
        q['section'] = "SESI 3 : CHOUKAI"
        q['mnn'] = "Choukai"
    elif idx >= 41:
        q['section'] = "SESI 4 : DOKKAI"
        q['mnn'] = "Dokkai"

# Re-number tambahan items
for idx, q in enumerate(tambahan_items):
    q['no'] = idx + 1

print(f"Final Main items: {len(main_items)}")
print(f"Final Tambahan items: {len(tambahan_items)}")

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'w', encoding='utf-8') as f:
    json.dump(main_items, f, indent=2, ensure_ascii=False)

with open('public/quizzes/kudamono2612-tambahan-quiz/quiz-data.json', 'w', encoding='utf-8') as f:
    json.dump(tambahan_items, f, indent=2, ensure_ascii=False)

print("Saved quiz-data.json for both kudamono2612-quiz and kudamono2612-tambahan-quiz successfully!")
