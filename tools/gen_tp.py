"""Soal tambahan agar bank soal mencakup RINCIAN TUJUAN PEMBELAJARAN (TP) SEMESTER 1 dari sekolah.
Kelas 1 → data/_sumber/kelas1_tp.json · Kelas 3 → data/_sumber/kelas3_tp.json (dibaca tools/build_bank.py)
Matematika kelas 1 tidak lewat build_bank, jadi soalnya ditempel langsung ke data/kelas1/matematika.json (ditandai "tp": true).
Jalankan: python3 tools/gen_tp.py  lalu  python3 tools/build_bank.py"""
import json, subprocess

OUT = {1: {}, 3: {}}
def _add(g, s, d): OUT[g].setdefault(s, []).append(d)
def M(g, s, lvl, ch, q, right, wrong, ex, img=None, **kw):
    d = {"level": lvl, "ch": ch, "q": q, "choices": [right] + wrong, "answer": 0, "explain": ex}
    if img: d.update(img=img, imgSpeak="")
    d.update(kw); _add(g, s, d)
def I(g, s, lvl, ch, q, ans, ex):
    alts = ans.split(";")
    _add(g, s, {"level": lvl, "ch": ch, "type": "input", "q": q, "answer": alts[0], "accept": alts[1:], "explain": ex})
def U(g, s, ch, q, ans, kws):
    _add(g, s, {"level": 3, "ch": ch, "type": "uraian", "q": q, "answer": ans, "keywords": kws})
ID = {"choiceLang": "id"}

# =====================================================================================
# KELAS 1
# =====================================================================================
# ---- Agama Hindu · TP 6–8: Subha dan Asubha Karma (bab baru: Bab 3)
H = lambda *a, **k: M(1, "agama_hindu", *a, **k)
H(1, 3, "Karma artinya …", "perbuatan", ["makanan", "permainan", "pakaian"], "Karma = perbuatan.")
H(1, 3, "Subha Karma artinya perbuatan yang …", "baik", ["buruk", "malas", "nakal"], "Subha Karma = perbuatan baik.")
H(1, 3, "Asubha Karma artinya perbuatan yang …", "buruk / tidak baik", ["baik", "rajin", "sopan"], "Asubha Karma = perbuatan buruk.")
H(1, 3, "Menolong teman yang jatuh termasuk …", "Subha Karma", ["Asubha Karma", "Ramayana", "Tri Murti"], "Menolong adalah perbuatan baik = Subha Karma.", "🤝")
H(1, 3, "Berbohong kepada ibu termasuk …", "Asubha Karma", ["Subha Karma", "Tri Murti", "Purana"], "Berbohong adalah perbuatan buruk = Asubha Karma.")
H(2, 3, "Contoh Subha Karma di rumah adalah …", "membantu ibu menyapu", ["bertengkar dengan adik", "berbohong", "membuang sampah sembarangan"], "Membantu orang tua = perbuatan baik.", "🧹")
H(2, 3, "Contoh Asubha Karma di sekolah adalah …", "mengejek teman", ["berdoa sebelum belajar", "meminjamkan pensil", "menyapa guru"], "Mengejek teman = perbuatan buruk.")
H(2, 3, "Sebelum belajar, Komang berdoa kepada Sang Hyang Widhi. Perbuatan Komang termasuk …", "Subha Karma", ["Asubha Karma", "berbohong", "malas"], "Berdoa = perbuatan baik.", "🙏")
H(2, 3, "Mengambil barang milik teman tanpa izin termasuk …", "Asubha Karma", ["Subha Karma", "menolong", "berbagi"], "Mengambil tanpa izin = perbuatan buruk.")
H(2, 3, "Perbuatan baik akan menghasilkan …", "hasil yang baik", ["hasil yang buruk", "tidak ada hasil", "hukuman"], "Setiap perbuatan ada hasilnya (karma phala). Perbuatan baik → hasil baik.")
H(3, 3, "Yang termasuk Subha Karma adalah …", "berbagi bekal dengan teman", ["mencoret-coret meja", "memukul teman", "menyontek"], "Berbagi = perbuatan baik.")
H(3, 3, "Yang termasuk Asubha Karma adalah …", "menyakiti binatang", ["memberi makan kucing", "menyiram tanaman", "membuang sampah pada tempatnya"], "Menyakiti makhluk lain = perbuatan buruk.")
H(3, 3, "Kita harus berpikir, berkata, dan berbuat yang …", "baik", ["buruk", "kasar", "bohong"], "Pikiran, perkataan, dan perbuatan yang baik (Tri Kaya Parisudha).")
H(3, 3, "Made tidak sengaja menginjak kaki temannya. Sikap yang termasuk Subha Karma adalah …", "meminta maaf", ["tertawa", "pergi saja", "marah"], "Meminta maaf = perbuatan baik.")
H(3, 3, "Mengapa kita harus melakukan Subha Karma?", "agar hidup bahagia dan disayangi", ["agar dimarahi", "agar tidak punya teman", "agar dihukum"], "Perbuatan baik membawa kebahagiaan.")
I(1, "agama_hindu", 1, 3, "Perbuatan baik disebut … Karma.", "Subha", "Subha Karma = perbuatan baik.")
I(1, "agama_hindu", 2, 3, "Perbuatan buruk disebut … Karma.", "Asubha", "Asubha Karma = perbuatan buruk.")
I(1, "agama_hindu", 2, 3, "Karma artinya …", "perbuatan", "Karma = perbuatan.")
I(1, "agama_hindu", 3, 3, "Menolong orang lain termasuk … Karma.", "Subha", "Menolong = Subha Karma.")
U(1, "agama_hindu", 3, "Sebutkan dua contoh Subha Karma!", "Menolong teman, membantu orang tua, berdoa, berbagi, berkata jujur, menyayangi binatang.", ["menolong", "membantu", "berdoa", "berbagi", "jujur"])
U(1, "agama_hindu", 3, "Sebutkan dua contoh Asubha Karma!", "Berbohong, mencuri, berkelahi, mengejek teman, menyakiti binatang, membuang sampah sembarangan.", ["berbohong", "mencuri", "berkelahi", "mengejek", "menyakiti"])

# ---- Bahasa Bali kelas 1
B = lambda *a, **k: M(1, "bahasa_bali", *a, **k)
# TP 1 Makenalan → Bab 1
B(1, 1, "\"Wastan tiang Komang\" artinya …", "Nama saya Komang", ["Rumah saya Komang", "Kakak saya Komang", "Teman saya Komang"], "Wastan tiang = nama saya.", **ID)
B(2, 1, "Untuk menanyakan nama dengan sopan, kita bertanya …", "Sira wastan ragane?", ["Dija umah ragane?", "Kenken kabare?", "Suksma"], "Sira wastan ragane? = Siapa namamu?")
B(2, 1, "Teman bertanya \"Sira wastan ragane?\" Jawaban yang tepat adalah …", "Wastan tiang Putu.", ["Tiang becik.", "Suksma.", "Om Swastyastu."], "Jawab dengan: Wastan tiang …")
B(3, 1, "Saat makenalan, pertama kita mengucapkan salam …", "Om Swastyastu", ["Om Shanti Shanti Shanti Om", "Suksma", "Rahajeng wengi"], "Mulai dengan salam Om Swastyastu, lalu sebut nama.")
B(3, 1, "\"Tiang mumah ring Gianyar\" artinya …", "Saya tinggal di Gianyar", ["Saya sekolah di Gianyar", "Nama saya Gianyar", "Saya suka Gianyar"], "Mumah ring = tinggal di.", **ID)
I(1, "bahasa_bali", 2, 1, "Lengkapi: \"… tiang Komang.\" (nama saya Komang)", "Wastan;wastane", "Wastan tiang Komang.")
U(1, "bahasa_bali", 1, "Perkenalkan dirimu dalam bahasa Bali!", "Om Swastyastu. Wastan tiang … . Tiang mumah ring … . Suksma.", ["swastyastu", "wastan tiang", "mumah", "suksma"])
# TP 5 Adan-adan dina → Bab 4 (baru)
DINA = [("Redite", "Minggu"), ("Soma", "Senin"), ("Anggara", "Selasa"), ("Buda", "Rabu"), ("Wraspati", "Kamis"), ("Sukra", "Jumat"), ("Saniscara", "Sabtu")]
for i, (bl, idn) in enumerate(DINA):
    others = [x[1] for x in DINA if x[1] != idn]
    B(1 + (i % 3), 4, f"\"{bl}\" artinya hari …", idn, [others[(i + 1) % 6], others[(i + 3) % 6], others[(i + 5) % 6]], f"{bl} = {idn}.", **ID)
B(2, 4, "Bahasa Bali dari hari Senin adalah …", "Soma", ["Redite", "Buda", "Sukra"], "Senin = Soma.")
B(2, 4, "Bahasa Bali dari hari Minggu adalah …", "Redite", ["Soma", "Saniscara", "Anggara"], "Minggu = Redite.")
B(3, 4, "Hari setelah Soma adalah …", "Anggara", ["Redite", "Buda", "Wraspati"], "Redite, Soma, Anggara, Buda, Wraspati, Sukra, Saniscara.")
B(3, 4, "Hari sebelum Redite adalah …", "Saniscara", ["Soma", "Sukra", "Buda"], "Saniscara (Sabtu) → Redite (Minggu).")
B(3, 4, "Dalam satu minggu ada … hari.", "7 (pitu)", ["5 (lima)", "6 (nem)", "10 (dasa)"], "Sapta Wara = 7 hari.", **ID)
I(1, "bahasa_bali", 1, 4, "Bahasa Bali dari hari Rabu adalah …", "Buda", "Rabu = Buda.")
I(1, "bahasa_bali", 2, 4, "Bahasa Bali dari hari Jumat adalah …", "Sukra", "Jumat = Sukra.")
I(1, "bahasa_bali", 3, 4, "Bahasa Bali dari hari Kamis adalah …", "Wraspati;Wrespati", "Kamis = Wraspati.")
U(1, "bahasa_bali", 4, "Tuliskan nama-nama hari dalam bahasa Bali secara berurutan!", "Redite, Soma, Anggara, Buda, Wraspati, Sukra, Saniscara.", ["redite", "soma", "anggara", "buda", "wraspati", "sukra", "saniscara"])
# TP 7 Piranti sekolah + TP 6 liang lan sebet → Bab 5 (baru)
B(1, 5, "Piranti sekolah anggen nulis (untuk menulis) adalah …", "pensil", ["meja", "tas", "jam"], "Pensil dipakai untuk menulis.", "✏️")
B(1, 5, "Piranti sekolah anggen ngapus (untuk menghapus) adalah …", "pangapus (penghapus)", ["penggaris", "buku", "tas"], "Pangapus = penghapus.")
B(2, 5, "Piranti anggen ngaris (menggaris lurus) adalah …", "penggaris", ["pensil warna", "tas", "pangapus"], "Penggaris untuk menggaris lurus.", "📏")
B(2, 5, "Genah (tempat) ngadutin buku lan pensil adalah …", "tas", ["meja", "papan tulis", "jam"], "Buku dan pensil dibawa dengan tas.", "🎒")
B(3, 5, "Yang BUKAN piranti sekolah adalah …", "piring", ["buku", "pensil", "penggaris"], "Piring adalah alat makan, bukan piranti sekolah.")
B(1, 5, "\"Liang\" artinya …", "senang / gembira", ["sedih", "marah", "takut"], "Liang = senang.", "😄", **ID)
B(1, 5, "\"Sebet\" artinya …", "sedih", ["senang", "lapar", "ngantuk"], "Sebet = sedih.", "😢", **ID)
B(2, 5, "Komang maan hadiah (dapat hadiah). Keneh Komang (perasaan Komang) …", "liang", ["sebet", "jejeh", "gedeg"], "Dapat hadiah → liang (senang).", "🎁")
B(2, 5, "Meong Made ilang (kucing Made hilang). Keneh Made …", "sebet", ["liang", "kedek", "becik"], "Kucing hilang → sebet (sedih).", "🐈")
B(3, 5, "Bahasa Bali dari \"senang\" adalah …", "liang", ["sebet", "jejeh", "gedeg"], "Senang = liang.")
B(3, 5, "Bahasa Bali dari \"sedih\" adalah …", "sebet", ["liang", "becik", "kedek"], "Sedih = sebet.")
I(1, "bahasa_bali", 2, 5, "Bahasa Bali dari \"senang\" adalah …", "liang;demen", "Senang = liang.")
I(1, "bahasa_bali", 3, 5, "Bahasa Bali dari \"sedih\" adalah …", "sebet", "Sedih = sebet.")
U(1, "bahasa_bali", 5, "Sebutkan tiga piranti sekolah!", "Pensil, buku, pangapus (penghapus), penggaris, tas, krayon.", ["pensil", "buku", "pangapus", "penghapus", "penggaris", "tas"])

# ---- Bahasa Indonesia kelas 1
BI = lambda *a, **k: M(1, "bahasa_indonesia", *a, **k)
# TP 3 Biodata → Bab 1
BI(1, 1, "Biodata berisi keterangan tentang …", "diri sendiri", ["hewan", "makanan", "cuaca"], "Biodata = keterangan tentang diri kita.")
BI(2, 1, "Yang ditulis pada biodata adalah …", "nama, alamat, dan tanggal lahir", ["harga barang", "nama hewan", "resep kue"], "Biodata: nama, tempat dan tanggal lahir, alamat, hobi, cita-cita.")
BI(3, 1, "\"Saya tinggal di Jalan Melati nomor 5.\" Kalimat ini menjelaskan …", "alamat", ["nama", "hobi", "cita-cita"], "Tempat tinggal = alamat.")
BI(3, 1, "\"Saya suka menggambar.\" Kalimat ini menjelaskan …", "hobi", ["alamat", "nama", "umur"], "Kegemaran = hobi.")
I(1, "bahasa_indonesia", 2, 1, "Keterangan tentang diri sendiri disebut bio…", "data;biodata", "Biodata.")
U(1, "bahasa_indonesia", 1, "Tuliskan biodata singkat dirimu (nama, umur, alamat, hobi)!", "Contoh: Nama saya Komang. Umur saya 7 tahun. Saya tinggal di Gianyar. Hobi saya menyanyi.", ["nama", "umur", "tinggal", "hobi"])
# TP 4–5 Permainan tradisional & tempat bermain aman, TP 6 suku kata h & c → Bab 2
BI(1, 2, "Yang termasuk permainan tradisional adalah …", "engklek", ["game di HP", "video kartun", "robot mainan"], "Engklek, congklak, petak umpet, gobak sodor = permainan tradisional.")
BI(1, 2, "Permainan dengan biji-bijian dan papan berlubang disebut …", "congklak", ["engklek", "layang-layang", "kelereng"], "Congklak dimainkan dengan biji dan papan berlubang.")
BI(2, 2, "Tempat bermain yang AMAN adalah …", "taman bermain atau halaman rumah", ["jalan raya", "pinggir sungai", "dekat kabel listrik"], "Jangan bermain di jalan raya, sungai, atau dekat listrik.")
BI(2, 2, "Bermain di jalan raya berbahaya karena …", "banyak kendaraan lewat", ["jalannya bersih", "banyak teman", "ada pohon"], "Bisa tertabrak kendaraan.")
BI(3, 2, "Saat bermain petak umpet, kita sebaiknya bersembunyi di tempat yang …", "aman", ["gelap dan sempit", "dekat sumur", "di tengah jalan"], "Pilih tempat yang aman.")
BI(1, 2, "Suku kata pertama pada kata \"hari\" adalah …", "ha", ["ri", "hi", "ra"], "ha-ri.")
BI(2, 2, "Suku kata pertama pada kata \"cicak\" adalah …", "ci", ["ca", "cak", "ki"], "ci-cak.", "🦎")
BI(2, 2, "Kata yang diawali suku kata \"ha\" adalah …", "harimau", ["kuda", "rusa", "sapi"], "ha-ri-mau.", "🐯")
BI(3, 2, "Kata yang diawali suku kata \"co\" adalah …", "cokelat", ["kucing", "buku", "roti"], "co-ke-lat.", "🍫")
BI(3, 2, "hu + jan = …", "hujan", ["huja", "jahan", "hujang"], "hu-jan = hujan.", "🌧️")
I(1, "bahasa_indonesia", 2, 2, "ca + bai = …", "cabai;cabe", "ca-bai = cabai.")
I(1, "bahasa_indonesia", 3, 2, "Lengkapi: … + ti = hati", "ha", "ha-ti.")
U(1, "bahasa_indonesia", 2, "Sebutkan dua permainan tradisional yang kamu ketahui!", "Engklek, congklak, petak umpet, gobak sodor, kelereng, lompat tali, layang-layang.", ["engklek", "congklak", "petak umpet", "gobak sodor", "kelereng", "lompat tali"])
# TP 9 Menirukan gerakan binatang → Bab 4
BI(1, 4, "Binatang yang bergerak dengan melompat adalah …", "katak", ["ular", "siput", "ikan"], "Katak melompat.", "🐸")
BI(2, 4, "Ular bergerak dengan cara …", "melata", ["terbang", "melompat", "berlari"], "Ular melata (merayap).", "🐍")
BI(2, 4, "Burung bergerak dengan cara …", "terbang", ["melata", "berenang", "merayap"], "Burung terbang dengan sayap.", "🐦")
BI(3, 4, "Menirukan gerakan kanguru, kita …", "melompat-lompat", ["merayap", "berenang", "terbang"], "Kanguru melompat.", "🦘")
I(1, "bahasa_indonesia", 2, 4, "Ikan bergerak dengan cara ber…", "renang;berenang", "Ikan berenang.")

# ---- Bahasa Inggris kelas 1 · TP 4: my, your, have, how many → Bab 2
E = lambda *a, **k: M(1, "bahasa_inggris", *a, **k)
E(1, 2, "\"I have a bag.\" artinya …", "Aku punya tas.", ["Aku suka tas.", "Itu tasmu.", "Tas itu besar."], "I have = aku punya.", "🎒", **ID)
E(1, 2, "\"This is my book.\" artinya …", "Ini bukuku.", ["Ini bukumu.", "Itu buku besar.", "Aku punya dua buku."], "My = milikku.", "📘", **ID)
E(2, 2, "\"Is this your pencil?\" artinya …", "Apakah ini pensilmu?", ["Ini pensilku.", "Berapa pensilmu?", "Aku punya pensil."], "Your = milikmu.", **ID)
E(2, 2, "\"How many books?\" artinya …", "Berapa banyak buku?", ["Apa warna bukunya?", "Di mana bukunya?", "Ini buku siapa?"], "How many = berapa banyak.", **ID)
E(2, 2, "📘📘📘 \"How many books?\" — \"… books.\"", "Three", ["Two", "Four", "Five"], "Ada 3 buku = three books.")
E(3, 2, "✏️✏️✏️✏️✏️ \"How many pencils do you have?\" — \"I have … pencils.\"", "five", ["four", "six", "three"], "Ada 5 pensil = five pencils.")
E(3, 2, "Lengkapi: \"I … two erasers.\" (aku punya)", "have", ["my", "your", "is"], "I have = aku punya.")
E(3, 2, "Lengkapi: \"This is … bag.\" (tasku)", "my", ["your", "have", "I"], "My bag = tasku. Your bag = tasmu.")
I(1, "bahasa_inggris", 2, 2, "Lengkapi: \"How … pencils?\" (berapa banyak)", "many", "How many = berapa banyak.")
I(1, "bahasa_inggris", 3, 2, "Lengkapi: \"Is this … book?\" (bukumu)", "your", "Your = milikmu.")
U(1, "bahasa_inggris", 2, "Tulis satu kalimat dengan \"I have …\" tentang benda milikmu!", "Contoh: I have two pencils. / I have a red bag.", ["I have"])

# ---- Informatika kelas 1
T = lambda *a, **k: M(1, "tik", *a, **k)
# TP 3 TIK tradisional vs modern → Bab 1
T(1, 1, "Alat komunikasi tradisional di Bali yang dipukul untuk memberi tanda adalah …", "kulkul (kentongan)", ["HP", "laptop", "televisi"], "Kulkul/kentongan adalah alat komunikasi tradisional.")
T(1, 1, "Alat komunikasi modern adalah …", "HP (telepon genggam)", ["kentongan", "surat", "bedug"], "HP termasuk TIK modern.", "📱")
T(2, 1, "Dulu orang mengirim kabar dengan surat. Sekarang kita bisa memakai …", "pesan di HP", ["kentongan", "asap", "burung merpati"], "Pesan di HP lebih cepat.")
T(2, 1, "Perbedaan HP dan surat adalah …", "HP lebih cepat sampai", ["surat lebih cepat", "HP harus dikirim pak pos", "surat bisa menelepon"], "Pesan HP sampai dalam hitungan detik.")
T(3, 1, "Yang termasuk TIK tradisional adalah …", "kentongan dan surat", ["HP dan laptop", "tablet dan komputer", "televisi pintar"], "Kentongan dan surat adalah cara lama berkomunikasi.")
# TP 1–2 Data sederhana, pola, algoritma → Bab 5 (baru)
T(1, 5, "🍎🍎🍎🍌🍌 Ada berapa apel?", "3", ["2", "5", "4"], "Hitung apel: 3.", **ID)
T(1, 5, "🔴🔵🔴🔵🔴 … Gambar berikutnya adalah …", "🔵", ["🔴", "🟢", "🟡"], "Polanya merah, biru, merah, biru …")
T(2, 5, "⭐🌙⭐🌙⭐ … Gambar berikutnya adalah …", "🌙", ["⭐", "☀️", "☁️"], "Polanya bintang, bulan, bintang, bulan …")
T(2, 5, "🐱🐱🐶🐱🐶🐶🐶 Hewan yang paling banyak adalah …", "anjing", ["kucing", "sama banyak", "ikan"], "Kucing 3, anjing 4 → anjing paling banyak.", **ID)
T(2, 5, "Urutan menyikat gigi yang benar: (1) sikat gigi (2) beri pasta gigi (3) kumur-kumur. Urutannya …", "2 – 1 – 3", ["1 – 2 – 3", "3 – 2 – 1", "1 – 3 – 2"], "Pasta dulu, lalu sikat, lalu kumur. Langkah berurutan = algoritma.", **ID)
T(3, 5, "Langkah-langkah yang berurutan untuk menyelesaikan sesuatu disebut …", "algoritma", ["data", "monitor", "pola"], "Algoritma = urutan langkah.")
T(3, 5, "🟥🟥🟦🟥🟥🟦🟥🟥 … Gambar berikutnya adalah …", "🟦", ["🟥", "🟩", "🟨"], "Polanya merah, merah, biru.")
T(3, 5, "Data jajan teman: roti 4 anak, nasi 2 anak, buah 5 anak. Jajan yang paling disukai adalah …", "buah", ["roti", "nasi", "sama banyak"], "Buah 5 anak = paling banyak.", **ID)
I(1, "tik", 2, 5, "🔺⚪🔺⚪🔺 … Bentuk berikutnya adalah … (segitiga/lingkaran)", "lingkaran;bulat", "Polanya segitiga, lingkaran.")
I(1, "tik", 3, 5, "Urutan langkah untuk menyelesaikan sesuatu disebut …", "algoritma", "Algoritma.")
U(1, "tik", 5, "Tuliskan urutan langkah mencuci tangan!", "Basahi tangan, beri sabun, gosok tangan, bilas dengan air, keringkan dengan lap.", ["basahi", "sabun", "gosok", "bilas", "keringkan"])

# ---- Matematika kelas 1 (ditempel langsung ke matematika.json)
MATH = []
def MM(lvl, ch, q, right, wrong, ex, img=None):
    d = {"level": lvl, "ch": ch, "q": q, "choices": [right] + wrong, "answer": 0, "explain": ex, "tp": True}
    if img: d.update(img=img, imgSpeak="")
    MATH.append(d)
# TP 6 pengurangan kebalikan penjumlahan → Bab 3
MM(1, 3, "4 + 3 = 7, maka 7 − 3 = …", "4", ["3", "7", "10"], "Pengurangan adalah kebalikan penjumlahan: 4 + 3 = 7 → 7 − 3 = 4.")
MM(2, 3, "5 + 2 = 7, maka 7 − 5 = …", "2", ["5", "7", "3"], "5 + 2 = 7 → 7 − 5 = 2.")
MM(2, 3, "Jika 9 − 4 = 5, maka 5 + 4 = …", "9", ["1", "5", "4"], "Penjumlahan kebalikan pengurangan: 5 + 4 = 9.")
MM(3, 3, "Pasangan yang benar dari 6 + 2 = 8 adalah …", "8 − 2 = 6", ["8 + 2 = 10", "6 − 2 = 4", "2 + 2 = 4"], "6 + 2 = 8 → 8 − 2 = 6 dan 8 − 6 = 2.")
# TP 8 mengelompokkan berdasarkan bentuk, warna, ukuran; TP 9 komposisi bentuk → Bab 4
MM(1, 4, "🍎 🍓 🍒 🍌 Yang warnanya BERBEDA adalah …", "🍌", ["🍎", "🍓", "🍒"], "Apel, stroberi, ceri merah. Pisang kuning.")
MM(1, 4, "⚽ 🏀 🎲 🌕 Yang bentuknya BUKAN bulat adalah …", "🎲", ["⚽", "🏀", "🌕"], "Dadu berbentuk kotak.")
MM(2, 4, "🐘 🐜 Kelompok hewan BESAR adalah …", "🐘", ["🐜", "keduanya", "tidak ada"], "Gajah besar, semut kecil.")
MM(2, 4, "Benda dikelompokkan menjadi: kelompok merah dan kelompok biru. Benda dikelompokkan menurut …", "warna", ["bentuk", "ukuran", "jumlah"], "Merah dan biru adalah warna.")
MM(3, 4, "Atap rumah 🏠 berbentuk segitiga dan badan rumah berbentuk …", "persegi / segi empat", ["lingkaran", "segitiga", "bintang"], "Gambar rumah disusun dari segitiga dan segi empat.")
MM(3, 4, "Gambar es krim 🍦 bisa disusun dari bentuk …", "segitiga dan lingkaran", ["dua persegi", "tiga segi empat", "dua segitiga"], "Cone segitiga + bola es krim lingkaran.")
MM(3, 4, "Roda sepeda berbentuk …", "lingkaran", ["segitiga", "segi empat", "bintang"], "Roda berbentuk lingkaran (bentuk lengkung).")

# =====================================================================================
# KELAS 3
# =====================================================================================
# ---- IPAS · TP 1 Pancaindra → Bab 5 (soal lama dari buku edisi revisi, dipulihkan dari git)
try:
    old = json.loads(subprocess.run(["git", "show", "c0e7002:data/kelas3/ipas.json"], capture_output=True, text=True, check=True).stdout)
    for q in old["questions"]:
        if q.get("ch") == 1:
            q = {k: v for k, v in q.items() if k not in ("id", "bab", "fromSource", "ch")}
            q["ch"] = 5; _add(3, "ipas", q)
except Exception as e:
    raise SystemExit("Gagal memulihkan soal pancaindra dari git: " + str(e))

# ---- Bahasa Indonesia kelas 3
BI3 = lambda *a, **k: M(3, "bahasa_indonesia", *a, **k)
# TP 1 mengelompokkan gambar benda, TP 3 fakta/fiksi, TP 4 kalimat tunggal → Bab 1
BI3(1, 1, "Sapu, kemoceng, dan pel termasuk kelompok benda …", "alat kebersihan", ["alat tulis", "alat makan", "alat musik"], "Benda-benda itu dipakai untuk bersih-bersih.")
BI3(2, 1, "Yang TIDAK termasuk kelompok alat tulis adalah …", "piring", ["pensil", "pulpen", "penghapus"], "Piring adalah alat makan.")
BI3(1, 1, "Cerita yang benar-benar terjadi disebut …", "fakta", ["fiksi", "dongeng", "khayalan"], "Fakta = kenyataan.")
BI3(1, 1, "Cerita khayalan yang tidak benar-benar terjadi disebut …", "fiksi", ["fakta", "berita", "laporan"], "Fiksi = khayalan / rekaan.")
BI3(2, 1, "\"Kancil berbicara dengan buaya.\" Kalimat ini termasuk …", "fiksi", ["fakta", "berita", "pengumuman"], "Hewan berbicara hanya ada dalam cerita khayalan.")
BI3(2, 1, "\"Matahari terbit di sebelah timur.\" Kalimat ini termasuk …", "fakta", ["fiksi", "dongeng", "khayalan"], "Itu kenyataan yang benar.")
BI3(3, 1, "Yang merupakan FAKTA adalah …", "Bali adalah sebuah pulau.", ["Ikan bisa terbang ke bulan.", "Pohon itu bisa berjalan.", "Kucing itu pandai menyanyi lagu."], "Bali memang sebuah pulau.")
BI3(1, 1, "Kalimat tunggal adalah kalimat yang memiliki … subjek dan predikat.", "satu", ["dua", "tiga", "tidak ada"], "Kalimat tunggal = satu subjek + satu predikat.")
BI3(2, 1, "Yang termasuk kalimat tunggal adalah …", "Adik menangis.", ["Adik menangis karena jatuh dari sepeda.", "Ibu memasak dan ayah menyapu.", "Kakak belajar, lalu tidur."], "Adik (S) menangis (P) → satu S dan satu P.")
BI3(3, 1, "\"Ayah membaca koran.\" Subjek kalimat ini adalah …", "Ayah", ["membaca", "koran", "membaca koran"], "Subjek = pelaku = Ayah.")
BI3(3, 1, "\"Ayah membaca koran.\" Predikat kalimat ini adalah …", "membaca", ["Ayah", "koran", "Ayah membaca"], "Predikat = yang dilakukan = membaca.")
I(3, "bahasa_indonesia", 2, 1, "Cerita khayalan disebut … (fakta/fiksi)", "fiksi", "Fiksi = khayalan.")
I(3, "bahasa_indonesia", 3, 1, "Kalimat yang hanya punya satu subjek dan satu predikat disebut kalimat …", "tunggal", "Kalimat tunggal.")
U(3, "bahasa_indonesia", 1, "Tuliskan satu contoh kalimat fakta dan satu contoh kalimat fiksi!", "Fakta: Ibu kota Indonesia adalah Jakarta. Fiksi: Kelinci itu berbicara kepada kura-kura.", ["fakta", "fiksi"])
# TP 6 berbicara sopan, TP 9 ilustrasi, TP 10 puisi, TP 11 kesimpulan → Bab 2
BI3(1, 2, "Berbicara kepada guru sebaiknya dengan …", "bahasa yang sopan", ["berteriak", "membentak", "sambil makan"], "Gunakan kata-kata sopan dan nada yang baik.")
BI3(2, 2, "Kata yang sopan saat meminta tolong adalah …", "tolong", ["cepat", "awas", "minggir"], "Gunakan kata tolong, maaf, terima kasih.")
BI3(1, 2, "Gambar yang menjelaskan isi cerita disebut …", "ilustrasi", ["judul", "paragraf", "kesimpulan"], "Ilustrasi = gambar pendukung cerita.")
BI3(2, 2, "Ilustrasi pada buku cerita berguna untuk …", "membantu memahami isi cerita", ["membuat buku berat", "mengganti judul", "menghapus tulisan"], "Gambar membantu pembaca memahami cerita.")
BI3(1, 2, "Puisi disusun dalam bentuk …", "bait dan baris", ["paragraf panjang", "tabel", "daftar harga"], "Puisi terdiri dari bait, setiap bait terdiri dari baris.")
BI3(2, 2, "Kumpulan baris dalam puisi disebut …", "bait", ["paragraf", "kalimat", "judul"], "Satu kelompok baris = satu bait.")
BI3(3, 2, "\"Ibu, kasihmu sepanjang masa / engkau merawatku setiap hari\" Isi puisi ini tentang …", "kasih sayang ibu", ["indahnya pantai", "bermain bola", "hewan peliharaan"], "Puisi membicarakan kasih ibu.")
BI3(2, 2, "Kesimpulan biasanya terdapat di bagian … bacaan.", "akhir", ["awal", "judul", "tengah"], "Kesimpulan = ringkasan di akhir.")
BI3(3, 2, "\"Rina rajin belajar. Ia juga rajin membaca. Akhirnya Rina juara kelas.\" Kesimpulannya …", "Rajin belajar membuat Rina berprestasi.", ["Rina suka bermain.", "Rina malas membaca.", "Rina tidak naik kelas."], "Kesimpulan merangkum isi bacaan.")
BI3(3, 2, "Kalimat pendukung berfungsi untuk …", "menjelaskan ide pokok", ["mengganti judul", "menutup buku", "menggambar ilustrasi"], "Ide pendukung menjelaskan ide pokok.")
I(3, "bahasa_indonesia", 2, 2, "Gambar yang mendukung isi cerita disebut …", "ilustrasi;gambar ilustrasi", "Ilustrasi.")
I(3, "bahasa_indonesia", 3, 2, "Kumpulan baris pada puisi disebut …", "bait", "Bait.")
U(3, "bahasa_indonesia", 2, "Tuliskan tiga kata sopan yang sering kita ucapkan!", "Tolong, maaf, terima kasih, permisi, silakan.", ["tolong", "maaf", "terima kasih", "permisi", "silakan"])

# ---- Pendidikan Pancasila kelas 3 · TP 1 identitas menurut budaya → Bab 1
P = lambda *a, **k: M(3, "pancasila", *a, **k)
P(1, 1, "Tari Kecak dan Tari Pendet adalah budaya dari daerah …", "Bali", ["Jawa Barat", "Papua", "Aceh"], "Kecak dan Pendet berasal dari Bali.")
P(2, 1, "Teman kita memiliki budaya yang berbeda. Sikap kita adalah …", "menghargai dan tetap berteman", ["mengejek", "menjauhi", "memaksa ikut budaya kita"], "Perbedaan budaya harus dihargai.")
P(2, 1, "Pakaian adat, rumah adat, dan tarian daerah adalah contoh …", "budaya", ["agama", "cuaca", "permainan modern"], "Itu adalah keragaman budaya.")
P(3, 1, "Penjor dipasang di depan rumah umat Hindu Bali saat hari raya …", "Galungan", ["Lebaran", "Natal", "Imlek"], "Penjor dipasang saat Galungan.")
U(3, "pancasila", 1, "Sebutkan dua contoh budaya di daerahmu!", "Contoh di Bali: tari Pendet, tari Kecak, penjor, ngaben, ogoh-ogoh, pakaian adat Bali, gamelan.", ["tari", "pendet", "kecak", "penjor", "ogoh", "gamelan", "pakaian adat"])

# ---- Agama Hindu kelas 3 · TP 2 jenis-jenis Purana → Bab 1
H3 = lambda *a, **k: M(3, "agama_hindu", *a, **k)
H3(1, 1, "Kitab Purana dibagi menjadi Mahapurana dan …", "Upapurana", ["Itihasa", "Ramayana", "Weda Sruti"], "Purana: Mahapurana dan Upapurana.")
H3(2, 1, "Mahapurana yang memuliakan Dewa Wisnu disebut …", "Sattwika Purana", ["Rajasika Purana", "Tamasika Purana", "Upapurana"], "Sattwika = Wisnu.")
H3(2, 1, "Jumlah kitab Upapurana ada …", "18", ["6", "10", "100"], "Mahapurana 18, Upapurana juga 18.")
H3(3, 1, "Contoh kitab Mahapurana adalah …", "Wisnu Purana", ["Ramayana", "Mahabharata", "Bhagawad Gita"], "Wisnu Purana termasuk Mahapurana.")
U(3, "agama_hindu", 1, "Sebutkan tiga kelompok Mahapurana dan dewa yang dimuliakan!", "Sattwika Purana (Dewa Wisnu), Rajasika Purana (Dewa Brahma), Tamasika Purana (Dewa Siwa).", ["sattwika", "rajasika", "tamasika", "wisnu", "brahma", "siwa"])

# ---- Bahasa Bali kelas 3
B3 = lambda *a, **k: M(3, "bahasa_bali", *a, **k)
# TP 4 berhitung 1–50 → Bab 2
NUM = [(11, "solas"), (12, "roras"), (15, "limolas"), (20, "duang dasa"), (21, "selikur"), (25, "selae"), (30, "telung dasa"), (40, "petang dasa"), (50, "seket")]
for i, (n, w) in enumerate(NUM):
    others = [x[1] for x in NUM if x[1] != w]
    B3(1 + i % 3, 2, f"Angka {n} dalam bahasa Bali adalah …", w, [others[i % 8], others[(i + 3) % 8], others[(i + 5) % 8]], f"{n} = {w}.")
B3(2, 2, "\"Seket\" adalah angka …", "50", ["40", "15", "25"], "Seket = 50.", **ID)
B3(2, 2, "\"Selae\" adalah angka …", "25", ["20", "15", "52"], "Selae = 25.", **ID)
B3(3, 2, "duang dasa + dasa = …", "telung dasa", ["petang dasa", "selae", "seket"], "20 + 10 = 30 = telung dasa.")
I(3, "bahasa_bali", 2, 2, "Angka 50 dalam bahasa Bali adalah …", "seket", "50 = seket.")
I(3, "bahasa_bali", 3, 2, "Angka 25 dalam bahasa Bali adalah …", "selae", "25 = selae.")
# TP 1 buron & amah-amahan buron, TP 2 pahan entik-entikan → Bab 5 (baru)
B3(1, 5, "\"Buron\" artinya …", "binatang / hewan", ["tumbuhan", "rumah", "makanan"], "Buron = binatang.", **ID)
B3(1, 5, "Bahasa Bali dari kucing adalah …", "meong", ["cicing", "siap", "sampi"], "Kucing = meong.", "🐈")
B3(1, 5, "Bahasa Bali dari anjing adalah …", "cicing", ["meong", "bikul", "kedis"], "Anjing = cicing.", "🐕")
B3(2, 5, "Bahasa Bali dari ayam adalah …", "siap", ["sampi", "be", "celeng"], "Ayam = siap.", "🐔")
B3(2, 5, "Bahasa Bali dari burung adalah …", "kedis", ["be", "siap", "bikul"], "Burung = kedis.", "🐦")
B3(2, 5, "Amah-amahan (makanan) sampi (sapi) adalah …", "padang (rumput)", ["be (ikan)", "balung (tulang)", "nasi"], "Sapi makan rumput = padang.", "🐄")
B3(2, 5, "Meong demen ngamah (kucing suka makan) …", "be (ikan)", ["padang (rumput)", "jagung", "don (daun)"], "Kucing suka ikan.", "🐟")
B3(3, 5, "Siap ngamah (ayam makan) …", "jagung lan dedak", ["balung", "padang", "be"], "Ayam diberi jagung dan dedak.", "🌽")
B3(3, 5, "Cara ngubuh (memelihara) buron sane becik adalah …", "maang amah lan yeh (memberi makan dan minum)", ["nyakitin (menyakiti)", "ngutang (membuang)", "tusing maang amah (tidak memberi makan)"], "Hewan peliharaan diberi makan, minum, kandang bersih, dan disayangi.")
B3(1, 5, "Bagian tumbuhan yang ada di dalam tanah disebut …", "akah", ["don", "bunga", "buah"], "Akah = akar.", "🌱")
B3(1, 5, "\"Don\" artinya …", "daun", ["akar", "batang", "buah"], "Don = daun.", "🍃", **ID)
B3(2, 5, "Bahasa Bali dari \"bunga\" adalah …", "bunga / bungan", ["don", "akah", "carang"], "Bunga = bunga.", "🌺")
B3(2, 5, "\"Carang\" artinya …", "cabang / ranting", ["akar", "daun", "biji"], "Carang = cabang.", **ID)
B3(3, 5, "Pahan entik-entikan (bagian tumbuhan) yang bisa dimakan, misalnya mangga, adalah …", "buah", ["akah", "carang", "don kering"], "Buah mangga bisa dimakan.", "🥭")
B3(3, 5, "Urutan bagian tumbuhan dari bawah ke atas adalah …", "akah – batang – carang – don", ["don – akah – batang – carang", "carang – akah – don – batang", "batang – don – akah – carang"], "Akar di bawah, lalu batang, cabang, daun.")
I(3, "bahasa_bali", 1, 5, "Bahasa Bali dari \"akar\" adalah …", "akah", "Akar = akah.")
I(3, "bahasa_bali", 2, 5, "Bahasa Bali dari \"daun\" adalah …", "don", "Daun = don.")
I(3, "bahasa_bali", 2, 5, "Bahasa Bali dari \"kucing\" adalah …", "meong", "Kucing = meong.")
U(3, "bahasa_bali", 5, "Sebutkan tiga buron (hewan) dalam bahasa Bali beserta amah-amahannya!", "Contoh: sampi ngamah padang, meong ngamah be, siap ngamah jagung, cicing ngamah balung.", ["sampi", "meong", "siap", "cicing", "padang", "be", "jagung"])
U(3, "bahasa_bali", 5, "Sebutkan pahan entik-entikan (bagian tumbuhan) dalam bahasa Bali!", "Akah (akar), batang, carang (cabang), don (daun), bunga, buah.", ["akah", "batang", "carang", "don", "bunga", "buah"])

# ---- Informatika kelas 3 · TP 1 berpikir komputasional (Bab 2), TP 3 mengetik 10 jari (Bab 2)
T3 = lambda *a, **k: M(3, "tik", *a, **k)
T3(1, 2, "Saat mengetik 10 jari, jari telunjuk kiri diletakkan di huruf …", "F", ["J", "A", "Spasi"], "Telunjuk kiri di F, telunjuk kanan di J (ada tonjolan kecil).")
T3(1, 2, "Saat mengetik 10 jari, jari telunjuk kanan diletakkan di huruf …", "J", ["F", "K", "L"], "Telunjuk kanan di J.")
T3(2, 2, "Tombol spasi ditekan dengan …", "ibu jari", ["kelingking", "telunjuk", "jari manis"], "Ibu jari menekan spasi.")
T3(2, 2, "Baris huruf A S D F J K L disebut baris …", "dasar (home row)", ["atas", "angka", "bawah"], "Jari selalu kembali ke baris dasar.")
T3(3, 2, "Huruf F dan J memiliki tonjolan kecil agar …", "jari bisa menemukan posisi tanpa melihat", ["keyboard lebih berat", "huruf lebih besar", "keyboard menyala"], "Tonjolan membantu jari kembali ke posisi dasar.")
T3(1, 2, "Memecah masalah besar menjadi bagian-bagian kecil adalah bagian dari berpikir …", "komputasional", ["malas", "cepat", "acak"], "Berpikir komputasional: memecah masalah, mengenali pola, membuat langkah (algoritma).")
T3(2, 2, "2, 4, 6, 8, … Bilangan berikutnya adalah …", "10", ["9", "12", "11"], "Polanya ditambah 2 (mengenali pola).")
T3(2, 2, "Urutan langkah yang jelas untuk menyelesaikan masalah disebut …", "algoritma", ["pola", "data", "monitor"], "Algoritma = urutan langkah.")
T3(3, 2, "Langkah membuat teh: (1) aduk (2) tuang air panas (3) masukkan teh dan gula ke gelas. Urutan yang benar …", "3 – 2 – 1", ["1 – 2 – 3", "2 – 3 – 1", "2 – 1 – 3"], "Masukkan teh & gula, tuang air panas, lalu aduk.", **ID)
I(3, "tik", 2, 2, "Jari telunjuk kiri pada mengetik 10 jari diletakkan di huruf …", "F", "Telunjuk kiri di F.")
U(3, "tik", 2, "Apa saja langkah berpikir komputasional? Sebutkan dua!", "Memecah masalah menjadi bagian kecil (dekomposisi), mengenali pola, membuat langkah-langkah/algoritma, fokus pada hal penting (abstraksi).", ["memecah", "pola", "algoritma", "langkah"])

for g in (1, 3):
    json.dump(OUT[g], open(f"data/_sumber/kelas{g}_tp.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"kelas {g}:", {k: len(v) for k, v in OUT[g].items()})

f = "data/kelas1/matematika.json"
d = json.load(open(f, encoding="utf-8"))
d["questions"] = [q for q in d["questions"] if not q.get("tp")] + MATH
for i, q in enumerate(d["questions"]): q["id"] = f"k1-matematika-{i+1:03d}"
json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("matematika kelas 1 +", len(MATH))
