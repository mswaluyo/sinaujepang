const fs = require('fs');

// Data standar komprehensif untuk SAIFU 2612 sesuai standar Orimasu 2
const saifu_enriched = [
  // SESI 1: MOJIGOI (1-12)
  {
    no: 1,
    title: "",
    subTitle: "",
    img: "assets/1_img_4.jpg",
    audio: "",
    options: [
      { text: "たいふ", img: "" },
      { text: "さいふ", img: "" },
      { text: "らいふ", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Gambar menunjukkan sebuah dompet (財布 / さいふ).",
    trans_rom: "-",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 2 - Kosakata Benda Sehari-hari] Gambar menampilkan sebuah dompet tempat menyimpan uang dan kartu. Dalam bahasa Jepang, 'dompet' disebut さいふ (saifu - kanji: 財布). Pilihan たいふ dan らいふ merupakan kata pengecoh kemiripan pelafalan kana.",
    opt_detail: [
      { kana: "たいふ", rom: "taifu", arti: "bukan kata baku", alasan: "Pengecoh pelafalan huruf kana た (ta), bukan nama benda dompet." },
      { kana: "さいふ [ 財布 ]", rom: "saifu", arti: "dompet", alasan: "Tepat sekali. さいふ (saifu) berarti dompet, sesuai dengan visual gambar yang disajikan." },
      { kana: "らいふ", rom: "raifu", arti: "kehidupan / life", alasan: "Kata serapan serapan katakana ライフ (life), bukan nama benda dompet." }
    ],
    kunci_id: "さいふ",
    salah: "Pilihan lain tidak cocok dengan gambar/bacaan dan kunci file jawaban.",
    opt_note: ["(taifu) pengecoh", "(saifu) dompet", "(raifu) life / hidup"]
  },
  {
    no: 2,
    title: "",
    subTitle: "",
    img: "assets/1_img_3.jpg",
    audio: "",
    options: [
      { text: "はし", img: "" },
      { text: "スプーン", img: "" },
      { text: "フォッグ", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Gambar menunjukkan sebuah sendok makan.",
    trans_rom: "-",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 7 - Alat Makan] Gambar memperlihatkan alat makan sendok. Sendok makan dalam bahasa Jepang diserap dari kata spoon menjadi katakana スプーン (supuun). はし adalah sumpit, sedangkan garpu adalah フォーク (fooku).",
    opt_detail: [
      { kana: "はし [ 箸 ]", rom: "hashi", arti: "sumpit", alasan: "はし (hashi) berarti sumpit makan khas Jepang, bukan sendok." },
      { kana: "スプーン", rom: "supuun", arti: "sendok", alasan: "Tepat sekali. スプーン (supuun) adalah kata serapan katakana untuk sendok makan." },
      { kana: "フォッグ", rom: "foggu", arti: "kabut / fog", alasan: "フォッグ (fog) berarti kabut. Untuk garpu seharusnya フォーク (fooku)." }
    ],
    kunci_id: "スプーン",
    salah: "Pilihan lain tidak cocok dengan gambar/bacaan dan kunci file jawaban.",
    opt_note: ["(hashi) sumpit", "(supuun) sendok", "(foggu) kabut"]
  },
  {
    no: 3,
    title: "",
    subTitle: "",
    img: "assets/1_img_2.jpg",
    audio: "",
    options: [
      { text: "強い", img: "" },
      { text: "弱い", img: "" },
      { text: "怖い。こわい", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Gambar menunjukkan ekspresi seseorang yang merasa ketakutan / seram.",
    trans_rom: "-",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 12 - Kata Sifat-i (Emosi & Perasaan)] Gambar memperlihatkan raut wajah ketakutan. Kata sifat-i untuk 'takut / menyeramkan' dalam bahasa Jepang adalah 怖い / こわい (kowai). 強い (tsuyoi) berarti kuat, sedangkan 弱い (yowai) berarti lemah.",
    opt_detail: [
      { kana: "強い [ つよい ]", rom: "tsuyoi", arti: "kuat", alasan: "強い (tsuyoi) berarti bertenaga/kuat fisik, tidak mewakili ekspresi takut." },
      { kana: "弱い [ よわい ]", rom: "yowai", arti: "lemah", alasan: "弱い (yowai) berarti lemah fisik atau tidak tahan banting." },
      { kana: "怖い [ こわい ]", rom: "kowai", arti: "takut / menyeramkan", alasan: "Tepat sekali. 怖い (kowai) menggambarkan rasa takut atau perasaan ngeri." }
    ],
    kunci_id: "怖い。こわい",
    salah: "Pilihan lain tidak cocok dengan gambar/bacaan dan kunci file jawaban.",
    opt_note: ["(tsuyoi) kuat", "(yowai) lemah", "(kowai) takut"]
  },
  {
    no: 4,
    title: "わたし は。。。。。を すいません。",
    subTitle: "Watashi wa ..... o suimasen.",
    img: "",
    audio: "",
    options: [
      { text: "やすい", img: "" },
      { text: "たばこ", img: "" },
      { text: "くだもの", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Saya tidak merokok.",
    trans_rom: "Watashi wa tabako o suimasen.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 6 - Kolokasi Kata Benda + Kata Kerja (すいます)] Frasa standar untuk merokok dalam bahasa Jepang adalah たばこを すいます (tabako o suimasu). Bentuk negatif sopannya adalah たばこを すいません (tidak merokok). やすい adalah kata sifat (murah), dan くだもの adalah buah-buahan yang dipasangkan dengan たべます.",
    opt_detail: [
      { kana: "やすい [ 安い ]", rom: "yasui", arti: "murah", alasan: "Merupakan kata sifat-i, tidak dapat menjadi objek partikel を untuk kata kerja すいます." },
      { kana: "たばこ", rom: "tabako", arti: "rokok", alasan: "Tepat sekali. Pasangan frasa baku untuk kata kerja すいます (menghisap) adalah たばこ (rokok)." },
      { kana: "くだもの [ 果物 ]", rom: "kudamono", arti: "buah-buahan", alasan: "くだもの berpasangan dengan kata kerja 食べます (たべます / makan), bukan すいます." }
    ],
    kunci_id: "たばこ",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(yasui) murah", "(tabako) rokok", "(kudamono) buah"]
  },
  {
    no: 5,
    title: "かえる前に、電気を。。。。。。。。ください",
    subTitle: "Kaeru mae ni, denki o ........ kudasai",
    img: "",
    audio: "",
    options: [
      { text: "やして", img: "" },
      { text: "けして", img: "" },
      { text: "あけて", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Sebelum pulang, tolong matikan lampu.",
    trans_rom: "Kaeru mae ni, denki o keshite kudasai.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 14 - Permohonan Sopan ~てください & Kosakata Alat Listrik] Kata kerja untuk memadamkan/mematikan lampu atau api adalah 消します (けします - keshimasu). Perubahan bentuk ~te dari 消します adalah 消して (けして). Pola 電気を けして ください berarti 'tolong matikan lampu'. あけて (buka) tidak lazim untuk lampu.",
    opt_detail: [
      { kana: "やして", rom: "yashite", arti: "bukan bentuk baku", alasan: "Bukan bentuk perubahan kata kerja baku untuk mematikan lampu." },
      { kana: "けして [ 消して ]", rom: "keshite", arti: "matikan / padamkan", alasan: "Tepat sekali. Bentuk ~te dari 消します (keshimasu) yang berarti mematikan lampu listrik." },
      { kana: "あけて [ 開けて ]", rom: "akete", arti: "bukalah", alasan: "あけて digunakan untuk membuka pintu (ドアを開けて) atau jendela, bukan lampu." }
    ],
    kunci_id: "けして",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(yashite) bukan baku", "(keshite) matikan", "(akete) buka"]
  },
  {
    no: 6,
    title: "山の上から。。。。。。けしきを見ました。",
    subTitle: "Yama no ue kara ...... keshiki o mimashita.",
    img: "",
    audio: "",
    options: [
      { text: "たかい", img: "" },
      { text: "さびしい", img: "" },
      { text: "うつくしい", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Dari atas gunung saya melihat pemandangan yang indah.",
    trans_rom: "Yama no ue kara utsukushii keshiki o mimashita.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 8/12 - Modifikasi Kata Benda dengan Kata Sifat-i] Kata けしき (keshiki - 景色) berarti pemandangan alam. Kata sifat-i yang paling tepat dan alami untuk menerangkan pemandangan alam yang mengagumkan adalah 美しい / うつくしい (utsukushii = indah/cantik). たかい (tinggi) menerangkan gunungnya, sedangkan さびしい berarti sepi/kesepian.",
    opt_detail: [
      { kana: "たかい [ 高い ]", rom: "takai", arti: "tinggi / mahal", alasan: "Menerangkan ketinggian gunung (高い山), tidak lazim menerangkan kata pemandangan (けしき)." },
      { kana: "さびしい [ 寂しい ]", rom: "sabishii", arti: "sepi / kesepian", alasan: "Menggambarkan perasaan sunyi/sedih, kurang cocok untuk pemandangan luas dari puncak gunung." },
      { kana: "うつくしい [ 美しい ]", rom: "utsukushii", arti: "indah / elok", alasan: "Tepat sekali. うつくしい けしき (pemandangan yang indah) adalah kolokasi yang sangat natural." }
    ],
    kunci_id: "うつくしい",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(takai) tinggi", "(sabishii) sepi", "(utsukushii) indah"]
  },
  {
    no: 7,
    title: "東口へいってください。",
    subTitle: "Higashiguchi e itte kudasai.",
    img: "",
    audio: "",
    options: [
      { text: "ひだりぐち", img: "" },
      { text: "ひがしぐち", img: "" },
      { text: "みなみぐち", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Silakan pergi ke pintu gerbang timur.",
    trans_rom: "Higashiguchi e itte kudasai.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 10/Kanji A2 - Arah Mata Angin] Kanji 東 berarti 'timur' dibaca ひがし (higashi). Gabungan 東口 (pintu timur) dibaca ひがしぐち (higashiguchi). Pintu barat = にしぐち, pintu selatan = みなみぐち, pintu utara = きたぐち.",
    opt_detail: [
      { kana: "ひだりぐち [ 左口 ]", rom: "hidariguchi", arti: "pintu kiri", alasan: "Bukan bacaan untuk kanji arah timur (東)." },
      { kana: "ひがしぐち [ 東口 ]", rom: "higashiguchi", arti: "pintu gerbang timur", alasan: "Tepat sekali. Kanji 東 dibaca ひがし (higashi) + 口 (kuch/guchi = pintu/gerbang)." },
      { kana: "みなみぐち [ 南口 ]", rom: "minamiguchi", arti: "pintu gerbang selatan", alasan: "Merupakan bacaan untuk pintu gerbang selatan (南口)." }
    ],
    kunci_id: "ひがしぐち",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(hidariguchi) pintu kiri", "(higashiguchi) pintu timur", "(minamiguchi) pintu selatan"]
  },
  {
    no: 8,
    title: "去年",
    subTitle: "Kyonen",
    img: "",
    audio: "",
    options: [
      { text: "きょねん", img: "" },
      { text: "きょうねん", img: "" },
      { text: "きょえねん", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Tahun lalu (去年).",
    trans_rom: "Kyonen",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 5/Kanji Dasar - Keterangan Waktu Lampau] Kanji 去年 (tahun lalu) memiliki bacaan baku きょねん (kyonen). Huruf kanji 去 dibaca きょ (pendek tanpa vokal panjang), dan 年 dibaca ねん. Opsi きょうねん memanjangkan vokal secara salah.",
    opt_detail: [
      { kana: "きょねん [ 去年 ]", rom: "kyonen", arti: "tahun lalu", alasan: "Tepat sekali. Bacaan kanji yang benar untuk 去年 adalah きょねん." },
      { kana: "きょうねん", rom: "kyounen", arti: "salah bacaan", alasan: "Salah vokal panjang. Kanji 去 dibaca きょ (pendek), bukan きょう." },
      { kana: "きょえねん", rom: "kyoenen", arti: "bukan ejaan baku", alasan: "Bukan pelafalan baku dalam bahasa Jepang." }
    ],
    kunci_id: "きょねん",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(kyonen) tahun lalu", "(kyounen) salah vokal", "(kyoenen) bukan baku"]
  },
  {
    no: 9,
    title: "親切",
    subTitle: "Shinsetsu",
    img: "",
    audio: "",
    options: [
      { text: "しんせつ", img: "" },
      { text: "しあわせ", img: "" },
      { text: "きれい", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Ramah / baik hati (親切).",
    trans_rom: "Shinsetsu",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 8 - Kata Sifat-na & Bacaan Kanji] Kanji 親切 dibaca しんせつ (shinsetsu) yang tergolong kata sifat-na dengan arti ramah, baik hati, atau suka menolong. しあわせ berarti bahagia (幸せ), dan きれい berarti cantik/bersih (綺麗).",
    opt_detail: [
      { kana: "しんせつ [ 親切 ]", rom: "shinsetsu", arti: "ramah / baik hati", alasan: "Tepat sekali. Bacaan kanji yang tepat untuk 親切 adalah しんせつ." },
      { kana: "しあわせ [ 幸せ ]", rom: "shiawase", arti: "bahagia", alasan: "Merupakan bacaan untuk kanji 幸せ (bahagia)." },
      { kana: "きれい [ 綺麗 ]", rom: "kirei", arti: "cantik / bersih", alasan: "Merupakan kata sifat-na yang berarti cantik atau bersih." }
    ],
    kunci_id: "しんせつ",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(shinsetsu) ramah", "(shiawase) bahagia", "(kirei) cantik/bersih"]
  },
  {
    no: 10,
    title: "京都 は 。。。。。まちです",
    subTitle: "Kyouto wa ..... machi desu",
    img: "",
    audio: "",
    options: [
      { text: "高い", img: "" },
      { text: "古い", img: "" },
      { text: "早い", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Kyoto adalah kota yang kuno / bersejarah.",
    trans_rom: "Kyouto wa furui machi desu.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 8 - Karakteristik Tempat dengan Kata Sifat-i] Kyoto terkenal sebagai kota tua bersejarah di Jepang. Kata sifat-i yang tepat untuk menerangkan kota tua/kuno adalah 古い (ふるい - furui). 高い (takai) berarti tinggi/mahal, sedangkan 早い (hayai) berarti cepat/pagi.",
    opt_detail: [
      { kana: "高い [ たかい ]", rom: "takai", arti: "tinggi / mahal", alasan: "Tidak lazim digunakan untuk menggambarkan ciri khas kota Kyoto." },
      { kana: "古い [ ふるい ]", rom: "furui", arti: "kuno / tua (benda/tempat)", alasan: "Tepat sekali. 京都は古い町です (Kyoto adalah kota kuno) adalah kalimat percontohan baku di Bab 8 MNN." },
      { kana: "早い [ はやい ]", rom: "hayai", arti: "cepat / dini", alasan: "Menerangkan kecepatan waktu, bukan kondisi kota bersejarah." }
    ],
    kunci_id: "古い",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(takai) tinggi", "(furui) kuno/tua", "(hayai) cepat"]
  },
  {
    no: 11,
    title: "図書館でよく日本のほんを。。。。。。",
    subTitle: "Toshokan de yoku Nihon no hon o ......",
    img: "",
    audio: "",
    options: [
      { text: "聞きます", img: "" },
      { text: "借ります", img: "" },
      { text: "歩きます", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Di perpustakaan saya sering meminjam buku bahasa Jepang.",
    trans_rom: "Toshokan de yoku Nihon no hon o karimasu.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 7 - Aktivitas di Perpustakaan (借ります)] Aktivitas meminjam buku di perpustakaan (図書館) dinyatakan dengan kata kerja 借ります (かります - karimasu). 聞きます (kikimasu) berarti mendengar/bertanya, sedangkan 歩きます (arukimasu) berarti berjalan kaki.",
    opt_detail: [
      { kana: "聞きます [ ききます ]", rom: "kikimasu", arti: "mendengar / bertanya", alasan: "Digunakan untuk mendengar musik (CDを聞きます), bukan buku." },
      { kana: "借ります [ かります ]", rom: "karimasu", arti: "meminjam", alasan: "Tepat sekali. 本を借ります (hon o karimasu) adalah frasa baku untuk meminjam buku." },
      { kana: "歩きます [ あるきます ]", rom: "arukimasu", arti: "berjalan kaki", alasan: "Merupakan kata kerja perpindahan gerak jalan, bukan tindakan terhadap buku." }
    ],
    kunci_id: "借ります",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(kikimasu) mendengar", "(karimasu) meminjam", "(arukimasu) berjalan"]
  },
  {
    no: 12,
    title: "これはおいわいのときにたべる 。。。。。。りょうりです。",
    subTitle: "Kore wa oiwai no toki ni taberu ...... ryouri desu.",
    img: "",
    audio: "",
    options: [
      { text: "特別な", img: "" },
      { text: "賑やかな", img: "" },
      { text: "親切な", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 1 : MOJIGOI",
    trans: "Ini adalah masakan istimewa yang dimakan saat perayaan.",
    trans_rom: "Kore wa oiwai no toki ni taberu tokubetsu na ryouri desu.",
    mnn: "Mojigoi",
    analisis: "[MNN Bab 8/A2 - Kata Sifat-na Menerangkan Benda] Makanan yang disajikan pada momen perayaan (おいわいのとき) disebut masakan istimewa/khusus: 特別な料理 (とくべつなりょうり - tokubetsu na ryouri). 賑やかな (ramai) menerangkan suasana tempat, sedangkan 親切な (ramah) menerangkan sifat orang.",
    opt_detail: [
      { kana: "特別な [ とくべつな ]", rom: "tokubetsu na", arti: "istimewa / spesial", alasan: "Tepat sekali. Menerangkan masakan istimewa khusus hari perayaan." },
      { kana: "賑やかな [ にぎやかな ]", rom: "nigiyaka na", arti: "ramai", alasan: "Menerangkan suasana kota atau tempat pesta (賑やかな町), bukan rasa/jenis masakan." },
      { kana: "親切な [ しんせつな ]", rom: "shinsetsu na", arti: "ramah / baik hati", alasan: "Menerangkan kepribadian orang (親切な人), bukan hidangan." }
    ],
    kunci_id: "特別な",
    salah: "Pilihan lain tidak cocok dengan konteks wacana/tata bahasa.",
    opt_note: ["(tokubetsu na) istimewa", "(nigiyaka na) ramai", "(shinsetsu na) ramah"]
  },

  // SESI 2: HYOUGEN (13-22)
  {
    no: 13,
    title: "A: はじめまして、はなです。\nB: はじめまして、マリアです。オーストラリアから。。。。。。",
    subTitle: "A: Hajimemashite, Hana desu.\nB: Hajimemashite, Maria desu. Oosutoraria kara ......",
    img: "assets/2_img_10.jpg",
    audio: "",
    options: [
      { text: "きました", img: "" },
      { text: "たべます", img: "" },
      { text: "のみます", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Salam kenal, saya Hana.\nB: Salam kenal, saya Maria. Saya datang dari Australia.",
    trans_rom: "A: Hajimemashite, Hana desu.\nB: Hajimemashite, Maria desu. Oosutoraria kara kimashita.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 1 - Perkenalan Diri (Asal Negara)] Ungkapan standar saat memperkenalkan asal daerah/negara adalah [Negara] + から 来ました (きました - kimashita = datang dari). Opsi たべます (makan) dan のみます (minum) tidak relevan dengan asal negara.",
    opt_detail: [
      { kana: "きました [ 来ました ]", rom: "kimashita", arti: "datang dari", alasan: "Tepat sekali. Ungkapan baku perkenalan asal negara: ~から 来ました." },
      { kana: "たべます [ 食べます ]", rom: "tabemasu", arti: "makan", alasan: "Tidak cocok disandingkan dengan partikel tempat asal から untuk perkenalan." },
      { kana: "のみます [ 飲みます ]", rom: "nomimasu", arti: "minum", alasan: "Tidak relevan dengan konteks perkenalan diri." }
    ],
    kunci_id: "きました",
    salah: "Pilihan lain tidak cocok dengan konteks percakapan.",
    opt_note: ["(kimashita) datang", "(tabemasu) makan", "(nomimasu) minum"]
  },
  {
    no: 14,
    title: "A: 何を食べているんですか。\nB: ラーメンを食べています。\nA: へえ、。。。。。。。。。。 ラーメンですね。\nB: からいものがすきなんですから。\nA: そうなんですか。",
    subTitle: "A: Nani o tabete irun desu ka.\nB: Raamen o tabete imasu.\nA: Hee, .......... raamen desu ne.\nB: Karai mono ga suki nan desu kara.\nA: Sou nan desu ka.",
    img: "assets/2_img_9.jpg",
    audio: "",
    options: [
      { text: "からそうの", img: "" },
      { text: "からそうに", img: "" },
      { text: "からそう です", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Sedang makan apa?\nB: Sedang makan ramen.\nA: Wah, ramennya tampak pedas ya.\nB: Karena saya memang suka makanan pedas.\nA: Oh begitu ya.",
    trans_rom: "A: Nani o tabete irun desu ka. B: Raamen o tabete imasu. A: Hee, kara sou desu ne.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 43 - Pola Perkiraan Berdasarkan Penglihatan (~そうです)] Kata sifat 辛い (からい / pedas) jika diubah ke bentuk perkiraan visual menjadi からそう (kelihatan/tampak pedas). Di akhir klausa sebelum ne digunakan からそう ですね.",
    opt_detail: [
      { kana: "からそうの", rom: "kara sou no", arti: "bentuk salah", alasan: "Tidak menggunakan partikel の sebelum akhiran kalimat ですね." },
      { kana: "からそうに", rom: "kara sou ni", arti: "secara tampak pedas", alasan: "Bentuk adverbia ~に digunakan untuk menerangkan kata kerja, bukan sebelum ですね." },
      { kana: "からそう です", rom: "kara sou desu", arti: "kelihatannya pedas", alasan: "Tepat sekali. Bentuk predikat perkiraan visual yang sopan diakhiri です." }
    ],
    kunci_id: "からそう です",
    salah: "Pilihan lain tidak cocok dengan tata bahasa predikat ~そうです.",
    opt_note: ["(kara sou no) salah pola", "(kara sou ni) bentuk adverbia", "(kara sou desu) kelihatannya pedas"]
  },
  {
    no: 15,
    title: "A: 旅行はどうでしたか。\nB: わがしをつくるところへいきました。じぶんでわがしが、。。。。。。。。。。うれしかったです。\nA: それはよかったですね。",
    subTitle: "A: Ryokou wa dou deshita ka.\nB: Wagashi o tsukuru tokoro e ikimashita. Jibun de wagashi ga .......... ureshikatta desu.\nA: Sore wa yokatta desu ne.",
    img: "",
    audio: "",
    options: [
      { text: "作れて", img: "" },
      { text: "作れる", img: "" },
      { text: "作れた", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Bagaimana wisatanya?\nB: Saya pergi ke tempat pembuatan kue tradisional Jepang. Saya senang karena bisa membuat wagashi sendiri.\nA: Bagus sekali kalau begitu ya.",
    trans_rom: "A: Ryokou wa dou deshita ka. B: Jibun de wagashi ga tsukurete ureshikatta desu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 39 - Alasan Emosi Menggunakan Bentuk ~te (~て うれしい)] Frasa perasaan senang (うれしかったです) memerlukan klausa alasan dalam bentuk ~te. Kata kerja bentuk potensial 'bisa membuat' 作れます (tsukuremasu) diubah ke bentuk ~te menjadi 作れて (tsukurete = karena bisa membuat).",
    opt_detail: [
      { kana: "作れて [ つくれて ]", rom: "tsukurete", arti: "karena bisa membuat", alasan: "Tepat sekali. Bentuk ~te dari potensial 作れます yang berfungsi sebagai klausa sebab perasaan (うれしかった)." },
      { kana: "作れる [ つくれる ]", rom: "tsukureru", arti: "bisa membuat (kamus)", alasan: "Bentuk kamus biasa tidak bisa langsung menyambung ke kata sifat perasaan ureshikatta tanpa partikel/penyambung." },
      { kana: "作れた [ つくれた ]", rom: "tsukureta", arti: "telah bisa membuat (lampau)", alasan: "Bentuk lampau kasual tidak menyambungkan alasan emosi secara langsung." }
    ],
    kunci_id: "作れて",
    salah: "Pilihan lain tidak cocok dengan kaidah penggabungan sebab perasaan ~te.",
    opt_note: ["(tsukurete) karena bisa buat", "(tsukureru) bisa buat", "(tsukureta) telah bisa buat"]
  },
  {
    no: 16,
    title: "A: きょう たんじょうびですね。\nB: はい。\nA: たんじょうびに なんか。。。。。。。。。。。。。\nB: ぼうしがほしいです。",
    subTitle: "A: Kyou tanjoubi desu ne. B: Hai. A: Tanjoubi ni nanka ............. B: Boushi ga hoshii desu.",
    img: "assets/2_img_8.jpg",
    audio: "",
    options: [
      { text: "ほしいですか?", img: "" },
      { text: "ほしですか?", img: "" },
      { text: "ほしくないですか?", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Hari ini ulang tahunmu ya.\nB: Iya benar.\nA: Di hari ulang tahunmu kamu ingin sesuatu apa?\nB: Saya ingin topi.",
    trans_rom: "A: Tanjoubi ni nanka hoshii desu ka? B: Boushi ga hoshii desu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 13 - Menanyakan Keinginan Benda (~が ほしいですか)] Menanyakan barang yang diinginkan lawan bicara menggunakan pola [Barang] が ほしいですか. Kata sifat ほしい tetap mempertahankan akhiran -i sebelum ですか.",
    opt_detail: [
      { kana: "ほしいですか?", rom: "hoshii desu ka", arti: "apakah kamu menginginkan?", alasan: "Tepat sekali. Bentuk pertanyaan sopan standar untuk menanyakan keinginan benda." },
      { kana: "ほしですか?", rom: "hoshi desu ka", arti: "salah ejaan", alasan: "Salah pembentukan kata sifat, huruf い (i) tidak boleh dihilangkan." },
      { kana: "ほしくないですか?", rom: "hoshikunai desu ka", arti: "tidakkah kamu menginginkan?", alasan: "Bentuk pertanyaan negatif bernada menyindir, tidak wajar diucapkan pada saat memberi selamat ulang tahun." }
    ],
    kunci_id: "ほしいですか?",
    salah: "Pilihan lain tidak cocok dengan tata bahasa dan nuansa kesopanan.",
    opt_note: ["(hoshii desu ka) apakah ingin?", "(hoshi desu ka) salah", "(hoshikunai desu ka) tidak inginkah?"]
  },
  {
    no: 17,
    title: "A: すみません。303のアリです。\nB: はい、どうしたんですか。\nA: 私のおふろのおゆが。。。。。。。。。。。。。。\nB: そうなんですか、このあと見に行きます。",
    subTitle: "A: Sumimasen. 303 no Ari desu. B: Hai, doushitan desu ka. A: Watashi no ofuro no oyu ga .............. B: Sou nan desu ka, kono ato mi ni ikimasu.",
    img: "",
    audio: "",
    options: [
      { text: "出てはいけません", img: "" },
      { text: "出なくなりました。", img: "" },
      { text: "出ないでください", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Permisi, saya Ali dari kamar 303.\nB: Iya, ada apa ya?\nA: Air panas di kamar mandi saya sudah tidak keluar lagi.\nB: Oh begitu ya, setelah ini saya akan pergi mengeceknya.",
    trans_rom: "A: Watashi no ofuro no oyu ga denaku narimashita. B: Kono ato mi ni ikimasu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 19/A2 - Perubahan Keadaan (~なくなりました)] Pola ~なくなりました menyatakan terjadinya perubahan kondisi dari yang tadinya keluar menjadi tidak keluar lagi (rusak). Opsi 出てはいけません adalah larangan, dan 出ないでください adalah permohonan larangan.",
    opt_detail: [
      { kana: "出てはいけません", rom: "dete wa ikemasen", arti: "tidak boleh keluar (larangan)", alasan: "Menyatakan larangan keras dari atasan, bukan laporan kerusakan fasilitas." },
      { kana: "出なくなりました。", rom: "denaku narimashita", arti: "menjadi tidak keluar lagi", alasan: "Tepat sekali. Mengungkapkan fakta kerusakan air panas yang mendadak mati/tidak mengalir lagi." },
      { kana: "出ないでください", rom: "denaide kudasai", arti: "tolong jangan keluar", alasan: "Permohonan meminta seseorang untuk tidak keluar, bukan laporan pipa air." }
    ],
    kunci_id: "出なくなりました。",
    salah: "Pilihan lain tidak cocok dengan konteks keluhan fasilitas apartemen.",
    opt_note: ["(dete wa ikemasen) tidak boleh", "(denaku narimashita) jadi mati/tidak keluar", "(denaide kudasai) tolong jangan"]
  },
  {
    no: 18,
    title: "A: コピーは できましたか。\nB: 。。。。。。。。。。。。。\nA: ああ、だいじょうぶです。",
    subTitle: "A: Kopii wa dekimashita ka. B: ............. A: Aa, daijoubu desu.",
    img: "",
    audio: "",
    options: [
      { text: "そうすると", img: "" },
      { text: "よかった", img: "" },
      { text: "みず飲みます", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Apakah fotokopinya sudah selesai?\nB: Syukurlah (sudah selesai).\nA: Ah, syukurlah kalau begitu tidak apa-apa.",
    trans_rom: "A: Kopii wa dekimashita ka. B: Yokatta. A: Aa, daijoubu desu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 12/Ungkapan Percakapan Kantor] Ungkapan よかった (yokatta) menyatakan rasa lega atau kabar gembira bahwa tugas fotokopi telah berhasil diselesaikan dengan baik.",
    opt_detail: [
      { kana: "そうすると", rom: "sou suruto", arti: "kalau begitu / lalu", alasan: "Kata penghubung antar kalimat kronologis, bukan respon jawaban pertanyaan." },
      { kana: "よかった", rom: "yokatta", arti: "syukurlah / baguslah", alasan: "Tepat sekali. Mengekspresikan kelegaan bahwa pekerjaan fotokopi telah berhasil dituntaskan." },
      { kana: "みず飲みます", rom: "mizu nomimasu", arti: "minum air", alasan: "Sama sekali tidak relevan dengan pertanyaan tugas fotokopi." }
    ],
    kunci_id: "よかった",
    salah: "Pilihan lain tidak menyambung dengan konteks dialog.",
    opt_note: ["(sou suruto) lalu", "(yokatta) syukurlah", "(mizu nomimasu) minum air"]
  },
  {
    no: 19,
    title: "A: びょうきはどうですか。\nB: まだ あたまがすこし痛いです。\nA: 。。。。。。。。。。。。。。。。。。。。\nB: ありがとうございます。",
    subTitle: "A: Byouki wa dou desu ka. B: Mada atama ga sukoshi itai desu. A: .................... B: Arigatou gozaimasu.",
    img: "",
    audio: "",
    options: [
      { text: "はやくよくなるようにしています", img: "" },
      { text: "よくねむくなります", img: "" },
      { text: "そっか", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Bagaimana sakitnya?\nB: Kepala saya masih sedikit sakit.\nA: Semoga lekas sembuh ya.\nB: Terima kasih banyak.",
    trans_rom: "A: Hayaku yoku naru you ni shite imasu (inotte imasu). B: Arigatou gozaimasu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 36/Ungkapan Empati Sakit] Menanggapi orang yang sedang sakit kepala dengan ucapan doa/harapan agar lekas membaik kondisinya (早くよくなりますように). Respon lawan bicara adalah mengucapkan terima kasih.",
    opt_detail: [
      { kana: "はやくよくなるようにしています", rom: "hayaku yoku naru you ni", arti: "semoga lekas membaik", alasan: "Tepat sekali. Ucapan simpati dan doa kesembuhan yang dijawab dengan arigatou gozaimasu." },
      { kana: "よくねむくなります", rom: "yoku nemuku narimasu", arti: "sering jadi mengantuk", alasan: "Bercerita tentang diri sendiri yang mengantuk, bukan kalimat empati terhadap orang sakit." },
      { kana: "そっか", rom: "sokka", arti: "oh gitu", alasan: "Terlalu datar/kasual dan tidak pantas direspon dengan 'Arigatou gozaimasu'." }
    ],
    kunci_id: "はやくよくなるようにしています",
    salah: "Pilihan lain tidak sesuai dengan etika empati kesopanan percakapan.",
    opt_note: ["(hayaku yoku naru...) lekas sembuh", "(nemuku narimasu) mengantuk", "(sokka) oh gitu"]
  },
  {
    no: 20,
    title: "A: しょうらいは なにをかんがえていますか。\nB: つうやくになりたいと思っています。休みのとき 日本人と 。。。。。。。ようにしています。\nA: それは いいですね。",
    subTitle: "A: Shourai wa nani o kangaete imasu ka. B: Tsuuyaku ni naritai to omotte imasu. Yasumi no toki Nihonjin to ....... you ni shite imasu. A: Sore wa ii desu ne.",
    img: "",
    audio: "",
    options: [
      { text: "はなす", img: "" },
      { text: "はなして", img: "" },
      { text: "はなさない", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "A: Apa rencana masa depanmu?\nB: Saya ingin menjadi penerjemah lisan. Pada hari libur saya mengusahakan untuk berbicara dengan orang Jepang.\nA: Wah, itu bagus sekali ya.",
    trans_rom: "A: Shourai wa nani o kangaete imasu ka. B: Yasumi no toki Nihonjin to hanasu you ni shite imasu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 36 - Pola Usaha Rutin (~ように しています)] Pola kata kerja bentuk kamus + ように しています menyatakan usaha membiasakan diri melakukan sesuatu secara rutin. Karena ingin lancar jadi penerjemah, dia berusaha berbicara (話す / はなす - hanasu).",
    opt_detail: [
      { kana: "はなす [ 話す ]", rom: "hanasu", arti: "berbicara (bentuk kamus)", alasan: "Tepat sekali. Bentuk kamus kata kerja golongan 1 話します yang berpasangan dengan pola ~ように しています." },
      { kana: "はなして [ 話して ]", rom: "hanashite", arti: "berbicaralah (~te)", alasan: "Bentuk ~te tidak dapat menempel langsung di depan ように しています." },
      { kana: "はなさない [ 話さない ]", rom: "hanasanai", arti: "tidak berbicara (negatif)", alasan: "Bertolak belakang dengan cita-cita menjadi penerjemah yang harus rajin latihan bicara." }
    ],
    kunci_id: "はなす",
    salah: "Pilihan lain salah secara rumus tata bahasa atau kontradiktif.",
    opt_note: ["(hanasu) bicara (kamus)", "(hanashite) bicara (~te)", "(hanasanai) tidak bicara"]
  },
  {
    no: 21,
    title: "きょうは つかれたから、もう ねたいです。",
    subTitle: "Kyou wa tsukareta kara, mou netai desu.",
    img: "",
    audio: "",
    options: [
      { text: "寝たいです", img: "" },
      { text: "買いたい", img: "" },
      { text: "見たい", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "Karena hari ini lelah, saya sudah ingin tidur.",
    trans_rom: "Kyou wa tsukareta kara, mou netai desu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 13/Kanji - Keinginan Melakukan Aktivitas (~たい)] Kata kerja 'tidur' adalah 寝ます (ねます - nemasu). Bentuk keinginannya adalah 寝たい (ねたい - netai = ingin tidur). 買いたい berarti ingin membeli, dan 見たい berarti ingin menonton.",
    opt_detail: [
      { kana: "寝たいです [ ねたいです ]", rom: "netai desu", arti: "ingin tidur", alasan: "Tepat sekali. Kanji 寝 (tidur) sesuai dengan pelafalan hiragana ねたい." },
      { kana: "買いたい [ かいたい ]", rom: "kaitai", arti: "ingin membeli", alasan: "Kanji 買 (membeli), tidak mewakili kata tidur." },
      { kana: "見たい [ みたい ]", rom: "mitai", arti: "ingin melihat / menonton", alasan: "Kanji 見 (melihat), tidak mewakili kata tidur." }
    ],
    kunci_id: "寝たいです",
    salah: "Pilihan kanji lain tidak sesuai dengan kata ねたい.",
    opt_note: ["(netai desu) ingin tidur", "(kaitai) ingin beli", "(mitai) ingin lihat"]
  },
  {
    no: 22,
    title: "あの方は どなたですか。わたしの。。。。。です。",
    subTitle: "Ano kata wa donata desu ka. Watashi no ..... desu.",
    img: "",
    audio: "",
    options: [
      { text: "せんせい", img: "" },
      { text: "いぬ", img: "" },
      { text: "がくせい", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 2 : HYOUGEN",
    trans: "Beliau itu siapa? Beliau adalah guru saya.",
    trans_rom: "Ano kata wa donata desu ka. Watashi no sensei desu.",
    mnn: "Hyougen",
    analisis: "[MNN Bab 1 - Tingkat Kesopanan Keigo (あの方・どなた)] Kata あの方 (ano kata) dan どなた (donata) adalah bentuk sangat sopan (sonkeigo) untuk merujuk orang yang dihormati. Sosok yang dihormati dalam konteks pembelajaran adalah guru (せんせい - sensei). いぬ adalah binatang anjing, dan がくせい adalah murid.",
    opt_detail: [
      { kana: "せんせい [ 先生 ]", rom: "sensei", arti: "guru / pengajar", alasan: "Tepat sekali. Sosok terhormat yang selaras dengan pertanyaan sopan あの方・どなた." },
      { kana: "いぬ [ 犬 ]", rom: "inu", arti: "anjing", alasan: "Bukan manusia, tidak pantas menggunakan kata tanya sopan manusia どなた." },
      { kana: "がくせい [ 学生 ]", rom: "gakusei", arti: "siswa / murid", alasan: "Kurang lazim dipasangkan dengan sapaan hormat あの方 bila berbicara tentang murid sendiri." }
    ],
    kunci_id: "せんせい",
    salah: "Pilihan lain tidak selaras dengan tingkat kesopanan bahasa.",
    opt_note: ["(sensei) guru", "(inu) anjing", "(gakusei) murid"]
  }
];

console.log('Total enriched items so far:', saifu_enriched.length);
fs.writeFileSync('tools/saifu_part1.json', JSON.stringify(saifu_enriched, null, 2), 'utf8');
