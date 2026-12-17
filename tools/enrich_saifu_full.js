const fs = require('fs');

// Data standar komprehensif untuk SAIFU 2612 Sesi 3 & Sesi 4
const part2 = [
  // SESI 3: CHOUKAI (23-33)
  {
    no: 23,
    title: "Percakapan: Barang apa yang harus dibawa?",
    subTitle: "Nani o motte ikimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "椅子", img: "" },
      { text: "皿", img: "" },
      { text: "机", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Dalam percakapan, pembicara menginstruksikan untuk membawa kursi (椅子 / いす).",
    trans_rom: "Isu o motte itte kudasai.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Pemahaman Tugas & Benda] Percakapan membahas perlengkapan yang diminta untuk dipindahkan/dibawa. Instruksi jelas menyebutkan kata 椅子 (いす - isu = kursi). 皿 (さら) adalah piring, dan 机 (つくえ) adalah meja.",
    opt_detail: [
      { kana: "椅子 [ いす ]", rom: "isu", arti: "kursi", alasan: "Tepat sekali. Barang yang diminta dalam audio percakapan adalah kursi." },
      { kana: "皿 [ さら ]", rom: "sara", arti: "piring", alasan: "皿 berarti piring makan, bukan benda yang diinstruksikan untuk dibawa." },
      { kana: "机 [ つくえ ]", rom: "tsukue", arti: "meja kerja", alasan: "机 berarti meja, bukan barang yang diminta oleh pembicara." }
    ],
    kunci_id: "椅子",
    salah: "Pilihan lain tidak sesuai dengan rekaman percakapan choukai.",
    opt_note: ["(isu) kursi", "(sara) piring", "(tsukue) meja"]
  },
  {
    no: 24,
    title: "Berapa banyak kursi (椅子) yang disuruh bawa?",
    subTitle: "Isu wa ikutsu motte ikimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "6 みつ", img: "" },
      { text: "5 みつ", img: "" },
      { text: "4 みつ", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Jumlah kursi yang diminta untuk dibawa adalah 6 buah (むっつ / 6つ).",
    trans_rom: "Muttsu motte ikimasu.",
    mnn: "Choukai",
    analisis: "[MNN Bab 11 - Kata Bantu Bilangan Universal (ひとつ・ふたつ...)] Pembicara menegaskan kebutuhan jumlah kursi sebanyak 6 buah (むっつ / 6つ). Pilihan menyebutkan angka 6 (むっつ).",
    opt_detail: [
      { kana: "6 みつ [ むっつ ]", rom: "muttsu", arti: "6 buah", alasan: "Tepat sekali. Jumlah kursi yang dipastikan dalam dialog adalah 6 buah." },
      { kana: "5 みつ [ いつつ ]", rom: "itsutsu", arti: "5 buah", alasan: "Salah hitungan kuantitas." },
      { kana: "4 みつ [ よっつ ]", rom: "yottsu", arti: "4 buah", alasan: "Salah hitungan kuantitas." }
    ],
    kunci_id: "6 みつ",
    salah: "Pilihan lain tidak cocok dengan angka jumlah yang disebutkan pada percakapan.",
    opt_note: ["(muttsu) 6 buah", "(itsutsu) 5 buah", "(yottsu) 4 buah"]
  },
  {
    no: 25,
    title: "Di dapur kamu diminta bantu apa? (野菜 を きって ください)",
    subTitle: "Daidokoro de nani o tetsudaimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "Memotong sayuran  / 野菜を切る", img: "" },
      { text: "Memotong daging", img: "" },
      { text: "Memotong buah", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Instruksi dapur: 'Tolong potong sayurannya' (野菜を切ってください).",
    trans_rom: "Yasai o kitte kudasai.",
    mnn: "Choukai",
    analisis: "[MNN Bab 14 - Instruksi Memasak (きります)] Kalimat instruksi jelas berbunyi 野菜を切ってください (yasai o kitte kudasai) yang berarti tolong potong sayur-sayuran. Daging adalah 肉 (niku) dan buah adalah 果物 (kudamono).",
    opt_detail: [
      { kana: "Memotong sayuran / 野菜を切る", rom: "yasai o kiru", arti: "memotong sayur", alasan: "Tepat sekali. Sesuai perkataan 野菜 (yasai = sayuran) dan 切る (kiru = memotong)." },
      { kana: "Memotong daging", rom: "niku o kiru", arti: "memotong daging", alasan: "Daging disebut 肉 (niku), bukan yang diperintahkan dalam dialog." },
      { kana: "Memotong buah", rom: "kudamono o kiru", arti: "memotong buah", alasan: "Buah disebut 果物 (kudamono), bukan yasai." }
    ],
    kunci_id: "Memotong sayuran  / 野菜を切る",
    salah: "Pilihan lain salah bahan masakan.",
    opt_note: ["(yasai o kiru) potong sayur", "(niku) daging", "(kudamono) buah"]
  },
  {
    no: 26,
    title: "Seseorang bertanya ke petugas transportasi paling praktis menuju Tokyo.",
    subTitle: "Toukyou made nani de iku no ga benri desu ka.",
    img: "",
    audio: "",
    options: [
      { text: "くるま。車", img: "" },
      { text: "自転車。。じてんしゃ", img: "" },
      { text: "地下鉄 。ちかてつ", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Petugas menyarankan menggunakan kereta bawah tanah (地下鉄 / ちかてつ) karena paling cepat dan bebas macet.",
    trans_rom: "Chikatetsu ga ichiban benri desu.",
    mnn: "Choukai",
    analisis: "[MNN Bab 10/12 - Moda Transportasi Praktis (地下鉄)] Dalam tanya jawab arah perjalanan di kota besar Tokyo, petugas stasiun merekomendasikan subway / kereta bawah tanah (地下鉄 / ちかてつ - chikatetsu). 車 (mobil) rawan macet dan 自転車 (sepeda) terlalu jauh.",
    opt_detail: [
      { kana: "くるま。車 [ くるま ]", rom: "kuruma", arti: "mobil", alasan: "Mobil bukan rekomendasi tercepat karena lalu lintas kota Tokyo padat." },
      { kana: "自転車。。じてんしゃ", rom: "jitensha", arti: "sepeda", alasan: "Sepeda tidak memungkinkan untuk jarak jauh antarkota/wilayah Tokyo." },
      { kana: "地下鉄 。ちかてつ [ 地下鉄 ]", rom: "chikatetsu", arti: "kereta bawah tanah (subway)", alasan: "Tepat sekali. Sesuai rekomendasi petugas yang menyebutkan chikatetsu." }
    ],
    kunci_id: "地下鉄 。ちかてつ",
    salah: "Pilihan lain bukan saran moda yang disampaikan petugas.",
    opt_note: ["(kuruma) mobil", "(jitensha) sepeda", "(chikatetsu) subway"]
  },
  {
    no: 27,
    title: "Bagaimana cara dia belajar bahasa Korea?",
    subTitle: "Kankokugo wa douyatte benkyou shite imasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "Nonton TV   / テレビを見る", img: "" },
      { text: "Membaca buku / 本を読む", img: "" },
      { text: "Ngbrol", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Dia belajar bahasa Korea dengan cara menonton acara televisi (テレビを見る).",
    trans_rom: "Terebi o mite benkyou shimasu.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Cara Belajar Bahasa Asing] Pembicara menceritakan metodenya menguasai bahasa Korea secara mandiri, yaitu dengan sering menonton siaran televisi dan drama (テレビを見ます / テレビを見る).",
    opt_detail: [
      { kana: "Nonton TV / テレビを見る", rom: "terebi o miru", arti: "menonton TV", alasan: "Tepat sekali. Pembicara menegaskan metode utamanya adalah menonton televisi." },
      { kana: "Membaca buku / 本を読む", rom: "hon o yomu", arti: "membaca buku", alasan: "Bukan metode yang disebutkan dalam isi dialog." },
      { kana: "Ngobrol", rom: "kaiwa", arti: "mengobrol", alasan: "Tidak dinyatakan sebagai cara belajar yang dijalaninya." }
    ],
    kunci_id: "Nonton TV   / テレビを見る",
    salah: "Pilihan lain tidak sesuai pengakuan pembicara dalam audio.",
    opt_note: ["(terebi o miru) nonton tv", "(hon o yomu) baca buku", "(kaiwa) ngobrol"]
  },
  {
    no: 28,
    title: "Percakapan: Minta dikirim barang pada hari dan waktu apa?",
    subTitle: "Itsu todokete moraimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "土曜の夜 。どよう の よる", img: "" },
      { text: "土曜の午後。どよう の ごご", img: "" },
      { text: "日曜日の夜。にちようび  の よる", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Pembeli meminta kurir mengantarkan paket barang pada Sabtu malam (土曜日の夜 / どようびのよる).",
    trans_rom: "Doyoubi no yoru ni onegai shimasu.",
    mnn: "Choukai",
    analisis: "[MNN Bab 4/A2 - Jadwal Pengiriman Paket (配達日時)] Pembeli menyatakan hanya berada di rumah pada akhir pekan saat malam hari, sehingga memesan jadwal pengiriman pada Sabtu malam (土曜の夜 - doyou no yoru).",
    opt_detail: [
      { kana: "土曜の夜 [ どようのよる ]", rom: "doyou no yoru", arti: "Sabtu malam", alasan: "Tepat sekali. Waktu spesifik yang disepakati untuk menerima kiriman barang." },
      { kana: "土曜の午後 [ どようのごご ]", rom: "doyou no gogo", arti: "Sabtu siang/sore", alasan: "Pembicara mengonfirmasi belum berada di rumah saat sore hari." },
      { kana: "日曜日の夜 [ にちようびのよる ]", rom: "nichiyoubi no yoru", arti: "Minggu malam", alasan: "Bukan hari Minggu yang diminta pelanggan." }
    ],
    kunci_id: "土曜の夜 。どよう の よる",
    salah: "Pilihan hari/waktu lain tidak sesuai dengan kesepakatan pembeli.",
    opt_note: ["(doyou no yoru) sabtu malam", "(doyou no gogo) sabtu sore", "(nichiyoubi no yoru) minggu malam"]
  },
  {
    no: 29,
    title: "Obrolan: Vas keramik kuno tersebut digunakan untuk apa?",
    subTitle: "Kono tsubo wa nani ni tsukaimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "Buat osake", img: "" },
      { text: "Buat vas bunga", img: "" },
      { text: "Buat halaman", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Vas keramik tersebut digunakan sebagai vas bunga pajangan (花瓶 / かびん).",
    trans_rom: "Hana o kazaru tame ni tsukaimasu.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Fungsi Benda Kesenian Tradisional] Penjelasan dalam dialog mengklarifikasi bahwa wadah keramik antik tersebut difungsikan sebagai wadah merangkai bunga hias (vas bunga / 花瓶 - kabin).",
    opt_detail: [
      { kana: "Buat osake", rom: "osake", arti: "wadah minuman sake", alasan: "Bukan wadah sake (tokkuri), melainkan vas bunga." },
      { kana: "Buat vas bunga", rom: "kabin", arti: "wadah merangkai bunga", alasan: "Tepat sekali. Difungsikan sebagai vas hiasan bunga." },
      { kana: "Buat halaman", rom: "niwa", arti: "hiasan kebun", alasan: "Tidak diletakkan di halaman luar." }
    ],
    kunci_id: "Buat vas bunga",
    salah: "Pilihan fungsi lain tidak sesuai penjelasan benda antik.",
    opt_note: ["(osake) minuman keras", "(kabin) vas bunga", "(niwa) halaman"]
  },
  {
    no: 30,
    title: "Obrolan: Vas bunga tersebut berasal / dibuat pada abad ke berapa?",
    subTitle: "Nan-seiki no mono desu ka.",
    img: "",
    audio: "",
    options: [
      { text: "16", img: "" },
      { text: "15", img: "" },
      { text: "17", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Vas tersebut merupakan peninggalan bersejarah dari abad ke-16 (16世紀 / じゅうろくせいき).",
    trans_rom: "Juu-roku seiki no mono desu.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Angka dan Abad Sejarah (~世紀)] Pemandu museum menerangkan bahwa vas tersebut diperkirakan berasal dari abad ke-16 (16世紀 / じゅうろくせいき - juu-roku seiki).",
    opt_detail: [
      { kana: "16", rom: "juuroku", arti: "abad ke-16", alasan: "Tepat sekali. Angka abad yang disebutkan oleh pembicara dalam rekaman." },
      { kana: "15", rom: "juugo", arti: "abad ke-15", alasan: "Salah informasi abad." },
      { kana: "17", rom: "juunana", arti: "abad ke-17", alasan: "Salah informasi abad." }
    ],
    kunci_id: "16",
    salah: "Pilihan abad lain tidak cocok dengan rekaman audio.",
    opt_note: ["(16) abad 16", "(15) abad 15", "(17) abad 17"]
  },
  {
    no: 31,
    title: "Toko tersebut menjual apa?",
    subTitle: "Nani o utte imasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "Sepatu", img: "" },
      { text: "Celana", img: "" },
      { text: "Coat", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Barang yang sedang dijual dan dipromosikan di toko tersebut adalah mantel / coat (コート).",
    trans_rom: "Kooto o utte imasu.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Informasi Belanja Pakaian Musim Dingin] Percakapan di toko busana membicarakan diskon dan penjualan mantel hangat luar: coat / コート (kooto). Sepatu = 靴 (くつ), Celana = ズボン (zubon).",
    opt_detail: [
      { kana: "Sepatu", rom: "kutsu", arti: "sepatu", alasan: "Toko tidak sedang mempromosikan sepatu." },
      { kana: "Celana", rom: "zubon", arti: "celana panjang", alasan: "Bukan jenis pakaian yang sedang didiskusikan." },
      { kana: "Coat", rom: "kooto", arti: "mantel / jaket tebal", alasan: "Tepat sekali. Produk pakaian yang dipromosikan adalah coat (コート)." }
    ],
    kunci_id: "Coat",
    salah: "Pilihan jenis barang lain tidak sesuai dengan audio.",
    opt_note: ["(kutsu) sepatu", "(zubon) celana", "(kooto) mantel"]
  },
  {
    no: 32,
    title: "Kereta tiba sampai jam berapa?",
    subTitle: "Nan-ji ni tsukimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "7.15", img: "" },
      { text: "7.25", img: "" },
      { text: "7.30", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Waktu kedatangan yang diinformasikan adalah pukul 7.30 (7時半 / しちじはん).",
    trans_rom: "Shichi-ji sanjuppun (shichi-ji han) ni tsukimasu.",
    mnn: "Choukai",
    analisis: "[MNN Bab 4 - Keterangan Waktu Menit (30分 / 半)] Pengumuman stasiun mengonfirmasi bahwa jadwal kedatangan kereta adalah pukul 7 lebih 30 menit (7時30分 / 7時半 - shichi-ji sanjuppun / shichi-ji han).",
    opt_detail: [
      { kana: "7.15", rom: "shichi-ji juugo-fun", arti: "pukul 7 lewat 15", alasan: "Bukan menit kedatangan yang diumumkan." },
      { kana: "7.25", rom: "shichi-ji nijuugo-fun", arti: "pukul 7 lewat 25", alasan: "Bukan menit kedatangan yang diumumkan." },
      { kana: "7.30", rom: "shichi-ji han", arti: "pukul 7 lewat 30 (setengah 8)", alasan: "Tepat sekali. Sesuai waktu yang disebutkan dalam audio pengumuman." }
    ],
    kunci_id: "7.30",
    salah: "Pilihan waktu lain tidak sesuai pengumuman.",
    opt_note: ["(7.15) 7:15", "(7.25) 7:25", "(7.30) 7:30"]
  },
  {
    no: 33,
    title: "Pelanggan membayar tagihan belanja menggunakan apa?",
    subTitle: "Nani de haraimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "Okane", img: "" },
      { text: "Okane dan poincard", img: "" },
      { text: "Poincard", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 3 : CHOUKAI",
    trans: "Pelanggan memilih untuk melunasi seluruh pembayaran menggunakan kartu poin (ポイントカード / poincard).",
    trans_rom: "Pointo kaado de haraimasu.",
    mnn: "Choukai",
    analisis: "[JFT Choukai - Transaksi Kasir (ポイントカード支払い)] Kasir menawarkan opsi pembayaran poin. Pelanggan mengecek saldo poinnya mencukupi dan memutuskan membayar menggunakan kartu poin saja tanpa uang tunai tambahan.",
    opt_detail: [
      { kana: "Okane", rom: "okane", arti: "uang tunai (cash)", alasan: "Pelanggan tidak membayar dengan uang tunai." },
      { kana: "Okane dan poincard", rom: "okane to pointo kaado", arti: "gabungan uang dan poin", alasan: "Poin belanja mencukupi seluruh total, sehingga tidak perlu kombinasi uang tunai." },
      { kana: "Poincard", rom: "pointo kaado", arti: "kartu poin", alasan: "Tepat sekali. Pembayaran dituntaskan penuh dengan memotong saldo poin." }
    ],
    kunci_id: "Poincard",
    salah: "Pilihan metode bayar lain tidak sesuai kesepakatan di kasir.",
    opt_note: ["(okane) uang tunai", "(kombinasi) uang & poin", "(pointo kaado) kartu poin"]
  },

  // SESI 4: DOKKAI (34-48)
  {
    no: 34,
    title: "肉が入っているのはどれですか？",
    subTitle: "Niku ga haitte iru no wa dore desu ka.",
    img: "assets/4_img_49.jpg",
    audio: "",
    options: [
      { text: "ハンバーガー", img: "" },
      { text: "ランチセット", img: "" },
      { text: "海鮮ちらし", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Menu yang berisi daging adalah hamburger (ハンバーガー).",
    trans_rom: "Niku ga haitte iru no wa hanbaagaa desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Membaca Menu Restoran] Dari daftar menu pada selebaran, hidangan berbahan dasar olahan daging (肉) adalah burger daging sapi/ayam: ハンバーガー (hanbaagaa). 海鮮ちらし adalah hidangan aneka seafood laut.",
    opt_detail: [
      { kana: "ハンバーガー", rom: "hanbaagaa", arti: "hamburger", alasan: "Tepat sekali. Tertera jelas memiliki komposisi daging (牛肉/肉)." },
      { kana: "ランチセット", rom: "ranchi setto", arti: "paket makan siang umum", alasan: "Merupakan kategori set umum, bukan menu spesifik olahan daging." },
      { kana: "海鮮ちらし [ かいせんちらし ]", rom: "kaisen chirashi", arti: "nasi tabur seafood mentah", alasan: "Bahan utamanya adalah aneka ikan dan sari laut (海鮮), bukan daging hewani darat (肉)." }
    ],
    kunci_id: "ハンバーガー",
    salah: "Pilihan menu lain tidak tepat komposisi bahannya.",
    opt_note: ["(hanbaagaa) hamburger", "(ranchi setto) paket makan siang", "(kaisen) seafood"]
  },
  {
    no: 35,
    title: "買うとき、何が無料ですか？",
    subTitle: "Kau toki, nani ga muryou desu ka.",
    img: "assets/4_img_49.jpg",
    audio: "",
    options: [
      { text: "クーポン", img: "" },
      { text: "のみもの", img: "" },
      { text: "たまご", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Saat membeli menu tersebut, yang diberikan secara gratis adalah minuman (のみもの).",
    trans_rom: "Kau toki, nomimono ga muryou desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Promosi Layanan Gratis (無料)] Pada catatan promosi tertulis bahwa pembeli berhak mendapatkan layanan minuman gratis (お飲み物無料 / のみもの むりょう).",
    opt_detail: [
      { kana: "クーポン", rom: "kuupon", arti: "kupon", alasan: "Kupon adalah voucher syaratnya, bukan produk yang didapatkan gratis." },
      { kana: "のみもの [ 飲み物 ]", rom: "nomimono", arti: "minuman", alasan: "Tepat sekali. Tertera jelas pada keterangan bonus gratis (無料: お飲み物)." },
      { kana: "たまご [ 卵 ]", rom: "tamago", arti: "telur", alasan: "Telur dikenakan biaya tambahan bila ingin menambah topping." }
    ],
    kunci_id: "のみもの",
    salah: "Pilihan barang lain tidak dinyatakan gratis pada selebaran.",
    opt_note: ["(kuupon) kupon", "(nomimono) minuman", "(tamago) telur"]
  },
  {
    no: 36,
    title: "「なすの」に乗ると、待つ所は何番線ですか？",
    subTitle: "'Nasuno' ni noru to, matsu tokoro wa nan-bansen desu ka.",
    img: "assets/4_img_48.jpg",
    audio: "",
    options: [
      { text: "7", img: "" },
      { text: "8", img: "" },
      { text: "6", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Jika naik shinkansen 'Nasuno', peron tempat menunggu adalah jalur nomor 7 (7番線).",
    trans_rom: "'Nasuno' wa 7-bansen desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Papan Informasi Kereta (何番線)] Pada baris jadwal kereta Shinkansen 'Nasuno' (なすの), kolom peron/jalur keberangkatan (番線) menunjukkan angka 7 (7番線 - nana-bansen).",
    opt_detail: [
      { kana: "7", rom: "nana", arti: "jalur nomor 7", alasan: "Tepat sekali. Angka peron yang tertera sejajar di baris nama kereta Nasuno." },
      { kana: "8", rom: "hachi", arti: "jalur nomor 8", alasan: "Jalur untuk jadwal kereta jurusan lain." },
      { kana: "6", rom: "roku", arti: "jalur nomor 6", alasan: "Salah baris informasi jalur." }
    ],
    kunci_id: "7",
    salah: "Pilihan nomor peron lain tidak cocok dengan tabel jadwal.",
    opt_note: ["(7) jalur 7", "(8) jalur 8", "(6) jalur 6"]
  },
  {
    no: 37,
    title: "Di mana bisa transit / ganti kereta? (Pilihlah kanji yang tepat)",
    subTitle: "Doko de norikae dekimasu ka.",
    img: "assets/4_img_47.jpg",
    audio: "",
    options: [
      { text: "乗り換える", img: "" },
      { text: "飲み無", img: "" },
      { text: "考える", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Kanji untuk transit / pindah berganti kereta adalah 乗り換える (のりかえる).",
    trans_rom: "Norikaeru",
    mnn: "Dokkai",
    analisis: "[MNN Bab 16/Kanji Transportasi - Transit (乗り換える)] Kata kerja khusus untuk berpindah dari satu kereta/bus ke moda transportasi lainnya adalah 乗り換えます / 乗り換える (norikaeru). 考える (kangaeru) berarti berpikir.",
    opt_detail: [
      { kana: "乗り換える [ のりかえる ]", rom: "norikaeru", arti: "transit / pindah kendaraan", alasan: "Tepat sekali. Istilah baku peron dan stasiun untuk berganti kereta (transfer/transit)." },
      { kana: "飲み無", rom: "nomimu", arti: "bukan kata baku", alasan: "Bukan gabungan kanji yang memiliki arti logis." },
      { kana: "考える [ かんがえる ]", rom: "kangaeru", arti: "memikirkan", alasan: "Berarti proses berpikir, tidak berhubungan dengan sistem kereta." }
    ],
    kunci_id: "乗り換える",
    salah: "Pilihan kanji lain salah makna.",
    opt_note: ["(norikaeru) transit/ganti kereta", "(nomimu) bukan baku", "(kangaeru) berpikir"]
  },
  {
    no: 38,
    title: "Pemberitahuan email: Apa yang akan dilakukan oleh Yamada-san?",
    subTitle: "Yamada-san wa nani o shimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "やまださんからでんわがある", img: "" },
      { text: "Membaca buku di perpustakaan", img: "" },
      { text: "Menulis surat balasan", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Yang akan dilakukan oleh Yamada-san adalah menelepon balik (やまださんから電話がある).",
    trans_rom: "Yamada-san kara denwa ga arimasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Membaca Pesan Memo / Email Kantor] Dalam teks memo email tertulis bahwa Yamada-san yang akan menghubungi kembali lewat telepon nanti (後で山田さんからお電話があります).",
    opt_detail: [
      { kana: "やまださんからでんわがある", rom: "Yamada-san kara denwa ga aru", arti: "akan ada telepon dari Yamada-san", alasan: "Tepat sekali. Sesuai pernyataan isi memo pemberitahuan email." },
      { kana: "Membaca buku di perpustakaan", rom: "-", arti: "membaca buku", alasan: "Bukan tindakan yang tertera pada pesan kantor." },
      { kana: "Menulis surat balasan", rom: "-", arti: "menulis surat", alasan: "Tidak dinyatakan dalam memo." }
    ],
    kunci_id: "やまださんからでんわがある",
    salah: "Pilihan lain tidak sesuai dengan arahan tindakan pada email.",
    opt_note: ["(denwa ga aru) ada telepon", "(membaca) pengecoh", "(menulis) pengecoh"]
  },
  {
    no: 39,
    title: "Di mana kegiatan tersebut dilaksanakan?",
    subTitle: "Doko de shimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "公園", img: "" },
      { text: "うち", img: "" },
      { text: "学校", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Kegiatan tersebut diadakan di rumah (うち / 家).",
    trans_rom: "Uchi de shimasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Menemukan Lokasi Tempat (場所)] Lokasi penyelenggaraan yang disebutkan dalam teks adalah di kediaman / rumah sendiri (うち - uchi). 公園 adalah taman dan 学校 adalah sekolah.",
    opt_detail: [
      { kana: "公園 [ こうえん ]", rom: "kouen", arti: "taman umum", alasan: "Bukan tempat yang ditentukan pada teks." },
      { kana: "うち [ 家 ]", rom: "uchi", arti: "rumah sendiri", alasan: "Tepat sekali. Lokasi yang dicantumkan secara jelas pada teks undangan." },
      { kana: "学校 [ がっこう ]", rom: "gakkou", arti: "sekolah", alasan: "Tidak diadakan di gedung sekolah." }
    ],
    kunci_id: "うち",
    salah: "Pilihan tempat lain tidak sesuai teks bacaan.",
    opt_note: ["(kouen) taman", "(uchi) rumah", "(gakkou) sekolah"]
  },
  {
    no: 40,
    title: "Tentang rapat: Di mana rapat diadakan?",
    subTitle: "Kaigi wa doko de okonawaremasu ka.",
    img: "assets/4_img_42.jpg",
    audio: "",
    options: [
      { text: "会議室. かいぎしつ （ ２)", img: "" },
      { text: "かいぎしつ ( 1 )", img: "" },
      { text: "じむしょ", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Rapat diadakan di Ruang Rapat 2 (会議室 2 / かいぎしつ 2).",
    trans_rom: "Kaigishitsu ni (2) de okonawaremasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Informasi Ruangan Rapat (会議室)] Memo agenda rapat kantor mengumumkan lokasi rapat bertempat di Ruang Rapat 2 (会議室 2 / かいぎしつ 2). じむしょ adalah kantor kantor operasional biasa.",
    opt_detail: [
      { kana: "会議室（2） [ かいぎしつ 2 ]", rom: "kaigishitsu ni", arti: "ruang rapat 2", alasan: "Tepat sekali. Lokasi ruangan yang dicantumkan pada memo rapat." },
      { kana: "かいぎしつ ( 1 )", rom: "kaigishitsu ichi", arti: "ruang rapat 1", alasan: "Bukan ruangan yang tertera pada pengumuman." },
      { kana: "じむしょ [ 事務所 ]", rom: "jimusho", arti: "ruang kantor umum", alasan: "Salah tempat pertemuan." }
    ],
    kunci_id: "会議室. かいぎしつ （ ２)",
    salah: "Pilihan ruangan lain tidak sesuai dengan pengumuman kantor.",
    opt_note: ["(kaigishitsu 2) ruang rapat 2", "(kaigishitsu 1) ruang rapat 1", "(jimusho) kantor"]
  },
  {
    no: 41,
    title: "Rapat diubah dari tanggal 21 menjadi tanggal berapa?",
    subTitle: "Kaigi wa 21-nichi kara nan-nichi ni henkou saremashita ka.",
    img: "",
    audio: "",
    options: [
      { text: "7月2日", img: "" },
      { text: "7月9日", img: "" },
      { text: "7月22日", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Jadwal rapat diundur / diubah dari tanggal 21 Juli menjadi tanggal 22 Juli (7月22日).",
    trans_rom: "7-gatsu 22-nichi ni henkou saremashita.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Perubahan Tanggal Pertemuan (日付の変更)] Pengumuman revisi jadwal menyatakan bahwa rapat yang semula tanggal 21 diubah maju/geser menjadi tanggal 22 Juli (7月22日 - shichi-gatsu nijuuni-nichi).",
    opt_detail: [
      { kana: "7月2日", rom: "shichi-gatsu futsuka", arti: "2 Juli", alasan: "Bukan tanggal perubahan yang dimaksud." },
      { kana: "7月9日", rom: "shichi-gatsu kokonoka", arti: "9 Juli", alasan: "Salah pembacaan tanggal." },
      { kana: "7月22日", rom: "shichi-gatsu nijuuni-nichi", arti: "22 Juli", alasan: "Tepat sekali. Tanggal pengganti resmi yang disepakati." }
    ],
    kunci_id: "7月22日",
    salah: "Pilihan tanggal lain salah membaca kalender memo.",
    opt_note: ["(7/2) 2 juli", "(7/9) 9 juli", "(7/22) 22 juli"]
  },
  {
    no: 42,
    title: "Pada tanggal 31 Desember, toko buka sampai jam berapa?",
    subTitle: "12-gatsu 31-nichi wa nan-ji made desu ka.",
    img: "assets/4_img_41.jpg",
    audio: "",
    options: [
      { text: "08.00", img: "" },
      { text: "19.00", img: "" },
      { text: "21.00", img: "" }
    ],
    answer: 2,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Pada tanggal 31 Desember (malam tahun baru), jam operasional buka sampai pukul 21.00.",
    trans_rom: "12-gatsu 31-nichi wa 21-ji made desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Jam Operasional Libur Akhir Tahun (営業時間)] Pada tabel jam operasional akhir tahun, baris tanggal 31 Desember mencantumkan jam tutup hingga pukul 21.00 (9 malam).",
    opt_detail: [
      { kana: "08.00", rom: "hachi-ji", arti: "jam 8 pagi", alasan: "Jam buka pagi, bukan jam tutup akhir." },
      { kana: "19.00", rom: "juukyuu-ji", arti: "jam 7 malam", alasan: "Bukan jam tutup untuk tanggal 31." },
      { kana: "21.00", rom: "nijuuichi-ji", arti: "jam 9 malam (21.00)", alasan: "Tepat sekali. Jam tutup yang tertera jelas pada tanggal 31 Desember." }
    ],
    kunci_id: "21.00",
    salah: "Pilihan jam lain tidak sesuai dengan baris tanggal 31.",
    opt_note: ["(08.00) jam 8", "(19.00) jam 19", "(21.00) jam 21"]
  },
  {
    no: 43,
    title: "Hari libur toko jatuh pada tanggal berapa?",
    subTitle: "Kyuumibi wa itsu desu ka.",
    img: "",
    audio: "",
    options: [
      { text: "12月31日", img: "" },
      { text: "1月1日", img: "" },
      { text: "1月4日", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Hari libur toko (tutup) adalah tanggal 1 Januari (1月1日 / 元日).",
    trans_rom: "Yasumi wa 1-gatsu 1-nichi desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Hari Libur Toko (休業日)] Pada kalender libur tahun baru di Jepang, toko meliburkan layanannya pada tanggal 1 Januari (1月1日 - ichi-gatsu tsuitachi / Tahun Baru). Tanggal 31 Desember dan 4 Januari tetap beroperasi.",
    opt_detail: [
      { kana: "12月31日", rom: "juuni-gatsu sanjuuichi-nichi", arti: "31 Desember", alasan: "Toko tetap buka melayani belanja akhir tahun." },
      { kana: "1月1日", rom: "ichi-gatsu tsuitachi", arti: "1 Januari", alasan: "Tepat sekali. Dinyatakan sebagai hari libur tutup toko (休業)." },
      { kana: "1月4日", rom: "ichi-gatsu yokka", arti: "4 Januari", alasan: "Toko sudah kembali beroperasi normal." }
    ],
    kunci_id: "1月1日",
    salah: "Pilihan tanggal lain toko masih tetap beroperasi buka.",
    opt_note: ["(12/31) 31 des", "(1/1) 1 jan (libur)", "(1/4) 4 jan"]
  },
  {
    no: 44,
    title: "Siapa saja yang boleh ikut serta dalam tarian festival tersebut?",
    subTitle: "Dare ga dansu ni sanka dekimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "誰もダンスに参加できます", img: "" },
      { text: "子どもだけ参加できます", img: "" },
      { text: "大人だけ参加できます", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Siapa saja / semua orang boleh ikut serta dalam tarian tersebut (誰もダンスに参加できます).",
    trans_rom: "Dare demo dansu ni sanka dekimasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Syarat Peserta Kegiatan (参加資格)] Pengumuman festival menegaskan bahwa acara tari terbuka gratis untuk umum dan siapapun tanpa batasan usia boleh berpartisipasi (誰も参加できます / どなたでも参加できます).",
    opt_detail: [
      { kana: "誰もダンスに参加できます", rom: "dare demo dansu ni sanka dekimasu", arti: "siapa saja boleh ikut menari", alasan: "Tepat sekali. Acara terbuka untuk semua kalangan masyarakat." },
      { kana: "子どもだけ参加できます", rom: "kodomo dake", arti: "hanya anak-anak saja", alasan: "Tidak ada pembatasan hanya untuk anak-anak." },
      { kana: "大人だけ参加できます", rom: "otona dake", arti: "hanya orang dewasa saja", alasan: "Tidak ada pembatasan khusus dewasa." }
    ],
    kunci_id: "誰もダンスに参加できます",
    salah: "Pilihan lain membatasi peserta secara tidak benar.",
    opt_note: ["(dare demo) siapa saja", "(kodomo dake) hanya anak", "(otona dake) hanya dewasa"]
  },
  {
    no: 45,
    title: "Mengapa tarian tradisional tersebut diadakan?",
    subTitle: "Naze sono dansu wa okonawaremasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "病気にならずに健康でいられるように", img: "" },
      { text: "新しい年を祝うために", img: "" },
      { text: "友達を作るために", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Tarian tersebut diadakan dengan doa agar masyarakat terhindar dari penyakit dan senantiasa sehat (病気にならずに健康でいられるように).",
    trans_rom: "Byouki ni narazu ni kenkou de irareru you ni.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Tujuan Festival Budaya (~ように)] Teks sejarah festival menjelaskan makna doa tarian tersebut diselenggarakan, yaitu memohon agar terbebas dari wabah penyakit dan selalu diberikan kesehatan (病気にならずに健康でいられるように).",
    opt_detail: [
      { kana: "病気にならずに健康でいられるように", rom: "byouki ni narazu ni kenkou de", arti: "agar tetap sehat tanpa terkena sakit", alasan: "Tepat sekali. Filosofi dan tujuan ritual tarian yang tertulis pada teks." },
      { kana: "新しい年を祝うために", rom: "atarashii toshi o iwau tame ni", arti: "untuk merayakan tahun baru", alasan: "Bukan festival perayaan tahun baru." },
      { kana: "友達を作るために", rom: "tomodachi o tsukuru tame ni", arti: "untuk mencari teman", alasan: "Bukan tujuan utama tradisi leluhur tersebut." }
    ],
    kunci_id: "病気にならずに健康でいられるように",
    salah: "Pilihan alasan lain tidak sesuai dengan teks narasi festival.",
    opt_note: ["(kenkou de irareru you ni) agar sehat", "(iwau) merayakan", "(tomodachi) mencari teman"]
  },
  {
    no: 46,
    title: "Kereta tersebut akan berhenti di stasiun mana? (電車はどこに止まりますか？)",
    subTitle: "Densha wa doko ni tomarimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "さくら 駅", img: "" },
      { text: "はな 駅", img: "" },
      { text: "みみ 駅", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Kereta akan berhenti di Stasiun Sakura (さくら駅 / さくらえき).",
    trans_rom: "Densha wa Sakura-eki ni tomarimasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Pemberhentian Stasiun Kereta (停車駅)] Informasi rute perjalanan menyebutkan stasiun pemberhentian berikutnya adalah Stasiun Sakura (さくら駅 - Sakura-eki).",
    opt_detail: [
      { kana: "さくら 駅 [ さくらえき ]", rom: "Sakura-eki", arti: "Stasiun Sakura", alasan: "Tepat sekali. Nama stasiun pemberhentian yang tertera pada panduan rute." },
      { kana: "はな 駅", rom: "Hana-eki", arti: "Stasiun Hana", alasan: "Bukan stasiun pemberhentian yang diumumkan." },
      { kana: "みみ 駅", rom: "Mimi-eki", arti: "Stasiun Mimi", alasan: "Salah nama stasiun." }
    ],
    kunci_id: "さくら 駅",
    salah: "Pilihan nama stasiun lain tidak cocok dengan rute kereta.",
    opt_note: ["(Sakura-eki) stasiun sakura", "(Hana-eki) stasiun hana", "(Mimi-eki) stasiun mimi"]
  },
  {
    no: 47,
    title: "Kereta nomor berapa yang akan tiba? (何番の電車が到着しますか？)",
    subTitle: "Nan-ban no densha ga touchaku shimasu ka.",
    img: "",
    audio: "",
    options: [
      { text: "5", img: "" },
      { text: "7", img: "" },
      { text: "6", img: "" }
    ],
    answer: 1,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Kereta yang akan tiba di peron adalah kereta nomor 7 (7番の電車).",
    trans_rom: "7-ban no densha ga touchaku shimasu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Nomor Kereta yang Tiba (到着する電車)] Pada teks display informasi stasiun, kereta yang segera masuk dan tiba (到着 - touchaku) adalah kereta nomor 7 (7番 - nana-ban).",
    opt_detail: [
      { kana: "5", rom: "go", arti: "nomor 5", alasan: "Bukan nomor kereta yang tiba." },
      { kana: "7", rom: "nana", arti: "nomor 7", alasan: "Tepat sekali. Angka nomor kedatangan kereta yang tercantum pada display." },
      { kana: "6", rom: "roku", arti: "nomor 6", alasan: "Salah nomor kereta." }
    ],
    kunci_id: "7",
    salah: "Pilihan angka lain salah membaca papan kedatangan kereta.",
    opt_note: ["(5) nomor 5", "(7) nomor 7", "(6) nomor 6"]
  },
  {
    no: 48,
    title: "Kapan jadwal toko libur beroperasi?",
    subTitle: "Teikyuubi wa itsu desu ka.",
    img: "",
    audio: "",
    options: [
      { text: "LIAT BLOK 🔴 PADA TABEL YA.", img: "" },
      { text: "Senin dan Kamis", img: "" },
      { text: "Setiap hari Minggu", img: "" }
    ],
    answer: 0,
    score: "0/4",
    section: "SESI 4 : DOKKAI",
    trans: "Jadwal libur toko ditandai dengan blok lingkaran merah (🔴) pada tabel kalender kerja.",
    trans_rom: "Karenda no aka-maru ga teikyuubi desu.",
    mnn: "Dokkai",
    analisis: "[JFT Dokkai - Membaca Simbol Tabel Kalender Kerja (定休日)] Legenda tabel kalender toko memberikan keterangan bahwa hari libur operasional (定休日 / ていきゅうび) ditandai dengan tanda blok merah 🔴.",
    opt_detail: [
      { kana: "LIAT BLOK 🔴 PADA TABEL YA.", rom: "aka-maru o mite kudasai", arti: "lihat blok merah 🔴 pada tabel", alasan: "Tepat sekali. Simbol penanda resmi hari libur toko pada kalender." },
      { kana: "Senin dan Kamis", rom: "getsuyoubi to mokuyoubi", arti: "Senin & Kamis", alasan: "Bukan hari libur tetap toko." },
      { kana: "Setiap hari Minggu", rom: "nichiyoubi", arti: "setiap hari Minggu", alasan: "Toko tetap buka pada hari Minggu." }
    ],
    kunci_id: "LIAT BLOK 🔴 PADA TABEL YA.",
    salah: "Pilihan lain tidak sesuai dengan simbol keterangan tabel.",
    opt_note: ["(blok merah) tanda libur", "(senin kamis) hari biasa", "(minggu) buka"]
  }
];

// Gabungkan part1 dan part2
const part1 = JSON.parse(fs.readFileSync('tools/saifu_part1.json', 'utf8'));
const full_saifu2612 = part1.concat(part2);

console.log('Total full saifu 2612:', full_saifu2612.length);

// Simpan ke public/quizzes/saifu2612-quiz/quiz-data.json
fs.writeFileSync('public/quizzes/saifu2612-quiz/quiz-data.json', JSON.stringify(full_saifu2612, null, 2), 'utf8');
console.log('Updated public/quizzes/saifu2612-quiz/quiz-data.json with Orimasu 2 standard!');
