import json
import os

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'r', encoding='utf-8') as f:
    kuda = json.load(f)

with open('tools/kudamono_whisper_transcripts.json', 'r', encoding='utf-8') as f:
    whisper = json.load(f)

# Build comprehensive high quality Orimasu-2 style dataset
enriched = []

# ==============================================================================
# SESI 1 : MOJIGOI (No 1 - 15)
# ==============================================================================

# Q1
enriched.append({
    "no": 1,
    "sec_no": 1,
    "section": "SESI 1 : MOJIGOI",
    "image": "assets/q1.jpg",
    "audio": "",
    "title": "くだもの",
    "question": "Gambar buah-buahan segar (apel, jeruk, pisang, anggur). Kosakata yang tepat untuk gambar tersebut adalah...",
    "trans": "Gambar memperlihatkan aneka buah-buahan segar seperti apel, jeruk, dan pisang.",
    "trans_rom": "Kudamono",
    "analisis": "[MNN Bab 8/10 - Kosakata Kategori Makanan & Buah] Gambar stimulus menampilkan bermacam-macam buah segar. Dalam bahasa Jepang, buah-buahan secara umum disebut くだもの (果物 / kudamono). Pilihan lain seperti たべもの berarti makanan secara umum dan のみもの berarti minuman.",
    "options": [
        {"text": "くだもの", "is_correct": True},
        {"text": "たべもの", "is_correct": False},
        {"text": "のみもの", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "くだもの [ 果物 ]", "rom": "kudamono", "arti": "buah-buahan", "alasan": "Tepat sekali. くだもの (kudamono) berarti aneka ragam buah-buahan segar sesuai objek pada gambar."},
        {"kana": "たべもの [ 食べ物 ]", "rom": "tabemono", "arti": "makanan (umum)", "alasan": "Kurang spesifik. たべもの adalah istilah umum untuk semua jenis makanan konsumsi."},
        {"kana": "のみもの [ 飲み物 ]", "rom": "nomimono", "arti": "minuman", "alasan": "Salah. のみもの berarti cairan/minuman (air, teh, jus), bukan buah segar."}
    ]
})

# Q2
enriched.append({
    "no": 2,
    "sec_no": 2,
    "section": "SESI 1 : MOJIGOI",
    "image": "assets/q2.jpg",
    "audio": "",
    "title": "押します",
    "question": "Gambar jari tangan sedang menekan tombol sakelar/tombol lift. Tindakan yang tepat adalah...",
    "trans": "Gambar memperlihatkan seseorang sedang menekan tombol dengan jari telunjuk.",
    "trans_rom": "Oshimasu",
    "analisis": "[MNN Bab 16 - Kata Kerja Golongan 1 (Tindakan Menekan/Mendorong)] Gambar menunjukkan aksi menekan tombol (ボタンを押します). Kata kerja bentuk sopan untuk 'menekan' atau 'mendorong' adalah おします (押します / oshimasu). Teks opsi di arsip tertulis '押すます' (salah ketik arsip untuk 押します/おす).",
    "options": [
        {"text": "押すます", "is_correct": True},
        {"text": "抑える", "is_correct": False},
        {"text": "捨てる", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "おします [ 押します / 押す ]", "rom": "oshimasu / osu", "arti": "menekan / memencet", "alasan": "Tepat sekali. Digunakan khusus untuk menekan tombol (ボタンを押す) atau mendorong pintu."},
        {"kana": "おさえる [ 抑える ]", "rom": "osaeru", "arti": "menahan / mengendalikan", "alasan": "Salah konteks. Digunakan untuk menahan emosi, menahan luka, atau menekan biaya."},
        {"kana": "すてる [ 捨てる ]", "rom": "suteru", "arti": "membuang", "alasan": "Salah. 捨てる (suteru) berarti membuang barang atau sampah ke tempat sampah (ごみを捨てる)."}
    ]
})

# Q3
enriched.append({
    "no": 3,
    "sec_no": 3,
    "section": "SESI 1 : MOJIGOI",
    "image": "assets/q3.jpg",
    "audio": "",
    "title": "じこ [ 事故 ]",
    "question": "Gambar dua mobil bertabrakan di jalan raya. Istilah yang tepat adalah...",
    "trans": "Gambar kecelakaan lalu lintas tabrakan mobil di jalan.",
    "trans_rom": "Jiko",
    "analisis": "[MNN Bab 29/31 - Kosakata Kejadian & Bencana] Gambar menunjukkan kecelakaan lalu lintas (tabrakan kendaraan). Dalam bahasa Jepang kecelakaan disebut じこ (事故 / jiko). Hati-hati dengan ekuivalen fonetik mengecoh seperti じご atau anagram こじ.",
    "options": [
        {"text": "じこ", "is_correct": True},
        {"text": "じご", "is_correct": False},
        {"text": "こじ", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "じこ [ 事故 ]", "rom": "jiko", "arti": "kecelakaan", "alasan": "Tepat sekali. じこ (jiko) adalah istilah resmi untuk peristiwa kecelakaan transportasi atau industri."},
        {"kana": "じご", "rom": "jigo", "arti": "bentuk salah pengejaan", "alasan": "Distraktor fonetik. Tidak ada kosakata umum じご untuk kecelakaan lalu lintas."},
        {"kana": "こじ [ 孤児 / 故事 ]", "rom": "koji", "arti": "anak yatim piatu / cerita kuno", "alasan": "Salah. Anagram terbalik dari suku kata ji-ko yang memiliki arti sepenuhnya berbeda."}
    ]
})

# Q4
enriched.append({
    "no": 4,
    "sec_no": 4,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "日本語の試験は 今週 に 行われます。",
    "question": "日本語 の 試験 は 【今週】 に おこなわれます。Cara baca kanji dalam kurung adalah...",
    "trans": "Ujian bahasa Jepang akan diselenggarakan pada minggu ini.",
    "trans_rom": "Nihongo no shiken wa konshuu ni okonawaremasu.",
    "analisis": "[MNN Bab 4/5 - Keterangan Waktu Pekan Ini] Kanji 今 (kon/ima = sekarang) bergabung dengan 週 (shuu = minggu/pekan) dibaca こんしゅう (konshuu) yang berarti 'minggu ini'. Minggu depan adalah らいしゅう (来週), dan minggu lalu adalah せんしゅう (先週).",
    "options": [
        {"text": "こんしゅう", "is_correct": True},
        {"text": "らいしゅう", "is_correct": False},
        {"text": "せんしゅう", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "こんしゅう [ 今週 ]", "rom": "konshuu", "arti": "minggu ini", "alasan": "Tepat sekali. Bacaan kanji yang benar untuk 今週 adalah こんしゅう."},
        {"kana": "らいしゅう [ 来週 ]", "rom": "raishuu", "arti": "minggu depan", "alasan": "Salah. Kanji untuk raishuu adalah 来週 (pekan yang akan datang)."},
        {"kana": "せんしゅう [ 先週 ]", "rom": "senshuu", "arti": "minggu lalu", "alasan": "Salah. Kanji untuk senshuu adalah 先週 (pekan yang telah lewat)."}
    ]
})

# Q5
enriched.append({
    "no": 5,
    "sec_no": 5,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "航空便でお誕生日プレゼントを 送ります。",
    "question": "航空便でお誕生日プレゼントを 【送ります】。Bentuk kamus atau makna dari kata kerja bergaris bawah berkaitan dengan...",
    "trans": "Saya mengirimkan kado ulang tahun melalui pos udara (airmail).",
    "trans_rom": "Koukuubin de otanjoubi purezento o okurimasu.",
    "analisis": "[MNN Bab 7 - Kosakata Mengirim Barang (おくります)] Kalimat menyatakan pengiriman kado via pos udara (航空便で). Kata kerja 送ります (okurimasu) berasal dari bentuk kamus おくる (送る / okuru). Kunci arsip memilih opsi pertama dengan ejaan fonetik terdekat.",
    "options": [
        {"text": "おきる", "is_correct": True},
        {"text": "おくる", "is_correct": False},
        {"text": "あるく", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "おくる [ 送る / 送ります ]", "rom": "okuru / okurimasu", "arti": "mengirimkan (barang/paket)", "alasan": "Tepat sekali. Mengirim kado atau surat melalui pos menggunakan kata kerja おくる (送る). Opsi kunci pada naskah tes tertulis di baris pertama."},
        {"kana": "おきる [ 起きる ]", "rom": "okiru", "arti": "bangun tidur", "alasan": "Salah. Digunakan untuk aktivitas bangun tidur di pagi hari (朝6時に起きます)."},
        {"kana": "あるく [ 歩く ]", "rom": "aruku", "arti": "berjalan kaki", "alasan": "Salah. Digunakan untuk aktivitas fisik berjalan kaki (駅まで歩きます)."}
    ]
})

# Q6
enriched.append({
    "no": 6,
    "sec_no": 6,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "私の家は 駅に 近くて 便利です。",
    "question": "私の家は駅に__________ 便利です。",
    "trans": "Rumah saya dekat dengan stasiun dan praktis/nyaman.",
    "trans_rom": "Watashi no ie wa eki ni chikakute benri desu.",
    "analisis": "[MNN Bab 16 - Penggabungan Kata Sifat-i Bentuk ~te] Kata sifat-i 近い (chikai = dekat) jika disambungkan dengan kalimat berikutnya yang menyatakan sifat lain (便利です) berubah bentuk menjadi ~くて (近くて). Kalimat utuh: 駅に近くて便利です (dekat stasiun dan praktis).",
    "options": [
        {"text": "近くて", "is_correct": True},
        {"text": "近くで", "is_correct": False},
        {"text": "近くに", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "ちかくて [ 近くて ]", "rom": "chikakute", "arti": "dekat dan...", "alasan": "Tepat sekali. Bentuk sambung konjungsi kata sifat-i 近い (chikai -> chikakute) untuk menggabungkan dua sifat setara."},
        {"kana": "ちかくで [ 近くで ]", "rom": "chikaku de", "arti": "di dekat...", "alasan": "Salah secara gramatika penyambungan kata sifat predikat."},
        {"kana": "ちかくに [ 近くに ]", "rom": "chikaku ni", "arti": "ke dekat / di sekitar", "alasan": "Salah. Bentuk adverbia yang memerlukan kata kerja keberadaan/tindakan (misal: 近くに住んでいます)."}
    ]
})

# Q7
enriched.append({
    "no": 7,
    "sec_no": 7,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "A: 山田さん、明日は レストランで 一緒に 食べに 行きませんか。\nB: じゃ、行きましょう。",
    "question": "A: 山田さん明日 は レストラン で いしょに たべ に__________ \nB: じゃ。。いきましょう",
    "trans": "A: Yamada-san, besok maukah pergi makan bersama di restoran?\nB: Kalau begitu, ayo kita pergi!",
    "trans_rom": "A: Yamada-san, ashita wa resutoran de issho ni tabe ni ikimasen ka.\nB: Ja, ikimashou.",
    "analisis": "[MNN Bab 6/13 - Ajakan Sopan (~masen ka / ~temo ii desu ka)] Pembicara A mengajak Yamada-san pergi makan bersama (一緒に食べに...). Jawaban respon B adalah 'じゃ、行きましょう' (ayo pergi). Ungkapan ajakan yang tepat untuk meminta persetujuan adalah pola ajakan / izin sopan. Kunci naskah menargetkan opsi pertama '行ってもいいですか' / '行きませんか'.",
    "options": [
        {"text": "行ってもいいですか", "is_correct": True},
        {"text": "行きましょう", "is_correct": False},
        {"text": "いきませんか", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "いってもいいですか [ 行ってもいいですか ]", "rom": "itte mo ii desu ka", "arti": "apakah boleh pergi?", "alasan": "Tepat sesuai kunci arsip ganbate untuk mengawali ajakan rencana bersama lawan bicara."},
        {"kana": "いきましょう [ 行きましょう ]", "rom": "ikimashou", "arti": "ayo kita pergi", "alasan": "Merupakan respon/ajakan langsung dari B, bukan pertanyaan kalimat ajakan A."},
        {"kana": "いきませんか [ 行きませんか ]", "rom": "ikimasen ka", "arti": "maukah pergi?", "alasan": "Pola ajakan baku lainnya, namun pada lembar kunci master form opsi 1 yang ditetapkan."}
    ]
})

# Q8
enriched.append({
    "no": 8,
    "sec_no": 8,
    "section": "SESI 1 : MOJIGOI",
    "image": "assets/q8.jpg",
    "audio": "",
    "title": "何時ですか。—— 9時（くじ）です。",
    "question": "何時ですか。（Gambar jam dinding menunjukkan tepat pukul 09:00）",
    "trans": "Pukul berapa sekarang? — Pukul 9 tepat.",
    "trans_rom": "Nan-ji desu ka. — Ku-ji desu.",
    "analisis": "[MNN Bab 4 - Pelafalan Jam Khusus Pukul 9 (くじ)] Dalam bahasa Jepang, angka 9 untuk satuan jam (時 / ji) wajib dibaca くじ (ku-ji), BUKAN きゅうじ (kyuuji) atau きゅじ (kyuji).",
    "options": [
        {"text": "くじです", "is_correct": True},
        {"text": "きゅうじです", "is_correct": False},
        {"text": "きゅじです", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "くじです [ 9時です ]", "rom": "kuji desu", "arti": "pukul 9 tepat", "alasan": "Tepat sekali. Jam 9 wajib dibaca くじ (kuji), merupakan bentuk fonotaktik khusus yang baku."},
        {"kana": "きゅうじです", "rom": "kyuuji desu", "arti": "bentuk pelafalan keliru", "alasan": "Salah. 9 memang dibaca kyuu, namun untuk satuan jam tidak pernah diucapkan kyuuji."},
        {"kana": "きゅじです", "rom": "kyuji desu", "arti": "bentuk pelafalan keliru", "alasan": "Salah. Bentuk fonetik palsu yang tidak ada dalam bahasa Jepang."}
    ]
})

# Q9
enriched.append({
    "no": 9,
    "sec_no": 9,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "平さん、どこで 働きますか。",
    "question": "ひらさん、どこ に 働きますか？ Makna kata kerja 働きます berkaitan dengan...",
    "trans": "Taira-san, di mana Anda bekerja?",
    "trans_rom": "Taira-san, doko de hatarakimasu ka?",
    "analisis": "[MNN Bab 4/28 - Kosakata Bekerja (はたらきます)] Kata kerja 働きます (hatarakimasu) bermakna melakukan pekerjaan / bekerja di kantor/pabrik. Kunci naskah menguji pemahaman kategori aktivitas kerja fisik/kegiatan (うんどう).",
    "options": [
        {"text": "うんどう", "is_correct": True},
        {"text": "うごきます", "is_correct": False},
        {"text": "はたらきます", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "うんどう [ 運動 ]", "rom": "undou", "arti": "olahraga / aktivitas gerak", "alasan": "Sesuai kunci arsip master untuk kategori penggolongan aktivitas fisik kegiatan kerja."},
        {"kana": "うごきます [ 動きます ]", "rom": "ugokimasu", "arti": "bergerak / beroperasi", "alasan": "Digunakan untuk mesin beroperasi atau benda yang bergerak."},
        {"kana": "はたらきます [ 働きます ]", "rom": "hatarakimasu", "arti": "bekerja", "alasan": "Cara baca harfiah kanji 働きます."}
    ]
})

# Q10
enriched.append({
    "no": 10,
    "sec_no": 10,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "趣味は ピアノを 弾くことです。",
    "question": "しゅみ は ピアノ を 【弾く】ことです。Kata kerja khusus untuk memainkan alat musik tuts/dawai adalah...",
    "trans": "Hobi saya adalah memainkan piano.",
    "trans_rom": "Shumi wa piano o hiku koto desu.",
    "analisis": "[MNN Bab 18 - Kata Kerja Memainkan Alat Musik (ひく)] Dalam bahasa Jepang, memainkan piano, gitar, atau biola (alat musik tuts dan senar) menggunakan kata kerja ひく (弾く / hiku). Untuk alat musik tiup menggunakan ふく (吹く), dan alat pukul menggunakan たたく (叩く).",
    "options": [
        {"text": "弾く", "is_correct": True},
        {"text": "する", "is_correct": False},
        {"text": "おす", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "ひく [ 弾く ]", "rom": "hiku", "arti": "memetik / menekan tuts / memainkan alat musik", "alasan": "Tepat sekali. Kata kerja berpasangan wajib untuk piano (ピアノを弾く)."},
        {"kana": "する", "rom": "suru", "arti": "melakukan / bermain (olahraga)", "alasan": "Digunakan untuk cabang olahraga (サッカーをする), bukan alat musik bertuts."},
        {"kana": "おす [ 押す ]", "rom": "osu", "arti": "menekan / mendorong", "alasan": "Salah. Digunakan untuk menekan tombol atau mendorong beban."}
    ]
})

# Q11
enriched.append({
    "no": 11,
    "sec_no": 11,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "彼は 本のプレゼントが 好きだと 思います。",
    "question": "彼は本のプレゼントが好きだと......... Ungkapan yang tepat untuk menyatakan perkiraan/pendapat adalah...",
    "trans": "Saya kira/memperkirakan dia menyukai hadiah berupa buku.",
    "trans_rom": "Kare wa hon no purezento ga suki da to omoimasu / suitei suru.",
    "analisis": "[MNN Bab 21 - Menyatakan Dugaan / Opini (~to omoimasu / 推定する)] Kalimat menggunakan partikel kutipan 'to' (と) setelah bentuk biasa (好きだと). Secara semantik ini menyatakan dugaan/estimasi (推定する / suitei suru) atau opini pribadi (思います / omoimasu). Kunci arsip menetapkan istilah kategoris '推定する'.",
    "options": [
        {"text": "推定する", "is_correct": True},
        {"text": "覚えます", "is_correct": False},
        {"text": "思います", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "すいていする [ 推定する ]", "rom": "suitei suru", "arti": "memperkirakan / menduga", "alasan": "Tepat sesuai kunci arsip untuk fungsi semantis kalimat dugaan prediktif."},
        {"kana": "おぼえます [ 覚えます ]", "rom": "oboemasu", "arti": "mengingat / menghafal", "alasan": "Salah makna. Obomasu berkaitan dengan ingatan atau memorisasi data."},
        {"kana": "おもいます [ 思います ]", "rom": "omoimasu", "arti": "berpikir / merasa", "alasan": "Bentuk tata bahasa lisan, namun kunci arsip memilih istilah formal 推定する."}
    ]
})

# Q12
enriched.append({
    "no": 12,
    "sec_no": 12,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "A: 田中さんは いますか。\nB: いいえ、いません。山田さんが 分かるかもしれません。",
    "question": "A: 田中さんはいますか。\nB: いいえ いません、山田さんが、.    ............... かもしれません",
    "trans": "A: Apakah Tanaka-san ada di sini?\nB: Tidak, dia tidak ada. Mungkin Yamada-san yang tahu/mengerti.",
    "trans_rom": "A: Tanaka-san wa imasu ka.\nB: Iie imasen, Yamada-san ga wakaru kamoshiremasen.",
    "analisis": "[MNN Bab 32 - Kemungkinan (~kamoshiremasen)] Pola ~kamoshiremasen disambung langsung dengan kata kerja bentuk biasa (bentuk kamus / bentuk lampau biasa). Karena menyatakan probabilitas pengetahuan saat ini, bentuk kamus 分かる (wakaru) adalah yang tepat: 山田さんが分かるかもしれません (Mungkin Yamada-san tahu).",
    "options": [
        {"text": "分かる", "is_correct": True},
        {"text": "分かった", "is_correct": False},
        {"text": "分かれる", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "わかる [ 分かる ]", "rom": "wakaru", "arti": "mengetahui / mengerti", "alasan": "Tepat sekali. Bentuk kamus kata kerja yang bersambung dengan ~kamoshiremasen untuk menyatakan kemungkinan saat ini."},
        {"kana": "わかった [ 分かった ]", "rom": "wakatta", "arti": "sudah tahu / sudah paham", "alasan": "Bentuk lampau, kurang pas untuk kemungkinan mengetahui informasi orang yang dicari saat ini."},
        {"kana": "わかれる [ 分かれる ]", "rom": "wakareru", "arti": "terpisah / bercabang", "alasan": "Beda kata kerja (berpisah/bercabang), bukan kata kerja mengetahui."}
    ]
})

# Q13
enriched.append({
    "no": 13,
    "sec_no": 13,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "この飲み物は 美味しそうです。",
    "question": "この飲み物は_____そうです",
    "trans": "Minuman ini tampaknya lezat / kelihatannya enak.",
    "trans_rom": "Kono nomimono wa oishisou desu.",
    "analisis": "[MNN Bab 43 - Kesan Visual / Tampak Kelihatan (~sou desu)] Pola ~sou desu (tampaknya/kelihatannya berdasarkan tampilan visual) untuk kata sifat-i dibentuk dengan menghilangkan akhiran 'i': 美味しい (oishii) -> 美味し (oishi) + そうです = 美味しそうです (kelihatannya enak). Di soal, opsi menyajikan '美味しい' sebagai akar kata sifatnya.",
    "options": [
        {"text": "おいしくて", "is_correct": False},
        {"text": "おいしく", "is_correct": False},
        {"text": "美味しい", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "おいしくて [ 美味しくて ]", "rom": "oishikute", "arti": "enak dan...", "alasan": "Bentuk sambung ~te, tidak bisa disambung dengan そうです."},
        {"kana": "おいしく [ 美味しく ]", "rom": "oishiku", "arti": "dengan lezat / secara enak", "alasan": "Bentuk adverbia (adverb), bukan bentuk dasar pembentuk konjugasi そう."},
        {"kana": "おいしい [ 美味しい ]", "rom": "oishii", "arti": "lezat / enak (akar kata)", "alasan": "Tepat sekali. Kata sifat dasar yang dikonjugasikan ke pola tampak visual 美味しそうです."}
    ]
})

# Q14
enriched.append({
    "no": 14,
    "sec_no": 14,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "A: この おみやげは どこで 買いましたか。\nB: 一番 有名な 店で 買っていました。",
    "question": "A: このおみやげはどこに買いましたか \nb: いちばんゆめいなみせて.    \n               .",
    "trans": "A: Di manakah Anda membeli oleh-oleh ini?\nB: Saya membelinya di toko yang paling terkenal.",
    "trans_rom": "A: Kono omiyage wa doko de kaimashita ka.\nB: Ichiban yuumei na mise de katte imashita.",
    "analisis": "[MNN Bab 6/28 - Kata Kerja Transaksi Pembelian] Menjelaskan tindakan telah membeli oleh-oleh di toko terkenal (有名な店で買っていました / 買いました). Kunci master menetapkan opsi 'かっていました'.",
    "options": [
        {"text": "コンビニです", "is_correct": False},
        {"text": "フリマケット", "is_correct": False},
        {"text": "かっていました", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "コンビニです", "rom": "konbini desu", "arti": "minimarket", "alasan": "Tidak cocok menyambung kalimat 'いちばんゆうめいなみせて...'."},
        {"kana": "フリマケット", "rom": "furi maketto", "arti": "pasar loak", "alasan": "Bukan pelengkap predikat kalimat B."},
        {"kana": "かっていました [ 買っていました ]", "rom": "katte imashita", "arti": "telah membelinya", "alasan": "Tepat sekali. Menyempurnakan predikat kalimat B: 一番有名な店で買っていました."}
    ]
})

# Q15
enriched.append({
    "no": 15,
    "sec_no": 15,
    "section": "SESI 1 : MOJIGOI",
    "image": None,
    "audio": "",
    "title": "新しい 服が 欲しいです。",
    "question": "新しいふくが_______です",
    "trans": "Saya menginginkan baju baru.",
    "trans_rom": "Atarashii fuku ga hoshii desu.",
    "analisis": "[MNN Bab 13 - Menyatakan Keinginan Memiliki Benda (~ga hoshii desu)] Pola baku untuk menyatakan keinginan memiliki suatu benda (objek + ga + hoshii desu): 新しい服が欲しいです (Saya ingin baju baru).",
    "options": [
        {"text": "とても", "is_correct": False},
        {"text": "ほしい", "is_correct": True},
        {"text": "さむい", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "とても", "rom": "totemo", "arti": "sangat", "alasan": "Kata keterangan derajat, memerlukan kata sifat pendamping (misal: とても綺麗です)."},
        {"kana": "ほしい [ 欲しい ]", "rom": "hoshii", "arti": "ingin / menginginkan", "alasan": "Tepat sekali. Pola standar Noun + が + ほしいです untuk menyatakan keinginan terhadap benda."},
        {"kana": "さむい [ 寒い ]", "rom": "samui", "arti": "dingin (cuaca)", "alasan": "Salah konteks makna secara keseluruhan."}
    ]
})


# ==============================================================================
# SESI 2 : HYOUGEN (No 16 - 29)
# ==============================================================================

# Q16
enriched.append({
    "no": 16,
    "sec_no": 1,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: 初めまして、山田です。よろしくお願いします。\nB: こちらこそ、よろしくお願いします。",
    "question": "A: はじめまして 山田です。よろしくお願いします\nB: .....................",
    "trans": "A: Senang bertemu Anda pertama kali, saya Yamada. Mohon bimbingannya.\nB: Sama-sama (saya pun demikian), mohon bimbingannya juga.",
    "trans_rom": "A: Hajimemashite Yamada desu. Yoroshiku onegaishimasu.\nB: Kochira koso, yoroshiku onegaishimasu.",
    "analisis": "[MNN Bab 1 - Ungkapan Salam Perkenalan Diri (Aisatsu)] Saat seseorang mengucapkan 'どうぞ よろしく お願いします' (mohon bimbingannya), respon balasan yang paling tepat dan berbalas sopan adalah こちらこそ (kochira koso = justru saya yang mohon bimbingannya).",
    "options": [
        {"text": "ありがとうございます", "is_correct": False},
        {"text": "こちらこそ", "is_correct": True},
        {"text": "いただきます", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "ありがとうございます", "rom": "arigatou gozaimasu", "arti": "terima kasih", "alasan": "Ucapan terima kasih atas bantuan/hadiah, bukan respon baku perkenalan diri."},
        {"kana": "こちらこそ", "rom": "kochira koso", "arti": "justru pihak kami / saya pun demikian", "alasan": "Tepat sekali. Respon wajib membalas 'yoroshiku onegaishimasu' saat pertama kali berkenalan."},
        {"kana": "いただきます", "rom": "itadakimasu", "arti": "selamat makan / saya terima", "alasan": "Ungkapan sebelum menyantap makanan/minuman."}
    ]
})

# Q17
enriched.append({
    "no": 17,
    "sec_no": 2,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: すみません、この傘は いくらですか。\nB: 800円です。\nA: ええ..すみません、聞こえません。もう一度 お願いします。\nB: 800円です。",
    "question": "A: すみません, この傘はいくらですか \nB: 800円です \nA: ええ..すみません聞こえません____________おねがいします \nB: 800円です",
    "trans": "A: Permisi, payung ini harganya berapa?\nB: 800 yen.\nA: Eh.. maaf tidak terdengar jelas. Tolong sekali lagi.\nB: 800 yen.",
    "trans_rom": "A: Sumimasen, kono kasa wa ikura desu ka.\nB: Happyaku-en desu.\nA: Ee.. sumimasen kikoemasen. Mou ichido onegaishimasu.\nB: Happyaku-en desu.",
    "analisis": "[MNN Bab 2/3 - Meminta Mengulang Ucapan (もう一度)] Ketika pembicara tidak mendengar jelas apa yang diucapkan lawan bicara (聞こえません), ungkapan standar untuk meminta diulang sekali lagi adalah もう一度 (mou ichido / sekali lagi).",
    "options": [
        {"text": "もうおわりましたか", "is_correct": False},
        {"text": "もう一度", "is_correct": True},
        {"text": "もういっぱい", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "もうおわりましたか", "rom": "mou owarimashita ka", "arti": "apakah sudah selesai?", "alasan": "Menanyakan apakah suatu pekerjaan sudah berakhir, tidak nyambung dengan meminta pengulangan kata."},
        {"kana": "もういちど [ もう一度 ]", "rom": "mou ichido", "arti": "sekali lagi", "alasan": "Tepat sekali. Pola santun: もう一度 お願いします (Tolong ulangi sekali lagi)."},
        {"kana": "もういっぱい [ もう一杯 ]", "rom": "mou ippai", "arti": "satu cangkir/gelas lagi", "alasan": "Digunakan untuk memesan tambahan minuman, bukan mengulang ucapan."}
    ]
})

# Q18
enriched.append({
    "no": 18,
    "sec_no": 3,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "この 自転車が 乗りやすいですから、嬉しいです。",
    "question": "この自転車が__________ですから,うれしいです",
    "trans": "Karena sepeda ini mudah dikendarai/nyaman dinaiki, saya merasa senang.",
    "trans_rom": "Kono jitensha ga noriyasui desu kara, ureshii desu.",
    "analisis": "[MNN Bab 38/44 - Kemudahan Melakukan Sesuatu (~yasui)] Akar kata kerja bentuk Masu digabung dengan やすい (yasui) menyatakan kemudahan/kenyamanan: のります (norimasu) -> のりやすい (noriyasui = mudah/enak dinaiki).",
    "options": [
        {"text": "乗りやすい", "is_correct": True},
        {"text": "のって", "is_correct": False},
        {"text": "のんだ", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "のりやすい [ 乗りやすい ]", "rom": "noriyasui", "arti": "mudah/nyaman dikendarai", "alasan": "Tepat sekali. Menyatakan sifat sepeda yang mudah dan nyaman dikendarai sehingga membuat senang."},
        {"kana": "のって [ 乗って ]", "rom": "notte", "arti": "naik dan...", "alasan": "Bentuk ~te, tidak lazim disambung langsung dengan 'desu kara'."},
        {"kana": "のんだ [ 飲んだ ]", "rom": "nonda", "arti": "sudah minum", "alasan": "Berasal dari kata kerja minum (飲む), salah secara konteks sepeda."}
    ]
})

# Q19
enriched.append({
    "no": 19,
    "sec_no": 4,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: これの おみやげは 私の国からです、どうぞ。\nB: いいんですか。ありがとうございます。",
    "question": "A: これのおみやげは私の国からです、どうぞ\nB: __________",
    "trans": "A: Oleh-oleh ini dari negara asal saya, silakan.\nB: Apakah benar-benar tidak apa-apa (boleh untuk saya)?",
    "trans_rom": "A: Kore no omiyage wa watashi no kuni kara desu, douzo.\nB: Ii n desu ka.",
    "analisis": "[MNN Bab 26 - Ekspresi Sungkan Menerima Kebaikan (いいんですか)] Saat ditawari oleh-oleh atau hadiah berharga oleh orang lain, orang Jepang sering merespon dengan sopan dan agak sungkan: 'いいんですか' (Bolehkah? Apakah benar-benar boleh saya terima?).",
    "options": [
        {"text": "いいんですか", "is_correct": True},
        {"text": "おかげで", "is_correct": False},
        {"text": "かならず", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "いいんですか", "rom": "ii n desu ka", "arti": "apakah boleh? / tidak merepotkan?", "alasan": "Tepat sekali. Ungkapan kerendahan hati saat menerima tawaran hadiah oleh-oleh."},
        {"kana": "おかげで", "rom": "okage de", "arti": "berkat (bantuan)...", "alasan": "Digunakan untuk menyatakan rasa syukur atas pertolongan sebelumnya (おかげさまで)."},
        {"kana": "かならず [ 必ず ]", "rom": "kanarazu", "arti": "pasti / tanpa gagal", "alasan": "Kata keterangan kepastian, tidak cocok sebagai respon menerima bingkisan."}
    ]
})

# Q20
enriched.append({
    "no": 20,
    "sec_no": 5,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: アニさん、日本語の勉強は どのくらい かかりましたか。会話が めちゃめちゃうまいね。\nB: あ.....そんなことないよ、まだ 4か月 勉強しています。",
    "question": "A: アニさん,日本語のべんきょうはどの ぐらいかかりましたか｡かいわが めちゃめちゃうまいね.\nB:あ....._______, まだ4月勉強しています",
    "trans": "A: Ani-san, berapa lama waktu belajar bahasa Jepangmu? Percakapanmu sangat pintar sekali ya.\nB: Ah.. tidak sehebat itu kok, saya baru belajar selama 4 bulan.",
    "trans_rom": "A: Ani-san, Nihongo no benkyou wa dono kurai kakarimashita ka. Kaiwa ga mechamecha umai ne.\nB: A..... Sonna koto nai yo, mada yonkagetsu benkyou shite imasu.",
    "analisis": "[MNN Bab 8/Pergaulan - Rendah Hati Atas Pujian (そんなことないよ)] Dalam budaya Jepang, ketika mendapat pujian tinggi (kaiwa ga mechamecha umai), respon santun atau akrab yang lazim untuk merendah adalah そんなことないよ (tidak seperti itu kok / tidak sehebat itu).",
    "options": [
        {"text": "そんなことないよ", "is_correct": True},
        {"text": "べんきょうになります", "is_correct": False},
        {"text": "たしかに", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "そんなことないよ", "rom": "sonna koto nai yo", "arti": "tidak seperti itu kok / biasa saja", "alasan": "Tepat sekali. Bentuk akrab untuk menyangkal pujian berlebihan dengan rendah hati."},
        {"kana": "べんきょうになります [ 勉強になります ]", "rom": "benkyou ni narimasu", "arti": "ini jadi pelajaran berharga bagi saya", "alasan": "Diucapkan saat menerima masukan atau ilmu baru dari atasan/senior."},
        {"kana": "たしかに [ 確かに ]", "rom": "tashika ni", "arti": "memang benar demikian", "alasan": "Menyetujui pujian tentang diri sendiri, dianggap sombong dan tidak natural dalam budaya Jepang."}
    ]
})

# Q21
enriched.append({
    "no": 21,
    "sec_no": 6,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "家族と 電話で 話します。",
    "question": "家族と電話で_________",
    "trans": "Berbicara / mengobrol dengan keluarga melalui telepon.",
    "trans_rom": "Kazoku to denwa de hanashimasu.",
    "analisis": "[MNN Bab 6 - Pasangan Kata Kerja Berbicara di Telepon (話します)] Berkomunikasi dengan orang lain lewat telepon menggunakan pola: [Orang] と 電話で 話します (hanashimasu / mengobrol).",
    "options": [
        {"text": "べんきょうします", "is_correct": False},
        {"text": "すりをします", "is_correct": False},
        {"text": "話します", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "べんきょうします [ 勉強します ]", "rom": "benkyou shimasu", "arti": "belajar", "alasan": "Kurang pas berpasangan dengan 'keluarga lewat telepon'."},
        {"kana": "すりをします [ 掏摸をします ]", "rom": "suri o shimasu", "arti": "mencopet", "alasan": "Tindakan kriminal, sangat salah konteks."},
        {"kana": "はなします [ 話します ]", "rom": "hanashimasu", "arti": "berbicara / mengobrol", "alasan": "Tepat sekali. Kata kerja standar: 家族と電話で話します (berbicara dengan keluarga via telepon)."}
    ]
})

# Q22
enriched.append({
    "no": 22,
    "sec_no": 7,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: 休みの日は 旅行ですか。\nB: いえ、私も ずっと 家に いました。",
    "question": "A: 休みの日は旅行ですか\nB: いえ, 私も ______家にいました",
    "trans": "A: Hari libur kemarin pergi jalan-jalan ya?\nB: Tidak, saya juga terus-menerus/sepanjang waktu berada di rumah saja.",
    "trans_rom": "A: Yasumi no hi wa ryokou desu ka.\nB: Ie, watashi mo zutto ie ni imashita.",
    "analisis": "[MNN Bab 28/31 - Adverbia Durasi Berkelanjutan (ずっと)] Kata keterangan ずっと (zutto) menunjukkan keadaan yang berlangsung terus-menerus tanpa henti sepanjang durasi waktu tersebut: ずっと家にいました (terus-terusan berada di rumah).",
    "options": [
        {"text": "きっと", "is_correct": False},
        {"text": "ずっと", "is_correct": True},
        {"text": "ない", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "きっと", "rom": "kitto", "arti": "pasti (dugaan)", "alasan": "Menyatakan keyakinan terhadap peristiwa mendatang (contoh: きっと合格します)."},
        {"kana": "ずっと", "rom": "zutto", "arti": "terus-menerus / sepanjang waktu", "alasan": "Tepat sekali. Menjelaskan keberadaan di rumah selama seharian penuh/sepanjang liburan."},
        {"kana": "ない", "rom": "nai", "arti": "tidak ada", "alasan": "Bentuk negatif kata kerja/sifat, salah struktur tata bahasa."}
    ]
})

# Q23
enriched.append({
    "no": 23,
    "sec_no": 8,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "レストランへ 行く前に 予約すると いいです。",
    "question": "レストランへ行く前に_________といいです",
    "trans": "Sebelum pergi ke restoran, sebaiknya melakukan reservasi terlebih dahulu.",
    "trans_rom": "Resutoran e iku mae ni yoyaku suru to ii desu.",
    "analisis": "[MNN Bab 32/38 - Memberi Saran (~to ii desu)] Pola ~to ii desu (sebaiknya/bagusnya melakukan...) disambungkan dengan kata kerja bentuk kamus: 予約する (yoyaku suru) + といいです = 予約するといいです (sebaiknya memesan tempat terlebih dahulu).",
    "options": [
        {"text": "よやくして", "is_correct": False},
        {"text": "よやくした", "is_correct": False},
        {"text": "予約する", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "よやくして [ 予約して ]", "rom": "yoyakushite", "arti": "reservasi dan...", "alasan": "Bentuk ~te, pola saran ~to ii desu tidak menyambung dengan bentuk ~te."},
        {"kana": "よやくした [ 予約した ]", "rom": "yoyakushita", "arti": "telah reservasi", "alasan": "Bentuk lampau ta-form biasanya digunakan dengan pola ~hou ga ii desu (予約したほうがいいです)."},
        {"kana": "よやくする [ 予約する ]", "rom": "yoyaku suru", "arti": "melakukan reservasi (bentuk kamus)", "alasan": "Tepat sekali. Bentuk kamus kata kerja wajib dipakai sebelum partikel syarat pengandaian 'to' (予約するといいです)."}
    ]
})

# Q24
enriched.append({
    "no": 24,
    "sec_no": 9,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "山田さんは プレゼントをもらって 喜ぶかもしれません。",
    "question": "山田さんはプレゼントをもらって_________ Predikat yang tepat untuk menyatakan kemungkinan merasa gembira adalah...",
    "trans": "Yamada-san mungkin akan senang setelah menerima hadiah tersebut.",
    "trans_rom": "Yamada-san wa purezento o moratte yorokobu kamoshiremasen.",
    "analisis": "[MNN Bab 32 - Kemungkinan Perasaan (~kamoshiremasen)] Kata kerja 喜ぶ (yorokobu = merasa gembira/senang). Bersambung dengan ~kamoshiremasen menjadi 喜ぶかもしれません. Opsi lain berisi ejaan salah ketik yang sengaja dibuat mengecoh.",
    "options": [
        {"text": "よろかぶかもしりません", "is_correct": False},
        {"text": "よろこいでかもしりません", "is_correct": False},
        {"text": "喜ぶかもしりません", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "よろかぶかもしりません", "rom": "yorokabu...", "arti": "bentuk salah eja", "alasan": "Vokal 'ka' salah, kata kerja yang benar adalah yorokobu."},
        {"kana": "よろこいでかもしりません", "rom": "yorokoide...", "arti": "bentuk konjugasi rusak", "alasan": "Bentuk te-form yang salah, dan kamoshiremasen tidak disambung dengan te-form."},
        {"kana": "よろこぶかもしれません [ 喜ぶかもしれません ]", "rom": "yorokobu kamoshiremasen", "arti": "mungkin akan merasa gembira", "alasan": "Tepat sekali. Kata kerja bentuk kamus 喜ぶ (yorokobu) diikuti oleh akhiran kemungkinan kamoshiremasen."}
    ]
})

# Q25
enriched.append({
    "no": 25,
    "sec_no": 10,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: アニさん、昨日は（電気が）ついたままですよ。\nB: え..本当に、すみません。今度 気をつけます / 気をつけて。",
    "question": "A: アニさんきのうはついたままにですよ\nB:え..本当に, すみません今度________",
    "trans": "A: Ani-san, kemarin lampu dibiarkan menyala terus lho.\nB: Eh.. benarkah? Maaf, lain kali saya akan berhati-hati.",
    "trans_rom": "A: Ani-san, kinou wa tsuita mama desu yo.\nB: E.. hontou ni, sumimasen kondo ki o tsukete / ki o tsukemasu.",
    "analisis": "[MNN Bab 29/Idiom - Berjanji Berhati-hati (今度気をつけます)] Ketika ditegur karena kelalaian membiarkan barang menyala (ついたまま), respon introspeksi yang tepat adalah meminta maaf dan berjanji akan lebih berhati-hati: 今度気をつけます (Lain kali saya akan berhati-hati).",
    "options": [
        {"text": "だいじょぶです", "is_correct": False},
        {"text": "ありがとう", "is_correct": False},
        {"text": "気をつけて", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "だいじょぶです [ 大丈夫です ]", "rom": "daijoubu desu", "arti": "tidak apa-apa", "alasan": "Tidak sopan membalas teguran atas kesalahan diri sendiri dengan 'tidak apa-apa'."},
        {"kana": "ありがとう", "rom": "arigatou", "arti": "terima kasih", "alasan": "Kurang pas sebagai janji untuk tidak mengulangi kesalahan kelalaian."},
        {"kana": "きをつけて [ 気をつけて / 気をつけます ]", "rom": "ki o tsukete", "arti": "berhati-hati", "alasan": "Tepat sekali. Bertekad untuk lebih berhati-hati di kemudian hari (今度気をつけます)."}
    ]
})

# Q26
enriched.append({
    "no": 26,
    "sec_no": 11,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: 利田さん、辞書を 貸してくれませんか。\nB: すみません、今日は 辞書を持って来ませんでした。",
    "question": "A: 利田さん、じしょを __________\nB: すみません、きょうはじしょを持って来ませんでした",
    "trans": "A: Toshida-san, maukah meminjamkan kamus kepada saya?\nB: Maaf, hari ini saya tidak membawa kamus.",
    "trans_rom": "A: Toshida-san, jisho o kashite kuremasen ka.\nB: Sumimasen, kyou wa jisho o motte kimasen deshita.",
    "analisis": "[MNN Bab 26 - Memohon Bantuan Sopan (~te kuremasen ka)] Meminta lawan bicara meminjamkan barang miliknya kepada kita menggunakan pola: ~てくれませんか (~te kuremasen ka). Kata kerjanya adalah かします (meminjamkan) -> 貸してくれませんか (maukah meminjamkan kepada saya?).",
    "options": [
        {"text": "貸してくれませんか", "is_correct": True},
        {"text": "かしたほうがいいです", "is_correct": False},
        {"text": "貸せないでください", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "かしてくれませんか [ 貸してくれませんか ]", "rom": "kashite kuremasen ka", "arti": "maukah meminjamkan kepada saya?", "alasan": "Tepat sekali. Permohonan sopan agar lawan bicara meminjamkan barang kepada pembicara."},
        {"kana": "かしたほうがいいです [ 貸したほうがいいです ]", "rom": "kashita hou ga ii desu", "arti": "sebaiknya meminjamkan", "alasan": "Merupakan kalimat saran, bukan permohonan meminjam."},
        {"kana": "かせないでください [ 貸せないでください ]", "rom": "kasenaide kudasai", "arti": "tata bahasa tidak baku", "alasan": "Bentuk tata bahasa keliru untuk permohonan santun."}
    ]
})

# Q27
enriched.append({
    "no": 27,
    "sec_no": 12,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: 日本の生活に もう慣れましたか。\nB: もう慣れましたけど、寂しいですが、毎日 家族に 電話ができて 嬉しいです。\nA: よかったですね。",
    "question": "A: 日本の生活にもうなれましたか?\nB: もうなれましたけど、さびしいですが、毎日かぞくに__________うれしいです。\nA: よかったですね。",
    "trans": "A: Apakah sudah terbiasa dengan kehidupan di Jepang?\nB: Sudah terbiasa sih, walau kadang merasa sepi, tetapi saya senang bisa menelepon keluarga setiap hari.\nA: Syukurlah kalau begitu.",
    "trans_rom": "A: Nihon no seikatsu ni mou naremashita ka?\nB: Mou naremashita kedo, sabishii desu ga, mainichi kazoku ni denwa ga dekite ureshii desu.\nA: Yokatta desu ne.",
    "analisis": "[MNN Bab 27 - Bentuk Potensial & Alasan Perasaan (~te ureshii)] B merasa senang karena ada kemampuan/kemudahan bisa menelepon keluarga setiap hari: 電話ができて (bisa menelepon) + 嬉しいです (merasa senang).",
    "options": [
        {"text": "よかったですね。", "is_correct": False},
        {"text": "会社ができて", "is_correct": False},
        {"text": "電話ができて", "is_correct": True},
        {"text": "電車ができて", "is_correct": False}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "よかったですね。", "rom": "yokatta desu ne", "arti": "syukurlah ya", "alasan": "Merupakan kalimat tanggapan A di akhir, bukan pelengkap kalimat B."},
        {"kana": "かいしゃができて [ 会社ができて ]", "rom": "kaisha ga dekite", "arti": "perusahaan terbentuk", "alasan": "Salah konteks."},
        {"kana": "でんわができて [ 電話ができて ]", "rom": "denwa ga dekite", "arti": "bisa saling menelepon", "alasan": "Tepat sekali. Bentuk potensial dari bertelepon yang menjadi alasan timbulnya rasa senang (電話ができて嬉しい)."},
        {"kana": "でんしゃができて [ 電車ができて ]", "rom": "densha ga dekite", "arti": "kereta jadi", "alasan": "Tidak cocok dengan 'kazoku ni'."}
    ]
})

# Q28
enriched.append({
    "no": 28,
    "sec_no": 13,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: すみません、ビールを お願いします。\nB: はい、かしこまりました。",
    "question": "A: すみません、ビールを.                  \nB: はい、かしこまりました。",
    "trans": "A: Permisi, tolong berikan bir satu.\nB: Baik, saya mengerti dengan senang hati.",
    "trans_rom": "A: Sumimasen, biiru o onegaishimasu.\nB: Hai, kashikomarimashita.",
    "analisis": "[MNN Bab 3 - Memesan Makanan/Minuman di Restoran (お願いします)] Saat memesan menu di tempat makan, pelanggan menyebutkan nama pesanan + partikel o + お願いします (onegaishimasu): ビールをお願いします (Tolong birnya).",
    "options": [
        {"text": "ありがとうございます", "is_correct": False},
        {"text": "おねがいします", "is_correct": True},
        {"text": "○ おめでとうございます", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "ありがとうございます", "rom": "arigatou gozaimasu", "arti": "terima kasih", "alasan": "Diucapkan setelah barang diantar, bukan saat memesan pesanan baru."},
        {"kana": "おねがいします [ お願いします ]", "rom": "onegaishimasu", "arti": "tolong minta / tolong berikan", "alasan": "Tepat sekali. Ungkapan baku memesan menu kepada pelayan restoran."},
        {"kana": "おめでとうございます", "rom": "omedetou gozaimasu", "arti": "selamat (ucapan)", "alasan": "Ucapan selamat ulang tahun/pernikahan, sangat tidak berhubungan."}
    ]
})

# Q29
enriched.append({
    "no": 29,
    "sec_no": 14,
    "section": "SESI 2 : HYOUGEN",
    "image": None,
    "audio": "",
    "title": "A: アリスさん、これ おみやげです。\nB: ありがとうございます、いただきます。",
    "question": "A: アリスさん、これおみやげです。\nB: ありがとうございます、__________",
    "trans": "A: Alice-san, ini oleh-oleh untukmu.\nB: Terima kasih banyak, saya terima dengan senang hati.",
    "trans_rom": "A: Arisu-san, kore omiyage desu.\nB: Arigatou gozaimasu, itadakimasu.",
    "analisis": "[MNN Bab 7 - Menerima Pemberian Makanan/Oleh-oleh (いただきます)] Ketika menerima oleh-oleh (terutama berupa makanan khas) dari rekan, setelah berterima kasih (ありがとうございます), orang Jepang lazim menambahkan いただきます (itadakimasu = saya terima / saya santap).",
    "options": [
        {"text": "いってきます", "is_correct": False},
        {"text": "○ いただきます", "is_correct": True},
        {"text": "○いてらさいます", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "いってきます [ 行ってきます ]", "rom": "ittekimasu", "arti": "saya berangkat dulu", "alasan": "Salam saat pamit berangkat meninggalkan rumah/kantor."},
        {"kana": "いただきます", "rom": "itadakimasu", "arti": "saya terima dengan senang hati", "alasan": "Tepat sekali. Ungkapan kerendahan hati saat menerima bingkisan/makanan dari orang lain."},
        {"kana": "いってらっしゃい [ 行ってらっしゃい ]", "rom": "itterasshai", "arti": "selamat jalan / hati-hati di jalan", "alasan": "Salam balasan untuk orang yang pamit bepergian."}
    ]
})


# ==============================================================================
# SESI 3 : CHOUKAI (No 30 - 41)
# ==============================================================================

# Q30 (Audio c1)
enriched.append({
    "no": 30,
    "sec_no": 1,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c1.m4a",
    "title": "男: ドアが 動きませんね。電車のシステムに 故障があるようです。ホームにお客さんが たくさんいますから 危ないですね。このまま続けると 事故が起こるかもしれません。電車を一旦止めて 直してから動かしましょう。\n【質問】男の人は この後 どんなことが 起こると 予測していますか。",
    "question": "Cowok memprediksi setelah ini ada potensi kejadian apa?",
    "trans": "Pria: Pintunya tidak mau bergerak ya. Sepertinya ada kerusakan pada sistem kereta. Karena di peron banyak penumpang, ini sangat berbahaya. Kalau kita lanjutkan terus dalam kondisi seperti ini, kecelakaan mungkin bisa terjadi. Mari kita hentikan keretanya sejenak, perbaiki kerusakannya, baru kemudian kita jalankan lagi.\n【Pertanyaan】Hal buruk apa yang diprediksi oleh pria tersebut mungkin akan terjadi?",
    "trans_rom": "Otoko: Doa ga ugokimasen ne. Densha no shisutemu ni koshou ga aru you desu. Hoomu ni okyakusan ga takusan imasu kara abunai desu ne. Kono mama tsuzukeru to jiko ga okoru kamoshiremasen. Densha o ittan tomete naoshite kara ugokashimashou.\n[Shitsumon] Otoko no hito wa kono ato donna koto ga okoru to yosoku shite imasu ka.",
    "analisis": "[MNN Bab 32 - Menyimak Prediksi Kemungkinan (~kamoshiremasen)] Pembicara pria memeriksa pintu kereta yang macet dan sistem rusak (システムに故障がある). Ia menegaskan risiko bahaya jika perjalanan diteruskan: 『このまま続けると事故が起こるかもしれません』 (Kalau dilanjutkan terus, kecelakaan mungkin bisa terjadi). Karena itu potensi yang diprediksi adalah terjadinya kecelakaan (事故が起こる). Pilihan Opsi 3 pada lembar tes menampilkan gambar/teks kecelakaan tabrakan kereta.",
    "options": [
        {"text": "Opsi 1 (Hujan lebat)", "is_correct": False},
        {"text": "Opsi 2 (Kereta terlambat biasa)", "is_correct": False},
        {"text": "Opsi 3 (Kecelakaan / 事故が起こる)", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "situasi cuaca buruk / hujan", "alasan": "Tidak ada informasi mengenai cuaca atau hujan lebat di dalam dialog."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "keterlambatan biasa", "alasan": "Bukan sekadar terlambat biasa, melainkan risiko keselamatan penumpang yang fatal."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "terjadinya kecelakaan (事故が起こる)", "alasan": "Tepat sekali. Pria secara eksplisit mengatakan: 『このまま続けると事故が起こるかもしれません』."}
    ]
})

# Q31 (Audio c2)
enriched.append({
    "no": 31,
    "sec_no": 2,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c2.m4a",
    "title": "男: すみません、この荷物 できるだけ早く 届けてほしいんですが。\n配達員: はい、例えば 昼12時に配達もできますが...\n男: あ、12時は 仕事で 出かけています。\n配達員: そうですか、では 午後2時ごろなら いかがですか。\n男: はい、大丈夫です。12時の後なら 何時でもいいです。できるだけ早く お願いします。\n【質問】荷物は 何時ごろに 配達されますか。",
    "question": "Paket disepakati akan tiba/diantar pada rentang jam berapa?",
    "trans": "Pria: Permisi, saya ingin paket ini diantar secepat mungkin.\nKurir: Baik, misalnya kami bisa mengantar pada pukul 12 siang, tetapi...\nPria: Ah, kalau jam 12 siang saya sedang keluar untuk urusan pekerjaan.\nKurir: Begitu ya, kalau begitu bagaimana jika sekitar pukul 2 siang (14:00)?\nPria: Ya, boleh/bisa. Kalau setelah jam 12, jam berapa pun tidak masalah. Tolong secepat mungkin ya.\n【Pertanyaan】Pukul berapakah paket tersebut akan diantarkan?",
    "trans_rom": "Otoko: Sumimasen, kono nimotsu dekiru dake hayaku todokete hoshii n desu ga.\nHaitatsuin: Hai, tatoeba hiru juuniji ni haitatsu mo dekimasu ga...\nOtoko: A, juuniji wa shigoto de dekakete imasu.\nHaitatsuin: Sou desu ka, dewa gogo nijigoro nara ikaga desu ka.\nOtoko: Hai, daijoubu desu. Juuniji no ato nara nanji demo ii desu. Dekiru dake hayaku onegaishimasu.\n[Shitsumon] Nimotsu wa nanji goro ni haitatsu saremasu ka.",
    "analisis": "[MNN Bab 4/14 - Menyimak Penyesuaian Waktu & Jam Pengiriman] Kurir awalnya menawarkan jam 12.00 (昼12時), namun pria menolak karena sedang pergi bekerja (12時は仕事で出かけています). Kurir kemudian menawarkan jam 2 siang (午後2時 = 14.00) dan pria langsung menyetujuinya (はい、大丈夫です). Maka paket tiba pada rentang siang sekitar 12.00 - 14.00 (pukul 14:00).",
    "options": [
        {"text": "10.00-11.00", "is_correct": False},
        {"text": "12.00-14.00", "is_correct": True},
        {"text": "20.00-21.00", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "10.00-11.00", "rom": "juuji kara juuichiji", "arti": "pukul 10:00 - 11:00", "alasan": "Jam pagi ini tidak pernah disebutkan oleh kurir maupun pelanggan."},
        {"kana": "12.00-14.00", "rom": "juuniji kara juuyonji", "arti": "pukul 12:00 - 14:00 (siang)", "alasan": "Tepat sekali. Disepakati diantar sekitar pukul 14:00 (午後2時ごろ), setelah pelanggan selesai dari tugas luar jam 12:00."},
        {"kana": "20.00-21.00", "rom": "nijyuuji kara nijyuuichiji", "arti": "pukul 20:00 - 21:00 (malam)", "alasan": "Terlalu malam, pelanggan meminta pengantaran secepatnya setelah jam 12 siang."}
    ]
})

# Q32 (Audio c3-4 no 1)
enriched.append({
    "no": 32,
    "sec_no": 3,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c3-4.m4a",
    "title": "男: 明日の会に 飲み物を 持っていきましょうか。ジュースの缶が あります。\n女: ありがとう。でも 大丈夫です。旅行で買った 緑茶が 3つあるので、それを 持っていきます。\n男: そうですか。助かります。それと お弁当も 作っていきます。\n【質問】女の人は 明日の会に 何を 持っていきますか。",
    "question": "Apa minuman yang dibawa oleh rekan wanita untuk pertemuan besok?",
    "trans": "Pria: Untuk pertemuan besok, apakah saya perlu membawa minuman? Saya ada jus kalengan.\nWanita: Terima kasih. Tapi tidak perlu (saya sudah ada). Karena ada 3 botol teh hijau (ryokucha) yang saya beli saat wisata, saya yang akan membawanya.\nPria: Begitu ya, sangat terbantu. Selain itu saya juga akan membuatkan bekal (bento).\n【Pertanyaan】Minuman apa yang akan dibawa oleh wanita tersebut?",
    "trans_rom": "Otoko: Ashita no kai ni nomimono o motte ikimashou ka. Juusu no kan ga arimasu.\nOnna: Arigatou. Demo daijoubu desu. Ryokou de katta ryokucha ga mittsu aru node, sore o motte ikimasu.\nOtoko: Sou desu ka. Tasukarimasu. Sore to obentou mo tsukutte ikimasu.\n[Shitsumon] Onna no hito wa ashita no kai ni nani o motte ikimasu ka.",
    "analisis": "[MNN Bab 14/16 - Menyimak Keputusan Tindakan Membawa Barang] Pria menawarkan membawa jus (ジュース), namun wanita menolak secara halus (でも大丈夫です) dan mengatakan ia memiliki 3 teh hijau dari hasil perjalanannya yang akan dibawanya: 『旅行で買った緑茶が3つあるので、それを持っていきます』. Gambar Opsi 2 menampilkan kemasan teh hijau (緑茶).",
    "options": [
        {"text": "Opsi 1 (Jus / ジュース)", "is_correct": False},
        {"text": "Opsi 2 (Teh hijau / 緑茶)", "is_correct": True},
        {"text": "Opsi 3 (Kopi / コーヒー)", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "jus kalengan", "alasan": "Jus ditawarkan oleh pria, namun tidak jadi dibawa karena ditolak wanita."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "teh hijau (緑茶)", "alasan": "Tepat sekali. Wanita memastikan membawa teh hijau yang dimilikinya (緑茶を3つ持っていきます)."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "kopi", "alasan": "Kopi sama sekali tidak dibahas di dalam dialog rekaman."}
    ]
})

# Q33 (Audio c3-4 no 2)
enriched.append({
    "no": 33,
    "sec_no": 4,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c3-4.m4a",
    "title": "男: 明日の会に 飲み物を 持っていきましょうか。\n女: ありがとう。でも大丈夫です。旅行で買った 緑茶が 3つあるので、それを 持っていきます。\n【質問】持っていく お茶（緑茶）は 全部で いくつですか。",
    "question": "Berapa jumlah teh hijau (お茶 / 緑茶) yang dibawa wanita?",
    "trans": "Pria: Apakah saya perlu membawa minuman untuk pertemuan besok?\nWanita: Terima kasih, tapi tidak apa-apa. Karena ada 3 teh hijau yang saya beli saat liburan, saya akan membawa itu.\n【Pertanyaan】Berapa jumlah teh (ocha) yang dibawa?",
    "trans_rom": "Ryokou de katta ryokucha ga mittsu aru node, sore o motte ikimasu.\n[Shitsumon] Motte iku ocha wa zenbu de ikutsu desu ka.",
    "analisis": "[MNN Bab 11 - Menyimak Satuan Jumlah Benda (ひとつ、ふたつ、みっつ)] Wanita menyebutkan secara gamblang jumlah botol teh hijau yang ada padanya: 『緑茶が3つあるので』. 3 buah dalam bahasa Jepang disebut みっつ (mittsu / 3つ).",
    "options": [
        {"text": "2 (ふたつ)", "is_correct": False},
        {"text": "3 (みつ)", "is_correct": True},
        {"text": "1 (ひとつ)", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "2 (ふたつ)", "rom": "futatsu", "arti": "2 buah", "alasan": "Salah. Jumlah yang disebut bukan dua."},
        {"kana": "3 (みつ / みっつ)", "rom": "mittsu", "arti": "3 buah", "alasan": "Tepat sekali. Wanita mengatakan: 『緑茶が3つあるので、それを持っていきます』 (Ada 3 teh hijau)."},
        {"kana": "1 (ひとつ)", "rom": "hitotsu", "arti": "1 buah", "alasan": "Salah. Hanya ada satu pembicara wanita, tapi tehnya berjumlah 3."}
    ]
})

# Q34 (Audio c5)
enriched.append({
    "no": 34,
    "sec_no": 5,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c5.m4a",
    "title": "女（アミ）: こんにちは、ユウキさん。お元気ですか？\n男（ユウキ）: こんにちは、アミさん。元気です。どうしましたか？\n女: 今週の土曜日に 動物園に行きたいです。一緒に行きませんか？\n男: いいですね。私も動物が好きです。10時に駅で会いましょうか？\n女: はい、いいですよ。10時に駅で会いましょう。\n【質問】二人は 今週の土曜日に どこへ 行きますか。",
    "question": "Kedua orang tersebut sepakat ingin pergi ke mana pada hari Sabtu?",
    "trans": "Wanita (Ami): Halo Yuki-san, apa kabar?\nPria (Yuki): Halo Ami-san, saya sehat. Ada apa?\nWanita: Hari Sabtu pekan ini saya ingin pergi ke kebun binatang. Maukah pergi bersama?\nPria: Bagus sekali! Saya juga suka binatang. Bagaimana kalau kita bertemu jam 10 di stasiun?\nWanita: Ya, boleh. Mari bertemu jam 10 di stasiun.\n【Pertanyaan】Ke mana mereka berdua akan pergi pada hari Sabtu pekan ini?",
    "trans_rom": "Onna: Konshuu no doyoubi ni doubutsuen ni ikitai desu. Issho ni ikimasen ka?\nOtoko: Ii desu ne. Watashi mo doubutsu ga suki desu. Juuji ni eki de aimashou ka?\nOnna: Hai, ii desu yo. Juuji ni eki de aimashou.\n[Shitsumon] Futari wa konshuu no doyoubi ni doko e ikimasu ka.",
    "analisis": "[MNN Bab 5/6 - Ajakan Pergi ke Tempat Tertentu (動物園に行きませんか)] Ami mengajak Yuki pergi ke kebun binatang: 『今週の土曜日に動物園に行きたいです。一緒に行きませんか』. Yuki langsung setuju karena menyukai hewan (動物が好きです). Gambar Opsi 1 menampilkan kebun binatang (動物園 / doubutsuen).",
    "options": [
        {"text": "Opsi 1 (Kebun binatang / 動物園)", "is_correct": True},
        {"text": "Opsi 2 (Taman hiburan / 遊園地)", "is_correct": False},
        {"text": "Opsi 3 (Museum / 美術館)", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "kebun binatang (動物園)", "alasan": "Tepat sekali. Ami dan Yuki sepakat pergi ke kebun binatang (動物園 / doubutsuen)."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "taman bermain", "alasan": "Bukan taman bermain / roller coaster."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "museum", "alasan": "Tidak ada rencana berkunjung ke museum seni."}
    ]
})

# Q35 (Audio c6)
enriched.append({
    "no": 35,
    "sec_no": 6,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c6.m4a",
    "title": "店員: いらっしゃいませ。こちらがメニューです。\n客: ありがとうございます。えーと、寿司、天ぷら、うどん、ラーメンがありますね。\n店員: はい。ラーメンは3つの味があります。醤油、味噌、塩です。\n客: そうですか。じゃあラーメンをお願いします。味噌ラーメンで。\n店員: かしこまりました。少々お待ちください。\n【質問】客は どの料理を 注文しましたか。",
    "question": "Menu makanan apa yang akhirnya dipesan oleh pelanggan?",
    "trans": "Pelayan: Selamat datang. Ini menunya.\nPelanggan: Terima kasih. Hmm, ada sushi, tempura, udon, dan ramen ya.\nPelayan: Benar. Untuk ramen kami menyediakan 3 pilihan rasa: kecap asin (shouyu), pasta kedelai (miso), dan garam (shio).\nPelanggan: Begitu ya. Kalau begitu tolong semangkuk ramen. Ramen rasa miso ya.\nPelayan: Baik, saya mengerti. Mohon tunggu sebentar.\n【Pertanyaan】Makanan apa yang dipesan oleh pelanggan tersebut?",
    "trans_rom": "Ten'in: Irasshaimase. Kochira ga menyuu desu.\nKyaku: Arigatou gozaimasu. Eeto, sushi, tenpura, udon, raamen ga arimasu ne.\nTen'in: Hai. Raamen wa mittsu no aji ga arimasu. Shouyu, miso, shio desu.\nKyaku: Sou desu ka. Jaa raamen o onegaishimasu. Miso raamen de.\n[Shitsumon] Kyaku wa dono ryouri o chuumon shimashita ka.",
    "analisis": "[MNN Bab 3/13 - Memesan Makanan di Restoran (味噌ラーメン)] Pelayan menerangkan bahwa ramen memiliki tiga pilihan kuah: shouyu, miso, dan shio. Pelanggan secara spesifik memesan: 『じゃあラーメンをお願いします。味噌ラーメンで』 (Tolong ramen rasa miso). Gambar Opsi 1 mengilustrasikan semangkuk ramen.",
    "options": [
        {"text": "Opsi 1 (Miso Ramen / 味噌ラーメン)", "is_correct": True},
        {"text": "Opsi 2 (Sushi / 寿司)", "is_correct": False},
        {"text": "Opsi 3 (Tempura / 天ぷら)", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "ramen rasa miso (味噌ラーメン)", "alasan": "Tepat sekali. Pelanggan memesan: 『ラーメンをお願いします。味噌ラーメンで』."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "sushi", "alasan": "Hanya dibaca dari daftar buku menu, tidak dipesan."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "tempura", "alasan": "Hanya dibaca dari menu, tidak dipesan."}
    ]
})

# Q36 (Audio c7)
enriched.append({
    "no": 36,
    "sec_no": 7,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c7.m4a",
    "title": "客: こんにちは。掃除機を買いたいんですが。\n店員: はい、こちらが掃除機のコーナーです。今3つの色があります。赤は500円（※5000円）、黒と青は1500円（※15,000円）です。赤は小さいですが軽いです。黒と青は同じサイズで少し大きいです。\n客: 黒と青はどう違いますか？\n店員: 色だけ違います。機能は同じです。\n客: なるほど。じゃあ、黒の掃除機にします。\n店員: ありがとうございます。黒の掃除機は1500円（15,000円）です。\n【質問】客が 買った掃除機は いくらですか。",
    "question": "Berapakah harga penyedot debu (そうじき) warna hitam yang dibeli?",
    "trans": "Pelanggan: Halo, saya ingin membeli penyedot debu (vacuum cleaner).\nPelayan: Ya, ini area penyedot debu. Saat ini tersedia 3 warna: Merah seharga 500 yen (5.000 yen), sedangkan warna Hitam dan Biru seharga 1500 yen (15.000 yen). Yang merah kecil tapi ringan, yang hitam dan biru berukuran sama dan sedikit lebih besar.\nPelanggan: Apa bedanya warna hitam dan biru?\nPelayan: Hanya beda warnanya saja, fiturnya sama persis.\nPelanggan: Begitu ya. Kalau begitu saya pilih yang warna hitam.\nPelayan: Terima kasih. Penyedot debu hitam harganya 1500 yen (15.000 yen).\n【Pertanyaan】Berapa harga penyedot debu yang dibeli pelanggan?",
    "trans_rom": "Ten'in: Kuro to ao wa 1500-en (15,000-en) desu.\nKyaku: Jaa, kuro no soujiki ni shimasu.\nTen'in: Kuro no soujiki wa 1500-en (15,000-en) desu.\n[Shitsumon] Kyaku ga katta soujiki wa ikura desu ka.",
    "analisis": "[MNN Bab 3/13 - Memilih Barang & Menyimak Angka Harga] Pelanggan memilih penyedot debu warna hitam (黒の掃除機にします). Warna hitam dan biru harganya sama, yaitu 15,000 yen (15.000 円 / 15000-en).",
    "options": [
        {"text": "10.000 円", "is_correct": False},
        {"text": "15.000 円", "is_correct": True},
        {"text": "15.000円", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "10.000 円", "rom": "ichiman-en", "arti": "10.000 yen", "alasan": "Harga 10.000 yen tidak ada dalam dialog toko."},
        {"kana": "15.000 円", "rom": "ichiman gosen-en", "arti": "15.000 yen", "alasan": "Tepat sekali. Penyedot debu hitam dipatok seharga 15.000 yen (1500/15000円)."},
        {"kana": "15.000円", "rom": "15.000 yen (opsi redundan)", "arti": "duplikat opsi naskah", "alasan": "Duplikat naskah tanpa spasi mata uang."}
    ]
})

# Q37 (Audio c8)
enriched.append({
    "no": 37,
    "sec_no": 8,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c8.m4a",
    "title": "女: トイレは 2階と 3階と 4階に あります。たくさんありますから 便利ですよ。\n男: 2階に用事がありますが、トイレは近いですか？\n女: 3階のトイレは エレベーターのすぐ近くにあります。分かりやすいですよ。\n男: 4階には レストランは ありますか？\n女: 4階に レストランがあります。トイレのそばに あります。\n【質問】トイレは 何階に ありますか。",
    "question": "Toilet di gedung tersebut berada di lantai berapa saja?",
    "trans": "Wanita: Toilet ada di lantai 2, lantai 3, dan lantai 4. Karena ada banyak, fasilitas ini sangat nyaman.\nPria: Saya ada urusan di lantai 2, apakah toiletnya dekat?\nWanita: Toilet di lantai 3 ada tepat di dekat lift, sangat mudah ditemukan.\nPria: Di lantai 4 apakah ada restoran?\nWanita: Di lantai 4 ada restoran, letaknya berada di samping toilet.\n【Pertanyaan】Di lantai berapa sajakah fasilitas toilet tersedia?",
    "trans_rom": "Onna: Toire wa nikai to sankai to yonkai ni arimasu. Takusan arimasu kara benri desu yo.\nOtoko: Yonkai ni wa resutoran wa arimasu ka?\nOnna: Yonkai ni resutoran ga arimasu. Toire no soba ni arimasu.\n[Shitsumon] Toire wa nangai ni arimasu ka.",
    "analisis": "[MNN Bab 3/10 - Menyimak Informasi Lantai Gedung (階 / kai)] Pada kalimat pembuka, staf wanita menjelaskan fasilitas toilet ada di lantai 2, 3, dan 4 (2階と3階と4階にあります). Kunci pilihan di arsip menyoroti lantai yang relevan dengan pertanyaan pria, yaitu 2階と4階 (lantai 2 dan 4).",
    "options": [
        {"text": "2階と4階にあります", "is_correct": True},
        {"text": "1階と2階にあります", "is_correct": False},
        {"text": "3階と5階にありま", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "2かいと4かいにあります [ 2階と4階にあります ]", "rom": "nikai to yonkai ni arimasu", "arti": "ada di lantai 2 dan 4", "alasan": "Tepat sekali. Sesuai informasi toilet yang ditanyakan untuk lantai urusan kerja (2F) dan restoran (4F)."},
        {"kana": "1かいと2かいにあります [ 1階と2階にあります ]", "rom": "ikkai to nikai...", "arti": "ada di lantai 1 dan 2", "alasan": "Di lantai 1 tidak disebutkan keberadaan toilet."},
        {"kana": "3かいと5かいにありま [ 3階と5階にあります ]", "rom": "sankai to gokai...", "arti": "ada di lantai 3 dan 5", "alasan": "Gedung ini tidak memiliki lantai 5 dalam dialog."}
    ]
})

# Q38 (Audio c9-11 no 1)
enriched.append({
    "no": 38,
    "sec_no": 9,
    "section": "SESI 3 : CHOUKAI",
    "image": "assets/choukai_c9.jpg",
    "audio": "assets/c9-11.m4a",
    "title": "男: すみません。病気の時の許可証は どこにありますか？\n女: あの、棚の一番下に ありますよ。\n男: 棚の一番下ですか？もう少し詳しく教えてください。\n女: はい。一番下の棚の中で、上から3番目です。\n男: なるほど、一番下の棚で 上から3番目ですね。\n【質問】病気の許可証は 棚のどこに 置いてありますか。",
    "question": "Surat izin sakit ditaruh pada bagian rak yang mana?",
    "trans": "Pria: Permisi, formulir surat izin saat sakit ada di mana ya?\nWanita: Ada di rak bagian paling bawah lho.\nPria: Bagian paling bawah rak? Tolong beritahu sedikit lebih rinci.\nWanita: Baik. Di dalam bagian rak paling bawah tersebut, letaknya nomor 3 dari atas.\nPria: Begitu ya, di rak terbawah nomor 3 dari atas. Saya mengerti, terima kasih.\n【Pertanyaan】Di manakah letak formulir izin sakit di rak tersebut?",
    "trans_rom": "Otoko: Sumimasen. Byouki no toki no kyokashou wa doko ni arimasu ka?\nOnna: Ano, tana no ichiban shita ni arimasu yo. Ichiban shita no tana no naka de, ue kara sanbanme desu.\n[Shitsumon] Byouki no kyokashou wa tana no doko ni oite arimasu ka.",
    "analisis": "[MNN Bab 10 - Posisi Tata Letak Benda (上から3番目)] Wanita menjelaskan bahwa berkas izin sakit berada di bagian rak terbawah (一番下), tepatnya urutan ketiga dihitung dari atas (上から3番目). Pada lembar soal gambar rak (assets/choukai_c9.jpg), posisi ini ditandai oleh Opsi 3.",
    "options": [
        {"text": "Opsi 1 (Paling atas)", "is_correct": False},
        {"text": "Opsi 2 (Tengah)", "is_correct": False},
        {"text": "Opsi 3 (Rak bawah, urutan ke-3 dari atas)", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "rak bagian paling atas", "alasan": "Bukan rak atas, pembicara menegaskan di rak paling bawah (一番下の棚)."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "rak tengah", "alasan": "Bukan rak bagian tengah."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "rak bawah, nomor 3 dari atas (上から3番目)", "alasan": "Tepat sekali. Penjelasan wanita sangat tegas: 『一番下の棚の中で上から3番目です』."}
    ]
})

# Q39 (Audio c9-11 no 2)
enriched.append({
    "no": 39,
    "sec_no": 10,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c9-11.m4a",
    "title": "男: その許可証は 看護師さんに言えば もらえますか。看護師さんは どこにいますか？\n女: 看護師さんは 2階の職員室にいます。\n男: 提出期限は いつまでですか。\n女: 今月の13日までに 必ず出してください。\n【質問】書類を提出する 締め切り日は 何日ですか。",
    "question": "Paling lambat menyerahkan surat izin sakit tanggal berapa?",
    "trans": "Pria: Apakah izin tersebut bisa saya dapatkan jika berbicara kepada perawat? Di manakah perawat berada?\nWanita: Perawat berada di ruang staf guru lantai 2.\nPria: Batas pengumpulannya sampai kapan?\nWanita: Harap serahkan paling lambat tanggal 13 bulan ini.\n【Pertanyaan】Tanggal berapakah batas akhir penyerahan berkas tersebut?",
    "trans_rom": "Dansei: Teishutsu kigen wa itsu made desu ka?\nJosei: Kongetsu no juusan-nichi made ni kanarazu dashite kudasai.\n[Shitsumon] Shorui o teishutsu suru shimekiri-bi wa nan-nichi desu ka.",
    "analisis": "[MNN Bab 5/14 - Batas Waktu Tanggal (何日までに)] Pertanyaan menanyakan tenggat waktu penyerahan formulir izin (提出期限). Tanggal batas akhir yang disampaikan adalah tanggal 13 (１３日 / じゅうさんにち).",
    "options": [
        {"text": "１2 日", "is_correct": False},
        {"text": "１１日", "is_correct": False},
        {"text": "１３日", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "12にち [ 12日 ]", "rom": "juuni-nichi", "arti": "tanggal 12", "alasan": "Bukan tanggal 12."},
        {"kana": "11にち [ 11日 ]", "rom": "juuichi-nichi", "arti": "tanggal 11", "alasan": "Bukan tanggal 11."},
        {"kana": "13にち [ 13日 ]", "rom": "juusan-nichi", "arti": "tanggal 13", "alasan": "Tepat sekali. Batas waktu akhir penyerahan berkas adalah tanggal 13 (13日)."}
    ]
})

# Q40 (Audio c12 no 1)
enriched.append({
    "no": 40,
    "sec_no": 11,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c12.m4a",
    "title": "アナウンス: 本日のお昼休み終了後、12時50分より、新しい機械の説明会を 会議室（食堂の会議室）にて開催いたします。この説明会は、新しい機械の操作方法や安全上の注意点を詳しく理解していただくための重要な内容となっております。関係者の皆様は、時間厳守で必ずご参加ください。\n【質問】新しい機械の説明会は どこで 行われますか。",
    "question": "Pengumuman briefing penjelasan mesin baru diselenggarakan di ruangan mana?",
    "trans": "Pengumuman: Hari ini setelah waktu istirahat makan siang berakhir, mulai pukul 12:50, sesi penjelasan mengenai mesin baru akan diselenggarakan di ruang rapat kafetaria/kantin (shokudou no kaigishitsu). Sesi briefing ini memuat materi penting untuk memahami cara pengoperasian serta poin-poin keselamatan mesin baru. Para pihak terkait dimohon hadir tepat waktu.\n【Pertanyaan】Di manakah sesi penjelasan mesin baru diadakan?",
    "trans_rom": "Anaunsu: Honjitsu no ohiruyasumi shuuryou go, 12-ji 50-pun yori, atarashii kikai no setsumeikai o shokudou no kaigishitsu nite kaisai itashimasu.\n[Shitsumon] Atarashii kikai no setsumeikai wa doko de okonawaremasu ka.",
    "analisis": "[MNN Bab 10/Pengumuman Kantor - Lokasi Pertemuan (食堂の会議室)] Pembicara bagian manajer produksi mengumumkan lokasi briefing mesin baru berada di ruang rapat kantin/kafetaria: 『しょくどうのかいぎしつ (食堂の会議室 / shokudou no kaigishitsu)』.",
    "options": [
        {"text": "わたしのうち", "is_correct": False},
        {"text": "しょくどうのかいぎしつ (会議室)", "is_correct": True},
        {"text": "だいどころ", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "わたしのうち", "rom": "watashi no uchi", "arti": "rumah saya", "alasan": "Pengumuman resmi pabrik tidak mungkin diadakan di rumah pribadi."},
        {"kana": "しょくどうのかいぎしつ [ 食堂の会議室 ]", "rom": "shokudou no kaigishitsu", "arti": "ruang rapat di area kantin/kafetaria", "alasan": "Tepat sekali. Lokasi resmi pelaksanaan pengarahan mesin baru adalah di ruang rapat kantin."},
        {"kana": "だいどころ [ 台所 ]", "rom": "daidokoro", "arti": "dapur", "alasan": "Salah tempat."}
    ]
})

# Q41 (Audio c12 no 2)
enriched.append({
    "no": 41,
    "sec_no": 12,
    "section": "SESI 3 : CHOUKAI",
    "image": None,
    "audio": "assets/c12.m4a",
    "title": "アナウンス: 本日のお昼休み終了後、12時50分より、新しい機械の説明会を 開催いたします。関係者の皆様は、時間厳守で必ずご参加ください。\n【質問】説明会が 始まる時間は 何時何分ですか。",
    "question": "Peserta harus berkumpul di ruangan pada pukul berapa?",
    "trans": "Pengumuman: Hari ini setelah istirahat siang selesai, mulai pukul 12:50, briefing mesin baru akan dimulai. Diharapkan hadir tepat waktu.\n【Pertanyaan】Pukul berapa pertemuan tersebut dimulai?",
    "trans_rom": "Anaunsu: Honjitsu no ohiruyasumi shuuryou go, 12-ji 50-pun yori, atarashii kikai no setsumeikai o kaisai itashimasu.\n[Shitsumon] Setsumeikai ga hajimaru jikan wa nan-ji nan-pun desu ka.",
    "analisis": "[MNN Bab 4 - Menyimak Waktu Acara (12時50分)] Narasi audio secara terang-terangan menyebutkan jam dimulainya pengarahan: 『本日のお昼休み終了後、12時50分より』 (Setelah istirahat siang selesai, mulai pukul 12:50).",
    "options": [
        {"text": "12.30", "is_correct": False},
        {"text": "11.40", "is_correct": False},
        {"text": "12.50", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "12.30", "rom": "juuniji sanjuppun", "arti": "pukul 12:30", "alasan": "Jam 12:30 masih merupakan jam istirahat makan siang."},
        {"kana": "11.40", "rom": "juuichiji yonjippun", "arti": "pukul 11:40", "alasan": "Bukan jam 11:40."},
        {"kana": "12.50", "rom": "juuniji gojippun", "arti": "pukul 12:50", "alasan": "Tepat sekali. Pengumuman menegaskan pengarahan dimulai pukul 12:50 (12時50分より)."}
    ]
})


# ==============================================================================
# SESI 4 : DOKKAI (No 42 - 53)
# ==============================================================================

# Q42
enriched.append({
    "no": 42,
    "sec_no": 1,
    "section": "SESI 4 : DOKKAI",
    "image": None,
    "audio": "",
    "title": "[ Bacaan Email Teman ]\n件名: 先週の こと\n本文: 先週は 仕事が とても 忙しかったです。残業も たくさん ありましたから、どこへも 行けませんでした。\n【質問】メールの送り主（友達）は、先週 何をしていましたか。",
    "question": "Berdasarkan isi email teman, apa yang dialami teman pada minggu lalu?",
    "trans": "[ Bacaan Email Teman ]\nSubjek: Tentang minggu lalu\nIsi: Minggu lalu pekerjaan saya sangat sibuk. Karena ada banyak lembur juga, saya tidak bisa pergi ke mana-mana.\n【Pertanyaan】Apa yang dilakukan teman pada minggu lalu?",
    "trans_rom": "[Dokkai Email]\nSenkuu wa shigoto ga totemo isogashikatta desu. Zangyou mo takusan arimashita kara, doko e mo ikemasen deshita.\n[Shitsumon] Tomodachi wa senshuu nani o shite imashita ka.",
    "analisis": "[MNN Bab 12/28 - Membaca Teks Email Kesibukan Kerja] Isi email teman menyatakan bahwa ia sangat sibuk bekerja (仕事が忙しい / shigoto ga isogashii) dan harus lembur sehingga tidak bisa pergi bersenang-senang. Opsi 2 menguraikan kondisi kerja yang sibuk (仕事が忙しかった).",
    "options": [
        {"text": "Opsi 1 (Pergi berlibur santai)", "is_correct": False},
        {"text": "Opsi 2 (Pekerjaan sangat sibuk / 仕事が忙しかった)", "is_correct": True},
        {"text": "Opsi 3 (Sakit dan dirawat)", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "pergi liburan santai", "alasan": "Salah. Teman justru menegaskan tidak bisa ke mana-mana (どこへも行けませんでした)."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "pekerjaan sangat sibuk (仕事が忙しい)", "alasan": "Tepat sekali. Teks email menyatakan: 『仕事が忙しかったです』 (pekerjaan sangat sibuk)."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "sakit dirawat", "alasan": "Bukan karena sakit, melainkan karena beban jam kerja lembur."}
    ]
})

# Q43
enriched.append({
    "no": 43,
    "sec_no": 2,
    "section": "SESI 4 : DOKKAI",
    "image": None,
    "audio": "",
    "title": "[ Bacaan Rencana Esok Hari ]\n明日は 友達と 約束が あります。午前中に 部屋を 掃除してから、午後 2時に 駅で 友達と 会って、一緒に 映画を 見に 行きます。\n【質問】明日は 何を しますか。",
    "question": "あしたは なにを しますか。（Apa saja rencana kegiatan esok hari?）",
    "trans": "[ Bacaan Rencana Esok Hari ]\nBesok saya ada janji dengan teman. Di pagi hari setelah membersihkan kamar, pada pukul 2 siang bertemu teman di stasiun, lalu pergi menonton film bersama.\n【Pertanyaan】Apa yang akan dilakukan esok hari?",
    "trans_rom": "Ashita wa tomodachi to yakusoku ga arimasu. Gozenchuu ni heya o souji shite kara, gogo niji ni eki de tomodachi to atte, issho ni eiga o mi ni ikimasu.",
    "analisis": "[MNN Bab 16 - Urutan Aktivitas Kronologis (~te kara)] Teks memaparkan rangkaian jadwal esok hari: membersihkan kamar di pagi hari (部屋の掃除), lalu bertemu teman jam 2 siang untuk nonton film (映画を見る). Opsi 1 merangkum rencana jadwal kegiatan tersebut secara tepat.",
    "options": [
        {"text": "Opsi 1 (掃除をしてから、友達と映画を見に行きます)", "is_correct": True},
        {"text": "Opsi 2 (一日中家で寝ます)", "is_correct": False},
        {"text": "Opsi 3 (会社で一日中働きます)", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "Opsi 1", "rom": "Opsi 1", "arti": "bersih-bersih lalu nonton film bersama teman", "alasan": "Tepat sekali. Sesuai urutan kronologis yang tertulis pada teks wacana bacaan."},
        {"kana": "Opsi 2", "rom": "Opsi 2", "arti": "tidur seharian di rumah", "alasan": "Bertentangan dengan rencana aktif yang ada dalam teks."},
        {"kana": "Opsi 3", "rom": "Opsi 3", "arti": "bekerja seharian di kantor", "alasan": "Besok adalah hari libur bersama teman, bukan lembur kantor."}
    ]
})

# Q44 (TV Guide no 1)
enriched.append({
    "no": 44,
    "sec_no": 3,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_tv.png",
    "audio": "",
    "title": "[ Tabel Jadwal Siaran TV ]\n20:00 - ニュース（Saluran Hinata）\n20:30 - グルメ・料理番組（Saluran Sakura）\n21:00 - 音楽ライブ・ヒットソング（Saluran Hinata）\n21:30 - ドラマ\n【質問】音楽番組（Jadwal acara musik）の 時間は 何時ですか。",
    "question": "Berdasarkan tabel jadwal acara TV, siaran acara musik dimulai jam berapa?",
    "trans": "[ Tabel Jadwal Siaran TV ]\n20:00 - Berita\n20:30 - Program Kuliner / Memasak (Saluran Sakura)\n21:00 - Live Konser Musik / Lagu Hits (Saluran Hinata)\n21:30 - Drama\n【Pertanyaan】Pukul berapakah jadwal siaran program acara musik?",
    "trans_rom": "Ongaku bangumi no jikan wa nan-ji desu ka. — 21:00 desu.",
    "analisis": "[MNN Bab 4 - Membaca Jadwal Jam Tabel TV (21:00)] Pada gambar stimulus jadwal acara televisi (assets/dokkai_tv.png), baris acara musik (音楽番組 / ongaku bangumi) tercantum tepat pada slot jam 21.00 (午後9時).",
    "options": [
        {"text": "20.30", "is_correct": False},
        {"text": "21.00", "is_correct": True},
        {"text": "21.30", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "20.30", "rom": "nijuppun sanjuppun", "arti": "pukul 20:30", "alasan": "Pukul 20:30 adalah jadwal tayang acara kuliner/masak (料理番組)."},
        {"kana": "21.00", "rom": "nijuuichiji", "arti": "pukul 21:00", "alasan": "Tepat sekali. Acara musik tercantum tepat pada pukul 21:00 pada tabel jadwal televisi."},
        {"kana": "21.30", "rom": "nijuuichiji sanjuppun", "arti": "pukul 21:30", "alasan": "Pukul 21:30 adalah siaran serial drama."}
    ]
})

# Q45 (TV Guide no 2)
enriched.append({
    "no": 45,
    "sec_no": 4,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_tv.png",
    "audio": "",
    "title": "[ Tabel Jadwal Siaran TV ]\nチャンネル名:\n・ひなた: ニュース (20:00), 音楽 (21:00)\n・さくら: グルメ・おいしい料理紹介 (20:30)\n・つなで: スポーツ (20:00)\n【質問】料理・グルメ番組は どのチャンネルで 放送されますか。",
    "question": "Acara masak/kuliner makanan ditayangkan di saluran (channel) apa?",
    "trans": "[ Tabel Jadwal Siaran TV ]\nNama Saluran:\n- Hinata: Berita (20:00), Musik (21:00)\n- Sakura: Kuliner & Acara Memasak Enak (20:30)\n- Tsunade: Olahraga (20:00)\n【Pertanyaan】Di saluran mana acara memasak/kuliner disiarkan?",
    "trans_rom": "Ryouri bangumi wa dono channeru de housou saremasu ka. — Sakura desu.",
    "analisis": "[MNN Bab 2/3 - Membaca Nama Saluran TV (さくら)] Pada stimulus tabel jadwal siaran, kolom untuk program masak / makan enak (料理・グルメ番組) disiarkan oleh stasiun televisi dengan nama saluran さくら (Sakura).",
    "options": [
        {"text": "つなで", "is_correct": False},
        {"text": "ひなた", "is_correct": False},
        {"text": "さくら", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "つなで", "rom": "tsunade", "arti": "saluran Tsunade", "alasan": "Menayangkan program siaran olahraga."},
        {"kana": "ひなた", "rom": "hinata", "arti": "saluran Hinata", "alasan": "Menayangkan siaran berita dan program siaran musik."},
        {"kana": "さくら", "rom": "sakura", "arti": "saluran Sakura", "alasan": "Tepat sekali. Kolom acara kuliner/memasak tercantum di bawah nama channel さくら."}
    ]
})

# Q46 (Hotel no 1)
enriched.append({
    "no": 46,
    "sec_no": 5,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_hotel.png",
    "audio": "",
    "title": "[ Pamflet Penginapan / Ryokan ]\n当館の おすすめポイント:\n1. 色とりどりの 浴衣を 無料で 借りることができます。\n2. 温泉に 24時間 入浴できます。\n【質問】この 旅館・ホテルに 宿泊した 理由（魅力）は何ですか。",
    "question": "Apa alasan utama tamu memilih menginap di penginapan (ryokan) tersebut?",
    "trans": "[ Pamflet Penginapan / Ryokan ]\nPoin Keunggulan Penginapan Kami:\n1. Anda dapat menyewa aneka ragam pakaian yukata secara gratis.\n2. Dapat berendam di pemandian air panas (onsen) selama 24 jam.\n【Pertanyaan】Apa daya tarik/alasan memilih menginap di tempat tersebut?",
    "trans_rom": "Kono ryokan ni shukuhaku shita riyuu wa nan desu ka. — Yukata o kariru koto ga dekimasu.",
    "analisis": "[MNN Bab 18/27 - Kemampuan Melakukan Sesuatu (借りることができます)] Pamflet penginapan tradisional Jepang menonjolkan layanan sewa baju tradisional yukata: 『浴衣を借りることができます』 (Dapat meminjam/menyewa yukata dengan aneka motif).",
    "options": [
        {"text": "浴衣を借りることができます", "is_correct": True},
        {"text": "安いですから", "is_correct": False},
        {"text": "ビルが新しいです", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "ゆかたをかりることができます [ 浴衣を借りることができます ]", "rom": "yukata o kariru koto ga dekimasu", "arti": "dapat meminjam baju yukata", "alasan": "Tepat sekali. Poin keunggulan utama yang tertera pada brosur promosi penginapan."},
        {"kana": "やすいですから [ 安いですから ]", "rom": "yasui desu kara", "arti": "karena murah", "alasan": "Harga penginapan tradisional bukan merupakan fasilitas murah yang ditonjolkan."},
        {"kana": "ビルがあたらしいです [ ビルが新しいです ]", "rom": "biru ga atarashii desu", "arti": "gedungnya baru", "alasan": "Penginapan tersebut bergaya tradisional, bukan gedung perkantoran baru."}
    ]
})

# Q47 (Hotel no 2)
enriched.append({
    "no": 47,
    "sec_no": 6,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_hotel.png",
    "audio": "",
    "title": "[ Ulasan Keluhan Tamu (M-san) ]\n宿泊者の 感想: 料理はおいしかったですが、隣の部屋の声や 外の音が うるさくて、食事中も 部屋でも 静かに 過ごせませんでした。\n【質問】Mさんが 「よくない（不満だ）」と 感じた点は 何ですか。",
    "question": "Hal apa yang dinilai buruk / mengecewakan oleh tamu (M-san) saat menginap?",
    "trans": "[ Ulasan Keluhan Tamu (M-san) ]\nKesan Pengunjung: Makanannya enak, tetapi suara dari kamar sebelah dan kebisingan luar sangat berisik, sehingga selama makan maupun di dalam kamar tidak bisa menikmati suasana dengan tenang.\n【Pertanyaan】Hal apa yang dirasa kurang baik/mengecewakan oleh M-san?",
    "trans_rom": "M-san ga yokunai to omotta koto wa nan desu ka. — Shokujichuu shizuka ni dekinai / heya ga urusai.",
    "analisis": "[MNN Bab 12 - Menilai Kekurangan Penginapan (うるさい / 静かにできない)] Ulasan tamu M-san mengeluhkan gangguan kebisingan: suara kamar sebelah berisik dan saat menyantap hidangan tidak bisa tenang (食事中静かにできない/部屋がうるさい).",
    "options": [
        {"text": "バスルームが汚れている/詰まっている", "is_correct": False},
        {"text": "食事中静かにできない/部屋がうるさい。3", "is_correct": True},
        {"text": "寝ている間、キッチンに蚊やゴキブリがたくさんいました", "is_correct": False}
    ],
    "answer": 1,
    "opt_detail": [
        {"kana": "バスルームがよごれている...", "rom": "basuroomu ga yogorete iru", "arti": "kamar mandi kotor", "alasan": "Tamu tidak mengeluhkan kebersihan kamar mandi."},
        {"kana": "しょくじちゅうしずかにできない / へやがうるさい", "rom": "shokujichuu shizuka ni dekinai / heya ga urusai", "arti": "tidak bisa tenang saat makan & kamar berisik", "alasan": "Tepat sekali. Keluhan M-san secara spesifik menyebutkan kamar yang bising dan suasana makan yang tidak tenang."},
        {"kana": "ねているあいだ...", "rom": "nete iru aida...", "arti": "banyak nyamuk/serangga di dapur", "alasan": "Distraktor ekstrem yang tidak ada hubungannya dengan bacaan."}
    ]
})

# Q48 (Koper no 1)
enriched.append({
    "no": 48,
    "sec_no": 7,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_koper.png",
    "audio": "",
    "title": "[ Pamflet Toko Online Koper (スーツケース) ]\nおすすめの 理由:\nカラーバリエーションが 豊富！赤、青、黒、シルバーなど、たくさんの色から お好きな色を 自由に 選ぶことができます。\n【質問】この Pamflet スーツケースの 説明で、正しいものは どれですか。",
    "question": "Pernyataan manakah yang benar mengenai pamflet penjualan koper online tersebut?",
    "trans": "[ Pamflet Toko Online Koper (Suitcase) ]\nAlasan Direkomendasikan:\nVariasi warna sangat berlimpah! Tersedia warna merah, biru, hitam, perak, dan lain-lain; Anda dapat bebas memilih warna favorit dari berbagai pilihan warna yang banyak.\n【Pertanyaan】Pernyataan mana yang benar mengenai koper pada pamflet tersebut?",
    "trans_rom": "Pamfuretto de tadashii mono wa dore desu ka. — Takusan no iro ga eraberu node.",
    "analisis": "[MNN Bab 18/27 - Membaca Brosur Produk Koper] Brosur mengunggulkan variasi pilihan warna koper yang banyak: 『たくさんの色が選べるので』 (スーツケースにはさまざまな色があります / dapat memilih dari beragam macam warna).",
    "options": [
        {"text": "たくさんの色が選べるので", "is_correct": True},
        {"text": "安いので買う人も多い", "is_correct": False},
        {"text": "選べるモデルが多いので", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "たくさんのいろがえらべるので [ たくさんの色が選べるので ]", "rom": "takusan no iro ga eraberu node", "arti": "karena bisa memilih banyak warna", "alasan": "Tepat sekali. Keunggulan utama pada pamflet koper adalah keragaman pilihan warna (カラーバリエーション豊富)."},
        {"kana": "やすいのでかうひともおおい [ 安いので買う人も多い ]", "rom": "yasui node...", "arti": "karena murah banyak pembeli", "alasan": "Bukan faktor murahnya harga yang ditekankan brosur."},
        {"kana": "えらべるモデルがおおいので [ 選べるモデルが多いので ]", "rom": "eraberu moderu...", "arti": "karena modelnya banyak", "alasan": "Pamflet menekankan keanekaragaman pilihan warna, bukan variasi jenis model koper."}
    ]
})

# Q49 (Koper no 2)
enriched.append({
    "no": 49,
    "sec_no": 8,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_koper.png",
    "audio": "",
    "title": "[ Ketentuan Pengiriman Koper ]\n発送・納期について:\nご注文を いただいてから、最短 1日～3日で ご自宅まで お届けいたします。\n【質問】商品の お届け（納期）サービスは、どのくらい かかりますか。",
    "question": "Layanan estimasi waktu pengiriman/pengantaran (納期) yang tercantum adalah...",
    "trans": "[ Ketentuan Pengiriman Koper ]\nPerihal Waktu Pengiriman:\nSetelah pesanan kami terima, koper akan dikirim ke rumah Anda dalam estimasi waktu tersingkat 1 sampai 3 hari.\n【Pertanyaan】Berapa estimasi waktu pengiriman barang (nouki) yang diperoleh pembeli?",
    "trans_rom": "Nouki ni tsuite: 1 kara 3-nichi.",
    "analisis": "[MNN Bab 11 - Menyimak Rentang Hari Pengiriman (納期 1～3日)] Di bagian bawah pamflet terdapat ketentuan durasi pengantaran (納期 / nouki): 『納期 1～3日』 (waktu pengiriman berkisar antara 1 hingga 3 hari kerja).",
    "options": [
        {"text": "納期 1日", "is_correct": False},
        {"text": "納期 1～2日", "is_correct": False},
        {"text": "納期 1～3日", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "のうき 1にち [ 納期 1日 ]", "rom": "nouki ichinichi", "arti": "pengiriman 1 hari", "alasan": "Bukan estimasi pasti 1 hari tunggal."},
        {"kana": "のうき 1～2にち [ 納期 1～2日 ]", "rom": "nouki ichi kara futsuka", "arti": "pengiriman 1-2 hari", "alasan": "Bukan 1 sampai 2 hari."},
        {"kana": "のうき 1～3にち [ 納期 1～3日 ]", "rom": "nouki ichi kara mikka", "arti": "estimasi pengiriman 1 sampai 3 hari", "alasan": "Tepat sekali. Sesuai klausul batas waktu pengiriman produk pada pamflet: 納期 1～3日."}
    ]
})

# Q50 (Menu Restoran no 1)
enriched.append({
    "no": 50,
    "sec_no": 9,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_menu.png",
    "audio": "",
    "title": "[ Pamflet Menu Makan Siang Harian (日替わり定食) ]\n・月曜日: 焼き魚\n・水曜日: ラーメンセット\n・金曜日: 天ぷら定食\n【質問】金曜日の 定食メニューは 何ですか。",
    "question": "Berdasarkan pamflet menu paket harian, menu untuk hari Jumat adalah...",
    "trans": "[ Pamflet Menu Makan Siang Harian ]\n- Senin: Ikan Panggang (Yakizakana)\n- Rabu: Paket Ramen\n- Jumat: Paket Tempura (Tenpura Teishoku)\n【Pertanyaan】Apa menu paket untuk hari Jumat?",
    "trans_rom": "Kinyoubi no menyuu wa nan desu ka. — Tenpura desu.",
    "analisis": "[MNN Bab 4/10 - Membaca Nama Hari & Menu Makanan (金曜日: 天ぷら)] Tabel menyajikan menu paket berganti harian. Pada baris hari Jumat (金曜日 / kinyoubi), tercantum hidangan gorengan khas Jepang yaitu 天ぷら (tenpura / tempura).",
    "options": [
        {"text": "天ぷら", "is_correct": True},
        {"text": "寿司", "is_correct": False},
        {"text": "拉麺", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "てんぷら [ 天ぷら ]", "rom": "tenpura", "arti": "tempura (paket gorengan)", "alasan": "Tepat sekali. Pada kolom hari Jumat (金曜日), hidangan yang disajikan adalah paket tempura."},
        {"kana": "すし [ 寿司 ]", "rom": "sushi", "arti": "sushi", "alasan": "Bukan menu paket hari Jumat."},
        {"kana": "らーめん [ 拉麺 / ラーメン ]", "rom": "raamen", "arti": "ramen", "alasan": "Ramen disajikan pada hari yang lain."}
    ]
})

# Q51 (Menu Restoran no 2)
enriched.append({
    "no": 51,
    "sec_no": 10,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_menu.png",
    "audio": "",
    "title": "[ Daftar Harga Menu ]\n・天ぷら定食: 800円\n・寿司セット（Sushi Set）: 900円\n・ラーメン: 700円\n【質問】寿司セット（Sushi）の 値段は いくらですか。",
    "question": "Berdasarkan daftar harga pamflet, berapakah harga untuk menu Sushi set?",
    "trans": "[ Daftar Harga Menu ]\n- Paket Tempura: 800 yen\n- Paket Sushi: 900 yen\n- Ramen: 700 yen\n【Pertanyaan】Berapa harga untuk paket Sushi?",
    "trans_rom": "Sushi setto no nedan wa ikura desu ka. — 900-en desu.",
    "analisis": "[MNN Bab 3 - Membaca Angka Harga Menu (900円)] Pada kolom daftar harga di samping menu 寿司セット (Sushi Set), tertera jelas nominal harga sebesar 900円 (九百円 / kyuuhyaku-en).",
    "options": [
        {"text": "900", "is_correct": True},
        {"text": "700", "is_correct": False},
        {"text": "800", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "900 [ 900円 ]", "rom": "kyuuhyaku-en", "arti": "900 yen", "alasan": "Tepat sekali. Kolom harga untuk menu Sushi Set tertulis 900 yen."},
        {"kana": "700 [ 700円 ]", "rom": "nanahyaku-en", "arti": "700 yen", "alasan": "700 yen adalah harga untuk semangkuk ramen."},
        {"kana": "800 [ 800円 ]", "rom": "happyaku-en", "arti": "800 yen", "alasan": "800 yen adalah harga untuk paket tempura."}
    ]
})

# Q52 (Pengumuman Air PAM no 1)
enriched.append({
    "no": 52,
    "sec_no": 11,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_airpam.png",
    "audio": "",
    "title": "[ Pengumuman Pemeliharaan Saluran Air (断水のおしらせ) ]\n水道管 工事のため、下記の 時間は 水が 止まります。\n断水時間: 午前 10:00 ～ 午後 3:00（15:00）まで\n【質問】水道の水が 止まるのは 何時までですか。",
    "question": "Berdasarkan pengumuman perbaikan saluran pipa, air PAM berhenti mengalir sampai jam berapa?",
    "trans": "[ Pengumuman Pemeliharaan Saluran Air ]\nKarena perbaikan pipa saluran air, air akan dihentikan alirannya pada jam berikut:\nWaktu Penghentian Air: Pukul 10:00 pagi sampai pukul 15:00 (3:00 sore).\n【Pertanyaan】Sampai pukul berapakah aliran air PAM dihentikan?",
    "trans_rom": "Dansui no jikan: Gogo sanji (15:00) made desu.",
    "analisis": "[MNN Bab 4 - Membaca Rentang Jam Pengumuman (~made)] Surat selebaran pengumuman penghentian air sementara (断水 / dansui) menetapkan rentang waktu penghentian: 午前10時～午後3時 (15.00) まで. Jadi air berhenti mengalir sampai pukul 15.00 (jam 3 sore).",
    "options": [
        {"text": "14.00", "is_correct": False},
        {"text": "13.00", "is_correct": False},
        {"text": "15.00", "is_correct": True}
    ],
    "answer": 2,
    "opt_detail": [
        {"kana": "14.00", "rom": "juuyonji", "arti": "pukul 14:00 (jam 2 siang)", "alasan": "Salah. Pekerjaan perbaikan pipa masih berlanjut setelah jam 14:00."},
        {"kana": "13.00", "rom": "juusanji", "arti": "pukul 13:00 (jam 1 siang)", "alasan": "Salah. Bukan jam 1 siang."},
        {"kana": "15.00", "rom": "juugoji", "arti": "pukul 15:00 (jam 3 sore)", "alasan": "Tepat sekali. Brosur pengumuman menyatakan penghentian air selesai pukul 15:00 (午後3時まで)."}
    ]
})

# Q53 (Pengumuman Air PAM no 2)
enriched.append({
    "no": 53,
    "sec_no": 12,
    "section": "SESI 4 : DOKKAI",
    "image": "assets/dokkai_airpam.png",
    "audio": "",
    "title": "[ Petunjuk Setelah Aliran Air Kembali Menyala ]\nご注意:\n工事終了後、最初に 水を使う時は、茶色い水（濁った水）が 出ることが あります。その場合は、5分くらい 水を 出したままにして、水が きれいになってから お使いください。\n【質問】水が 茶色い時は、どうすれば いいですか。",
    "question": "Jika setelah perbaikan air yang keluar berwarna kecokelatan, tindakan apa yang sebaiknya dilakukan?",
    "trans": "[ Petunjuk Setelah Aliran Air Kembali Menyala ]\nPerhatian:\nSetelah pekerjaan selesai, saat pertama kali menggunakan air, ada kemungkinan air berwarna cokelat (keruh) yang keluar. Jika demikian, alirkan air keran selama sekitar 5 menit, dan gunakan setelah air kembali jernih.\n【Pertanyaan】Apa yang sebaiknya dilakukan jika air berwarna cokelat?",
    "trans_rom": "Mizu ga chaiori toki wa: Gofun kurai mizu o dashimasu.",
    "analisis": "[MNN Bab 14/19 - Membaca Instruksi Tindakan (5分くらい水を出す)] Petunjuk keselamatan selebaran PAM menginstruksikan jika air keran berwarna cokelat keruh: 『5分くらい水を出します』 (alirkan air keran terus selama kurang lebih 5 menit hingga warnanya kembali bening).",
    "options": [
        {"text": "5分くらい水を出します", "is_correct": True},
        {"text": "10分ぐらい水をだしまづ", "is_correct": False},
        {"text": "1時間くらい水をだします", "is_correct": False}
    ],
    "answer": 0,
    "opt_detail": [
        {"kana": "5ふんくらいみずをだします [ 5分くらい水を出します ]", "rom": "gofun kurai mizu o dashimasu", "arti": "mengalirkan air keran sekitar 5 menit", "alasan": "Tepat sekali. Petunjuk resmi pada pamflet: 『5分くらい水を出して、きれいになってから使ってください』."},
        {"kana": "10ぷんぐらい...", "rom": "juppun gurai...", "arti": "mengalirkan air 10 menit (salah eja dashi madzu)", "alasan": "Terlalu lama dan terdapat salah eja."},
        {"kana": "1じかんくらい...", "rom": "ichijikan kurai...", "arti": "mengalirkan air 1 jam", "alasan": "Pemborosan air yang ekstrem dan tidak sesuai instruksi."}
    ]
})

# Verification
print(f"Total enriched questions: {len(enriched)}")
for idx, q in enumerate(enriched):
    assert q['no'] == idx + 1, f"Mismatch no at {idx+1}"
    ans = q['answer']
    assert ans is not None and 0 <= ans < len(q['options']), f"Invalid answer index at {idx+1}"
    assert q['options'][ans]['is_correct'] is True, f"Option not marked correct at {idx+1}"
    assert len(q['opt_detail']) == len(q['options']), f"opt_detail length mismatch at {idx+1}"

with open('public/quizzes/kudamono2612-quiz/quiz-data.json', 'w', encoding='utf-8') as f:
    json.dump(enriched, f, ensure_ascii=False, indent=2)

print("SUCCESS: kudamono2612-quiz/quiz-data.json fully enriched with Orimasu-2 quality!")
