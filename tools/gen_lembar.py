"""Soal dari LEMBAR SOAL SEKOLAH yang sudah dibuat ulang jadi PDF (buku/_sumber_soal/buat_soal_*.py), lengkap dengan kunci jawaban.
Kelas 1 → data/_sumber/kelas1_lembar.json · Kelas 3 → data/_sumber/kelas3_lembar.json (dibaca tools/build_bank.py)
Matematika kelas 1 & 3 ditempel langsung ke data/kelasN/matematika.json (ditandai "lembar": true).
Soal yang sudah ada di bank (pertanyaan + jawaban sama/mirip) otomatis dilewati supaya tidak dobel.
Lembar ini tidak punya kunci, jadi kuncinya disusun dari materi; pilihan ke-4 ditambahkan karena aplikasi memakai 4 pilihan.
Jalankan: python3 tools/gen_tp.py && python3 tools/gen_lembar.py && python3 tools/build_bank.py"""
import json, re, difflib, os

OUT = {1: {}, 3: {}}
MATH = {1: [], 3: []}
def _add(g, s, d):
    d["lembar"] = True
    (MATH[g] if s == "matematika" else OUT[g].setdefault(s, [])).append(d)
def M(g, s, lvl, ch, q, right, wrong, ex=None, img=None, **kw):
    assert len(wrong) == 3 and len(set([right] + wrong)) == 4, q
    d = {"level": lvl, "ch": ch, "q": q, "choices": [right] + wrong, "answer": 0, "explain": ex or f"Jawabannya: {right}."}
    if img: d.update(img=img, imgSpeak="")
    d.update(kw); _add(g, s, d)
def I(g, s, lvl, ch, q, ans, ex=None, img=None):
    alts = ans.split(";")
    d = {"level": lvl, "ch": ch, "type": "input", "q": q, "answer": alts[0], "accept": alts[1:], "explain": ex or f"Jawabannya: {alts[0]}."}
    if img: d.update(img=img, imgSpeak="")
    _add(g, s, d)
def U(g, s, ch, q, ans, kws):
    _add(g, s, {"level": 3, "ch": ch, "type": "uraian", "q": q, "answer": ans, "keywords": kws})
ID = {"choiceLang": "id"}

# =====================================================================================
# KELAS 1 · BAHASA INDONESIA  (Bab 1 huruf & bunyi · Bab 2 suku kata & permainan · Bab 3 Awas Kuman · Bab 4 Aku Bisa)
# =====================================================================================
BI = lambda *a, **k: M(1, "bahasa_indonesia", *a, **k)
BII = lambda *a, **k: I(1, "bahasa_indonesia", *a, **k)
# Penilaian Sumatif 1
BI(1, 2, "Suku kata \"bu\" terdapat pada gambar …", "📚 buku", ["⚽ bola", "🐖 babi", "🍌 pisang"], "bu-ku.", "⚽ 🐖 📚")
BI(1, 1, "Penulisan huruf kapital b yang benar adalah …", "B", ["D", "P", "b"], "Huruf kapital b = B.")
BI(1, 1, "\"Kukuruyuk\" termasuk suara …", "ayam jantan", ["ayam betina", "bebek", "kucing"], "Ayam jantan berkokok kukuruyuk.", "🐓")
BI(1, 1, "Yang pertama kali kita sebutkan saat berkenalan adalah …", "nama", ["alamat", "umur", "hobi"], "Berkenalan: sebutkan nama dulu.")
BI(2, 2, "Huruf u – b – a – t disusun menjadi nama benda yang diawali huruf \"b\", yaitu …", "batu", ["bola", "ban", "buku"], "b-a-t-u = batu.")
BI(1, 2, "Suku kata dari kata \"boneka\" adalah …", "bo-ne-ka", ["bon-e-ka", "bone-ka", "b-o-ne-ka"], "bo-ne-ka (3 suku kata).", "🪆")
BI(2, 4, "Sapi memiliki kaki empat. Sapi makan rumput. Warna kulitnya cokelat, putih, dan hitam. Suara sapi \"mooh\".\nMakanan sapi adalah …", "rumput", ["cokelat, putih, dan hitam", "empat", "jagung"], "\"Sapi makan rumput.\"", "🐄")
BI(3, 4, "(1) Letakkan pensil di antara ibu jari dan telunjuk.\n(2) Posisi badan ketika duduk harus tegak.\n(3) Ujung pensil dipegang dengan tiga jari.\nCara MEMEGANG pensil yang benar ditunjukkan nomor …", "1 dan 3", ["1 dan 2", "2 dan 3", "hanya 2"], "Nomor 2 tentang cara duduk, bukan cara memegang pensil.", "✏️")
BI(1, 2, "Suku kata dirangkai menjadi …", "kata", ["huruf", "kalimat", "angka"], "Huruf → suku kata → kata → kalimat.")
BI(1, 1, "Huruf besar disebut juga huruf …", "kapital", ["vokal", "konsonan", "kecil"], "Huruf besar = huruf kapital.")
# Penilaian Sumatif 2
BI(1, 2, "Permainan yang sudah ada sejak dahulu disebut permainan …", "tradisional", ["modern", "baru", "online"], "Permainan tradisional diwariskan turun-temurun.")
BI(1, 2, "Anak-anak melompat dengan satu kaki di kotak-kotak bernomor. Mereka sedang bermain …", "engklek", ["lompat tali", "egrang", "congklak"], "Engklek = melompat di kotak dengan satu kaki.", "🦶🔢")
BI(1, 2, "Permainan yang menggunakan biji dan papan, yaitu …", "congklak", ["egrang", "lompat tali", "engklek"], "Congklak: biji + papan berlubang.")
BI(2, 2, "1. Saat bermain kita harus adil.\n2. Saat bermain kita boleh curang.\n3. Saat bermain kita harus tertib.\nBermain yang baik ditunjukkan oleh nomor …", "1 dan 3", ["1 dan 2", "2 dan 3", "hanya 2"], "Curang tidak baik.")
BI(2, 2, "Pemenggalan suku kata \"cacing\" yang tepat adalah …", "ca-cing", ["cac-ing", "ca-ci-ng", "c-acing"], "ca-cing.", "🪱")
BI(1, 2, "Kata \"halaman\" dimulai dengan suku kata …", "ha", ["ca", "ka", "la"], "ha-la-man.")
BI(1, 2, "Kata yang berawalan suku kata \"ci\" adalah …", "cicak", ["cacing", "hutan", "cokelat"], "ci-cak.", "🦎")
BI(2, 2, "Kata \"ha-ri-mau\" memiliki … suku kata.", "3", ["1", "2", "4"], "ha · ri · mau = 3.", "🐯", **ID)
BI(2, 4, "\"Siapa nama ibumu (…)\" Tanda baca yang tepat adalah tanda …", "tanya (?)", ["titik (.)", "koma (,)", "seru (!)"], "Kalimat tanya diakhiri tanda tanya.")
BI(1, 4, "Supaya mahir, kita harus berlatih …", "terus-menerus", ["satu kali saja", "jarang-jarang", "kalau ingat saja"], "Rajin berlatih membuat kita mahir.")
# Penilaian Sumatif 3
BI(1, 3, "Aldo pulang dengan tubuh kotor karena terjatuh di kubangan. Yang seharusnya dilakukan Aldo adalah …", "mandi", ["makan", "belajar", "tidur"], "Badan kotor → mandi.", "🛁")
BI(1, 3, "Malas menggosok gigi mengakibatkan gigi …", "berlubang", ["kuat", "bersih", "putih"], "Kuman membuat gigi berlubang.", "🦷")
BI(1, 3, "Makhluk hidup kecil yang tidak dapat dilihat mata disebut …", "kuman", ["kuku", "kuda", "kupu-kupu"], "Kuman sangat kecil.", "🦠")
BI(2, 3, "1. Menggosok gigi sebelum tidur\n2. Mandi sehari 2 kali\n3. Main hujan-hujanan\nKebiasaan yang baik ditunjukkan oleh nomor …", "1 dan 2", ["1 dan 3", "2 dan 3", "hanya 3"], "Main hujan-hujanan bisa membuat sakit.")
BI(1, 3, "Sungai itu penuh sampah botol, plastik, dan kaleng. Kondisi sungai itu …", "kotor", ["rapi", "bersih", "jernih"], "Banyak sampah = kotor.", "🏞️🥤🛍️🥫")
BI(2, 3, "Ada teman membuang sampah ke sungai. Sikap yang seharusnya kita lakukan adalah …", "menegur dan membersihkan", ["diam saja dan ikut membuang sampah", "mengabaikan", "bermain di sungai itu"], "Tegur dengan sopan dan ikut membersihkan.")
BI(1, 2, "Suku kata pertama pada kata \"kemarin\" adalah …", "ke", ["ka", "ki", "ko"], "ke-ma-rin.")
BI(1, 1, "Nama hewan pada gambar adalah …", "kuda nil", ["kucing", "kuda", "kura-kura"], "Itu kuda nil.", "🦛")
BI(2, 1, "Huruf vokal pada kata \"keledai\" adalah …", "e, a, i", ["k, l, d", "l, d, i", "k, e, l"], "k-E-l-E-d-A-I → vokalnya e, a, i.")
BI(2, 2, "Cara membaca suku kata \"katak\" adalah …", "ka-tak", ["k-atak", "kat-ak", "ka-ta-k"], "ka-tak.", "🐸")
# Penilaian Sumatif 4
BI(1, 1, "Hewan yang diawali huruf \"l\" adalah …", "🪰 lalat", ["🦎 cicak", "🐍 ular", "🐈 kucing"], "l-a-l-a-t.")
BI(1, 4, "Gerakan yang dilakukan saat bermain engklek adalah …", "melompat", ["berlari", "berjalan", "merayap"], "Engklek = melompat.")
BI(1, 4, "Gerakan yang biasa kamu lakukan untuk berpindah tempat adalah …", "berjalan", ["melata", "terbang", "merayap"], "Kita berjalan dengan kaki.", "🚶")
BI(1, 4, "Hewan yang bergerak dengan cara melompat adalah …", "kodok", ["burung", "ikan", "ular"], "Kodok melompat.", "🐸")
BI(3, 4, "1. Berjalan  2. Melompat  3. Melata  4. Berlari  5. Terbang\nGerakan yang bisa kamu lakukan adalah nomor …", "1, 2, dan 4", ["1, 3, dan 5", "2, 3, dan 5", "3 dan 5"], "Manusia tidak bisa melata dan terbang.")
BI(2, 1, "Kalimat yang terdapat huruf \"l\" adalah …", "Kakak lari pagi.", ["Adik senang.", "Ayah potong rumput.", "Ibu masak nasi."], "La-ri ada huruf l.")
BI(2, 2, "Rangkaian suku kata dari \"berlari\" adalah …", "ber-la-ri", ["be-r-la-ri", "ber-lari", "berla-ri"], "ber-la-ri.")
BI(1, 4, "Gerakan yang dilakukan Doni pada gambar adalah …", "berenang", ["berkuda", "melompat", "terbang"], "Doni berenang.", "🏊")
BI(2, 4, "Cara cicak bergerak adalah …", "merayap", ["terbang", "berenang", "melompat"], "Cicak merayap di dinding.", "🦎")
BI(1, 1, "Huruf kapital dari \"l\" adalah …", "L", ["K", "I", "J"], "l kecil → L besar.")
BII(2, 2, "Nama hewan yang berawalan suku kata la- adalah …", "lalat;laba-laba;landak;lalat buah;lele", "Contoh: la-lat, la-ba-la-ba, lan-dak.")
BII(2, 2, "Kata \"melompat\" terdiri dari … suku kata.", "3;tiga", "me-lom-pat = 3.")
BII(3, 1, "Huruf vokal dari kata \"berlari\" adalah …", "e, a, i;e a i;eai;e,a,i", "b-E-r-l-A-r-I.")
# Latihan huruf dan suku kata
BI(1, 1, "Huruf kedua dalam abjad adalah huruf …", "b", ["d", "a", "c"], "a, b, c … → b.")
BI(1, 2, "Rangkaian huruf b-a-l-o-n membentuk kata …", "balon", ["bola", "bolan", "label"], "b-a-l-o-n = balon.", "🎈")
BI(2, 2, "Nama hewan yang berawalan suku kata be- adalah …", "beruang", ["burung", "kucing", "ayam"], "be-ru-ang.", "🐻")
BI(1, 2, "Ibu suka makan belimbing. Kata \"belimbing\" diawali suku kata …", "be", ["ba", "bi", "bel"], "be-lim-bing.")
BI(2, 2, "Pemisahan suku kata yang benar dari kata \"bulan\" adalah …", "bu-lan", ["bul-an", "b-ulan", "bula-n"], "bu-lan.", "🌙")
BI(1, 1, "Nama benda pada gambar adalah …", "bintang", ["binatang", "bulan", "bunga"], "Itu bintang.", "⭐")
BI(1, 1, "Suara hewan pada gambar adalah …", "kwek kwek", ["krok krok", "kukuruyuk", "meong"], "Bebek: kwek kwek.", "🦆")
BI(2, 1, "\"Byur … byur … byur\" adalah bunyi …", "ombak", ["angin", "ayam", "kereta api"], "Ombak berbunyi byur.", "🌊")
BI(2, 1, "\"Petok petok\" adalah suara ayam …", "betina", ["jantan", "kecil sekali", "jago"], "Ayam betina berkotek petok petok.", "🐔")
# LKPD TP 1.6 suku kata ha–ho, ca–co
for w, s, wr in [("hari", "ha", ["hi", "hu"]), ("hidung", "hi", ["ha", "ho"]), ("hujan", "hu", ["he", "ho"]), ("hobi", "ho", ["ha", "he"]),
                 ("cabai", "ca", ["ci", "cu"]), ("cicak", "ci", ["ce", "co"]), ("celana", "ce", ["ca", "ci"]), ("coba", "co", ["cu", "ce"])]:
    BI(1, 2, f"Suku kata awal pada kata \"{w}\" adalah …", s, wr + ["ka"], f"{w}: {s}-…")
BI(2, 2, "Kata yang diawali suku kata \"he\" adalah …", "hewan", ["hati", "hujan", "hobi"], "he-wan.")
BI(2, 2, "Kata yang diawali suku kata \"cu\" adalah …", "cuci", ["celana", "coba", "cicak"], "cu-ci.")
# Latihan TP 1.4 permainan tradisional
BI(1, 2, "Permainan tradisional biasanya berasal dari …", "daerah", ["luar angkasa", "televisi", "HP"], "Setiap daerah punya permainan tradisional.")
BI(1, 2, "Contoh permainan tradisional adalah …", "congklak", ["mobile legend", "game di HP", "video kartun"], "Congklak = permainan tradisional.")
BI(1, 2, "Permainan engklek dimainkan dengan cara …", "melompat pada kotak", ["berenang", "melempar bola", "duduk diam"], "Engklek: melompat pada kotak-kotak.")
BI(1, 2, "Congklak dimainkan menggunakan …", "biji dan papan congklak", ["tali", "bola", "layang-layang"], "Congklak: biji + papan.")
BI(2, 2, "Bermain permainan tradisional bersama teman membuat kita belajar …", "kerja sama", ["bertengkar", "curang", "sombong"], "Bermain bersama melatih kerja sama.")
BI(2, 2, "Permainan tradisional adalah permainan yang diwariskan secara …", "turun-temurun", ["punah", "online", "diam-diam"], "Diwariskan dari orang tua ke anak = turun-temurun.")
BI(2, 2, "Permainan tradisional yang menggunakan papan berlubang adalah …", "congklak", ["gobak sodor", "engklek", "petak umpet"], "Papan congklak berlubang.")
BI(1, 2, "Permainan yang dilakukan dengan melompat menggunakan satu kaki disebut …", "engklek", ["congklak", "kelereng", "layang-layang"], "Engklek.")
BI(2, 2, "Saat bermain bersama teman, kita harus menaati … permainan.", "aturan", ["orang tua", "hadiah", "lawan"], "Ikuti aturan permainan.")
BI(1, 2, "Setelah selesai bermain, kita sebaiknya … alat permainan.", "merapikan", ["membuang", "merusak", "menyembunyikan"], "Rapikan kembali mainan.")

# =====================================================================================
# KELAS 1 · MATEMATIKA  (Bab 1 membilang · Bab 2 penjumlahan · Bab 3 pengurangan · Bab 4 bentuk)
# =====================================================================================
MA = lambda *a, **k: M(1, "matematika", *a, **k)
MAI = lambda *a, **k: I(1, "matematika", *a, **k)
# Penilaian harian bilangan
MA(1, 1, "Lambang bilangan enam adalah …", "6", ["3", "5", "9"], "Enam = 6.")
MA(2, 1, "Barisan bilangan 10, 9, 8, 7, 6, 5 jika dihitung MAJU menjadi …", "5, 6, 7, 8, 9, 10", ["1, 2, 3, 4, 5, 6", "6, 5, 4, 3, 2, 1", "10, 9, 8, 7, 6, 5"], "Maju = dari kecil ke besar.")
MA(2, 1, "Ada 5 bola dan 6 buku. Banyak bola … daripada buku.", "lebih sedikit", ["lebih banyak", "sama banyak", "sama dengan"], "5 lebih sedikit dari 6.", "⚽⚽⚽⚽⚽ 📕📕📕📕📕📕")
MA(1, 1, "10 … 8. Perbandingan yang benar adalah …", "lebih dari", ["kurang dari", "sama dengan", "sebelum"], "10 lebih besar dari 8.")
MA(1, 1, "5, 6, 7, … Angka yang tepat untuk melengkapi titik-titik adalah …", "8", ["9", "7", "4"], "Sesudah 7 adalah 8.", "🐛")
MA(1, 1, "Bilangan sebelum angka 5 adalah …", "4", ["7", "6", "3"], "4, 5 → sebelum 5 adalah 4.")
MA(1, 1, "Bilangan sesudah angka 7 adalah …", "8", ["5", "6", "9"], "7, 8 → sesudah 7 adalah 8.")
MA(2, 3, "Selisih bilangan 8 dan 4 adalah …", "4", ["3", "5", "12"], "8 − 4 = 4.")
MA(1, 2, "Jumlah jari pada kedua tangan kita adalah …", "10", ["5", "15", "8"], "5 + 5 = 10.", "🖐️🖐️")
MA(2, 3, "Pasangan bilangan: 7 dipecah menjadi 2 dan … (7 − 2 = …)", "5", ["10", "15", "9"], "7 − 2 = 5.")
# Penilaian harian 1
MA(1, 1, "Lambang bilangan empat adalah …", "4", ["5", "3", "6"], "Empat = 4.")
MA(2, 1, "Bilangan 5, 2, 3, 4 diurutkan MAJU menjadi …", "2 – 3 – 4 – 5", ["5 – 4 – 3 – 2", "4 – 3 – 5 – 2", "2 – 4 – 3 – 5"], "Maju: dari yang paling kecil.")
MA(1, 1, "Jumlah ayam ada … ekor.", "8", ["6", "7", "9"], "Hitung: 8 ekor.", "🐔🐔🐔🐔🐔🐔🐔🐔")
MA(1, 1, "Ada 5 kue dan 3 permen. Kue … daripada permen.", "lebih banyak", ["lebih sedikit", "sama banyak", "kurang"], "5 lebih banyak dari 3.", "🧁🧁🧁🧁🧁 🍬🍬🍬")
MA(1, 1, "Kelompok hewan yang banyaknya LIMA adalah …", "🐢🐢🐢🐢🐢", ["🐐🐐🐐🐐", "🐓🐓", "🐟🐟🐟🐟🐟🐟"], "Hitung: 5 kura-kura.")
MA(1, 1, "Bilangan sebelum angka 8 adalah …", "7", ["4", "6", "9"], "7, 8.")
MA(1, 1, "Bilangan sesudah angka 4 adalah …", "5", ["7", "6", "3"], "4, 5.")
MA(2, 1, "Aku berada di angka 9. Aku mundur tiga langkah ke kiri. Sekarang aku di angka …", "6", ["8", "7", "12"], "9 − 3 = 6.")
MA(2, 2, "Pasangan bilangan: 8 = 5 + … Bilangan yang tepat adalah …", "3", ["5", "8", "13"], "5 + 3 = 8.")
# Sumatif 2 penjumlahan
MA(1, 2, "Operasi penjumlahan 3 + 6 dibaca …", "tiga ditambah enam", ["tiga ditambah lima", "tiga ditambah empat", "tiga dikurangi enam"], "+ dibaca ditambah.")
MA(1, 2, "🦆 + 🦆🦆 = … Kalimat penjumlahannya adalah …", "1 + 2", ["1 + 1", "1 + 3", "2 + 2"], "1 bebek + 2 bebek.")
MA(1, 2, "Robin punya 3 mangga. Ibu memberi 2 mangga lagi. Mangga Robin sekarang …", "🥭🥭🥭🥭🥭", ["🥭🥭🥭", "🥭🥭🥭🥭", "🥭🥭"], "3 + 2 = 5.")
MA(2, 2, "Aku berada di angka 6. Aku maju 4 langkah ke kanan. Sekarang aku di angka …", "10", ["9", "8", "2"], "6 + 4 = 10.")
MA(1, 2, "Aku berada di angka 4. Aku maju 2 langkah ke kanan. Sekarang aku di angka …", "6", ["7", "8", "2"], "4 + 2 = 6.")
MA(2, 2, "Ada 4 mobil merah dan 4 mobil putih. Jumlah semua mobil …", "4 + 4 = 8", ["4 + 3 = 8", "4 + 5 = 8", "4 − 4 = 0"], "4 + 4 = 8.", "🚗🚗🚗🚗 🚙🚙🚙🚙")
MA(2, 2, "Pasangan bilangan 4 dan 3 jika digabung menjadi …", "7", ["5", "8", "1"], "4 + 3 = 7.")
MA(2, 2, "Pasangan bilangan yang jumlahnya 8 adalah …", "3 + 5", ["2 + 5", "4 + 5", "4 + 3"], "3 + 5 = 8.")
MA(2, 2, "Ada 2 anjing cokelat dan 4 anjing putih. Banyak semua anjing ada … ekor.", "6", ["4", "5", "2"], "2 + 4 = 6.", "🐕🐕 🐩🐩🐩🐩")
MA(3, 2, "🦋🦋🦋🦋 | 🦋🦋🦋🦋 Bentuk penjumlahan berulang yang sesuai adalah …", "4 + 4", ["3 + 3", "2 + 2", "4 + 2"], "Dua kelompok berisi 4.")
# Sumatif 3 pengurangan
MA(1, 3, "Pengurangan artinya mengambil sebagian benda sehingga jumlahnya menjadi …", "berkurang", ["bertambah", "sama banyak", "dua kali"], "Diambil → berkurang.")
MA(1, 3, "Simbol pengurangan adalah …", "−", ["+", "=", "×"], "− dibaca dikurangi.")
MA(2, 3, "\"Lima dikurangi tiga sama dengan dua.\" Operasi pengurangan yang benar adalah …", "5 − 3 = 2", ["5 − 2 = 3", "5 − 1 = 4", "5 + 3 = 8"], "5 − 3 = 2.")
MA(1, 3, "Hasil dari 8 − 4 adalah …", "4", ["3", "2", "12"], "8 − 4 = 4.")
MA(2, 3, "Aku berada di angka 10. Aku mundur 2 langkah ke kiri. Sekarang aku di angka …", "8", ["6", "7", "12"], "10 − 2 = 8.")
MA(3, 3, "Ada 10 mangga. 4 mangga busuk. Operasi pengurangan untuk menghitung mangga yang masih baik adalah …", "10 − 4 = 6", ["10 − 5 = 5", "10 − 3 = 7", "10 + 4 = 14"], "10 − 4 = 6.", "🥭🥭🥭🥭🥭🥭🥭🥭🥭🥭")
MA(2, 3, "Pasangan bilangan: 9 = 5 + … Bilangan yang tepat adalah …", "4", ["3", "2", "14"], "9 − 5 = 4.")
MA(2, 3, "Nesya punya 7 jeruk. Dimakan ibu 1 buah. Sisa jeruk Nesya …", "🍊🍊🍊🍊🍊🍊", ["🍊🍊🍊🍊🍊", "🍊🍊🍊🍊🍊🍊🍊", "🍊🍊🍊🍊🍊🍊🍊🍊"], "7 − 1 = 6.")
MA(3, 3, "8 + 2 = 10. Hubungannya dengan pengurangan adalah …", "10 − 2 = 8", ["10 − 8 = 8", "8 − 2 = 10", "2 − 8 = 10"], "Pengurangan kebalikan penjumlahan.")
MA(2, 3, "Jika 6 + 3 = 9, maka 9 − 3 = …", "6", ["4", "5", "3"], "6 + 3 = 9 → 9 − 3 = 6.")
# Sumatif 4 bangun datar
MA(1, 4, "Nama bentuk bangun pada gambar adalah …", "lingkaran", ["segi empat", "segitiga", "bintang"], "Bentuk bulat = lingkaran.", "⭕")
MA(1, 4, "Benda yang berbentuk segi empat adalah …", "pintu", ["roda", "tenda", "bola"], "Pintu berbentuk segi empat.", "🚪")
MA(2, 4, "Segitiga memiliki …", "3 sisi dan 3 sudut", ["2 sisi dan 2 sudut", "4 sisi dan 4 sudut", "tidak punya sudut"], "Segitiga: 3 sisi, 3 sudut.", "🔺")
MA(2, 4, "Rani ingin membuat matahari dengan bentuk yang bergaris lengkung dan tidak memiliki sudut. Bentuk yang tepat adalah …", "lingkaran", ["segitiga", "segi empat", "persegi panjang"], "Lingkaran tidak punya sudut.", "☀️")
MA(1, 4, "Benda yang berwarna merah adalah …", "🍎🍅", ["🍊🍌", "🥕🍆", "🥦🥒"], "Apel dan tomat merah.")
MA(2, 4, "1) Bola  2) Kelereng  3) Buku\nBenda yang berbentuk bulat adalah …", "1 dan 2", ["2 dan 3", "1 dan 3", "hanya 3"], "Buku berbentuk segi empat.")
MA(3, 4, "🟨 🔺 🟦 Beni mengelompokkan benda berdasarkan BENTUK. Yang dikelompokkan bersama adalah …", "segi empat kuning dan segi empat biru", ["segi empat kuning dan segitiga merah", "segitiga merah dan segi empat biru", "semua berbeda kelompok"], "Keduanya segi empat.")
MA(3, 4, "Rina menyatukan 2 segitiga sehingga membentuk gambar rumah. Kegiatan Rina disebut …", "menyusun bentuk", ["mengelompokkan benda", "mengurai bentuk", "mengurangi bentuk"], "Menyatukan = menyusun.")
MA(3, 4, "Budi memotong sebuah segi empat menjadi 2 segitiga. Kegiatan Budi disebut …", "mengurai bentuk", ["mengelompokkan benda", "menyusun bentuk", "menjumlahkan bentuk"], "Memecah = mengurai.")
MA(2, 4, "Bangunan pada gambar terbentuk dari …", "segitiga dan segi empat", ["segitiga dan lingkaran", "segi empat dan lingkaran", "dua lingkaran"], "Atap segitiga, badan segi empat.", "🏠")
MAI(1, 4, "Bangun yang memiliki 3 sisi lurus disebut …", "segitiga;segi tiga", "Segitiga.")
MAI(1, 4, "Bentuk roda sepeda adalah …", "lingkaran", "Roda = lingkaran.", "🛞")
MAI(2, 4, "Bentuk dari buku dan pintu adalah …", "segi empat;persegi panjang;persegi;segiempat", "Segi empat.")
MAI(2, 4, "Apel merah dan tomat merah dapat dikelompokkan berdasarkan …", "warna", "Sama-sama merah.")
# Latihan bilangan (isian)
MAI(1, 1, "Banyak ayam pada gambar ada … ekor.", "5;lima", "5 ekor.", "🐔🐔🐔🐔🐔")
MAI(1, 1, "Lambang bilangan 8 dibaca …", "delapan", "8 = delapan.")
MAI(1, 1, "Sembilan, lambang bilangannya …", "9", "Sembilan = 9.")
MAI(1, 1, "Satu angka sebelum angka 7 adalah …", "6", "6, 7.")
MAI(1, 1, "1, 2, 3, 4, …, 6. Angka yang tepat untuk mengisi titik-titik adalah …", "5", "4, 5, 6.")
MAI(2, 1, "Menghitung mundur dimulai dari angka yang paling …", "besar", "10, 9, 8 … dari yang besar.")
MAI(2, 1, "10, 9, 8, …, 6. Angka yang tepat untuk mengisi titik-titik adalah …", "7", "Mundur: 8, 7, 6.")
MAI(2, 1, "Ada 6 burung dan 8 kelinci. Jumlah burung lebih … dari kelinci.", "sedikit", "6 lebih sedikit dari 8.", "🐦🐦🐦🐦🐦🐦 🐇🐇🐇🐇🐇🐇🐇🐇")
MAI(2, 1, "Putu punya 6 kelereng, Made punya 6 kelereng. Kelereng Putu … dengan kelereng Made.", "sama banyak;sama", "6 = 6.")
MAI(2, 3, "Aku berada di angka 10. Aku mundur 3 langkah. Sekarang aku di angka …", "7", "10 − 3 = 7.")
# Penjumlahan dengan garis bilangan
for a, b in [(2, 3), (3, 1), (1, 8), (5, 5), (4, 2), (3, 4), (9, 1), (2, 2), (1, 4), (3, 7)]:
    MAI(1, 2, f"Pakai garis bilangan: mulai di {a}, maju {b} langkah. {a} + {b} = …", str(a + b), f"{a} maju {b} langkah → {a + b}.")
# TP 1.4 soal cerita
for t, a, b, benda in [("Siti memiliki 3 buah apel. Ibu memberikan 2 buah apel lagi.", 3, 2, "apel"),
                       ("Beni mempunyai 4 bola. Ayah membelikan 3 bola lagi.", 4, 3, "bola"),
                       ("Ibu memetik 3 buah tomat. Dini memetik 4 buah tomat.", 3, 4, "tomat"),
                       ("Raka memiliki 3 kelereng. Ia mendapat 5 kelereng dari kakaknya.", 3, 5, "kelereng"),
                       ("Bagas mempunyai 3 bola. Ayah membelikan 6 bola lagi.", 3, 6, "bola")]:
    MAI(2, 2, f"{t} Berapa jumlah {benda} semuanya?", str(a + b), f"Kalimat matematika: {a} + {b} = {a + b}.")

# =====================================================================================
# KELAS 1 · BAHASA INGGRIS  (Bab 1 greetings & names · Bab 2 numbers & classroom · Bab 3 colors, shapes)
# =====================================================================================
E = lambda *a, **k: M(1, "bahasa_inggris", *a, **k)
E(1, 1, "Tia: \"How are you?\"\nLisa: \"…\"", "I am fine, thank you.", ["How do you do?", "How are you?", "Good night."], "How are you? → I am fine.")
E(2, 1, "Siang hari kamu bertemu teman. We say …", "Good afternoon", ["Good bye", "Good evening", "Good night"], "Siang – sore = Good afternoon.", "☀️🌳")
E(2, 1, "Dad: \"Good …, son!\"  Rio: \"Good night, Dad!\"", "night", ["evening", "morning", "afternoon"], "Mau tidur → Good night.", "🛌")
E(1, 1, "Who is he? (RIO)", "He is Rio.", ["She is Rio.", "I am Rio.", "You are Rio."], "Laki-laki → he.", "👦")
E(1, 1, "Who is she? (CLOE)", "She is Cloe.", ["He is Cloe.", "I am Cloe.", "It is Cloe."], "Perempuan → she.", "👧")
E(1, 1, "\"Saya Andri\" in English is …", "I am Andri.", ["She is Andri.", "He is Andri.", "You are Andri."], "Saya = I am.")
E(2, 1, "\"Saya seorang murid\" in English is …", "I am a student.", ["I am a teacher.", "She is a student.", "He is a student."], "Murid = student.", "🧒🎒")
E(1, 1, "Agus: \"What is your name?\"\nTina: \"…\"", "My name is Tina.", ["Her name is Tina.", "His name is Tina.", "Your name is Tina."], "Namaku = my name.")
E(2, 1, "What is she?", "She is a teacher.", ["She is a tailor.", "She is a student.", "She is a doctor."], "Teacher = guru.", "👩‍🏫")
E(2, 1, "Rani: \"…\"\nDio: \"I am seven years old.\"", "How old are you?", ["How do you do?", "How are you?", "What is your name?"], "How old = berapa umur.")
E(1, 2, "Look at the picture! I have … books.", "four", ["one", "three", "five"], "Ada 4 buku.", "📕📗📘📙")
E(2, 2, "Ten minus three is …", "seven", ["four", "nine", "six"], "10 − 3 = 7.")
E(1, 2, "Look at the picture! My number is …", "five", ["three", "ten", "nine"], "5 = five.", "5️⃣")
E(2, 2, "What is the number before ten?", "nine", ["eight", "seven", "eleven"], "… 9, 10.")
E(2, 2, "What is the number after two?", "three", ["one", "four", "five"], "2, 3 …")
E(1, 2, "Look at the picture! My number is …", "nine", ["two", "five", "six"], "9 = nine.", "9️⃣")
E(2, 2, "How many dolls do you have?", "I have four dolls.", ["I have eight dolls.", "I have six dolls.", "I have two dolls."], "Ada 4 boneka.", "🧸🧸🧸🧸")
E(2, 2, "Look at the picture! My mother has …", "eight umbrellas", ["six umbrellas", "ten umbrellas", "four umbrellas"], "Ada 8 payung.", "☂️☂️☂️☂️☂️☂️☂️☂️")
E(2, 2, "\"Andre has three rulers.\" Gambar yang benar adalah …", "📏📏📏", ["📏📏📏📏📏", "📏📏", "✏️✏️✏️"], "Three = 3.", **ID)
E(1, 2, "Look at the picture! My number is …", "three", ["ten", "nine", "two"], "3 = three.", "3️⃣")
E(1, 2, "Look at the picture! My number is …", "ten", ["one", "seven", "six"], "10 = ten.", "🔟")
E(2, 2, "What is the number before three?", "two", ["four", "six", "one"], "2, 3.")
E(3, 2, "Ten minus one is …", "nine", ["seven", "eight", "ten"], "10 − 1 = 9.")
E(1, 2, "Look at the picture! My number is …", "seven", ["four", "five", "one"], "7 = seven.", "7️⃣")
E(2, 2, "How many rulers do you have?", "I have seven rulers.", ["I have four rulers.", "I have nine rulers.", "I have two rulers."], "Ada 7 penggaris.", "📏📏📏📏📏📏📏")
E(2, 2, "How many notebooks do you have?", "I have eight notebooks.", ["I have six notebooks.", "I have seven notebooks.", "I have three notebooks."], "Ada 8 buku tulis.", "📒📕📗📘📙📓📔📒")
E(1, 2, "Look at the picture! I have … scissors.", "five", ["one", "nine", "three"], "Ada 5 gunting.", "✂️✂️✂️✂️✂️")
E(1, 2, "Look at the picture! I have … clock in my house.", "one", ["nine", "ten", "two"], "Ada 1 jam.", "🕒")
# Formative assessment colors + Sumatif 3 colors & shapes
for pic, thing, col, wr in [("⬛", "the board", "black", ["white", "red"]), ("🍫", "the chocolate", "brown", ["green", "pink"]), ("🍌", "the banana", "yellow", ["blue", "purple"]),
                            ("🍇", "the bunch of grapes", "purple", ["orange", "white"]), ("🥕", "the carrot", "orange", ["purple", "black"]), ("🐘", "the elephant", "grey", ["yellow", "pink"]),
                            ("🥬", "the spinach", "green", ["red", "brown"]), ("🌊", "the sea", "blue", ["brown", "orange"])]:
    E(1, 3, f"What color is {thing}?", f"It is {col}.", [f"It is {w}." for w in wr] + ["It is a circle."], f"{thing.replace('the ', '').capitalize()} → {col}.", pic)
E(1, 3, "What color is the Indonesian flag?", "red and white", ["red and blue", "blue and white", "green and yellow"], "Merah putih = red and white.", "🇮🇩")
E(1, 3, "This is a sunflower. The color is …", "yellow", ["pink", "purple", "blue"], "Bunga matahari kuning.", "🌻")
E(2, 3, "The color of your grandmother's hair is …", "white", ["red", "green", "blue"], "Rambut nenek biasanya putih (uban).", "👵")
E(1, 3, "\"This is a green leaf.\" Gambar yang benar adalah …", "🍃", ["🌊", "🍫", "🍎"], "Green leaf = daun hijau.")
E(1, 3, "Look at the picture! This is a …", "circle", ["triangle", "square", "star"], "Bulat = circle.", "⚪")
E(2, 3, "\"There are three squares.\" Gambar yang benar adalah …", "🟥🟥🟥", ["🔺🔺🔺🔺", "⚪⚪", "🟥🟥"], "Three squares = 3 persegi.", **ID)
E(3, 3, "This is a blackboard. Its color is … and its shape is …", "black, rectangle", ["white, square", "brown, triangle", "red, circle"], "Papan tulis hitam berbentuk persegi panjang.", "⬛")
E(3, 3, "This is a traffic sign. It is a red triangle. Its color is … and its shape is …", "red, triangle", ["black, square", "white, oval", "blue, circle"], "Rambu segitiga merah.", "🔺")
E(1, 3, "\"Lonjong\" in English is …", "oval", ["square", "circle", "triangle"], "Lonjong = oval.", "🥚")

# =====================================================================================
# KELAS 1 · INFORMATIKA (tik)  (Bab 1 komputer & gawai · Bab 2 bagian komputer · Bab 3 mouse & keyboard · Bab 4 aturan · Bab 5 data, pola, algoritma)
# =====================================================================================
T = lambda *a, **k: M(1, "tik", *a, **k)
# Sumatif 1 + STS (berpikir komputasional, data, pola, algoritma)
T(1, 5, "Cara berpikir yang terstruktur dan logis disebut …", "berpikir komputasional", ["pola", "data", "mengacak"], "Berpikir komputasional = berpikir runtut dan logis.")
T(1, 5, "Sekumpulan informasi disebut …", "data", ["pola", "algoritma", "monitor"], "Data = kumpulan informasi/keterangan.")
T(1, 5, "Urutan langkah-langkah untuk menyelesaikan suatu masalah disebut …", "algoritma", ["mengurutkan", "mengelompokkan", "pola"], "Algoritma = urutan langkah.")
T(2, 5, "Mandi pagi adalah tugas besar. Salah satu tugas kecil dari mandi pagi adalah …", "menggosok gigi", ["memakai sepatu", "bermain bola", "menonton TV"], "Tugas besar diurai menjadi tugas kecil.", "🛁")
T(1, 5, "Sesuatu yang bentuk atau warnanya berulang dengan teratur disebut …", "pola", ["algoritma", "data", "berpikir komputasional"], "Pola = berulang teratur.")
T(2, 5, "1 – 2 – 3 – 4 – 5. Angka disusun dengan rapi. Ini contoh …", "mengurutkan data", ["mengacak data", "membandingkan data", "membuang data"], "Disusun dari kecil ke besar = mengurutkan.")
T(3, 5, "Edo ingin membuat teh manis.\n1. Tuang air panas\n2. Ambil gelas\n3. Masukkan gula\nUrutan algoritma yang benar adalah …", "2 – 3 – 1", ["1 – 2 – 3", "3 – 2 – 1", "1 – 3 – 2"], "Ambil gelas, masukkan gula, tuang air panas.", "🍵", **ID)
T(1, 5, "Bola Dio 🏀 besar, bola Tia ⚽ kecil. Perbedaannya adalah …", "Bola Dio lebih besar daripada bola Tia.", ["Bola Dio lebih kecil daripada bola Tia.", "Bola Dio sama besar dengan bola Tia.", "Bola Tia lebih besar daripada bola Dio."], "Membandingkan ukuran.")
T(1, 5, "Buku Made 📚 (1 tumpuk), buku Putu 📚📚 (2 tumpuk). Perbedaannya adalah …", "Buku Made lebih sedikit daripada buku Putu.", ["Buku Made lebih banyak daripada buku Putu.", "Buku Made sama banyak dengan buku Putu.", "Buku Putu lebih sedikit daripada buku Made."], "1 lebih sedikit dari 2.")
T(2, 5, "Menemukan perbedaan dari beberapa data disebut …", "membandingkan data", ["mengelompokkan data", "mengurutkan data", "menghapus data"], "Mencari beda = membandingkan.")
T(2, 5, "Memisahkan data menurut kesamaannya disebut …", "mengelompokkan data", ["mengurutkan data", "membandingkan data", "mengacak data"], "Yang sama dikumpulkan = mengelompokkan.")
T(1, 5, "Kelompok benda yang digunakan untuk belajar adalah …", "buku, pensil, penghapus", ["piring, sendok, garpu", "baju, celana, topi", "sapu, ember, pel"], "Alat belajar = alat tulis.", "📚✏️")
T(2, 5, "Bilangan 1, 3, 2 diurutkan dari yang paling kecil menjadi …", "1, 2, 3", ["3, 2, 1", "2, 1, 3", "1, 3, 2"], "Kecil ke besar.", **ID)
T(3, 5, "Bus A besar, bus B kecil, bus C sedang. Urutan dari yang TERBESAR ke terkecil adalah …", "A – C – B", ["B – C – A", "B – A – C", "C – A – B"], "Besar (A), sedang (C), kecil (B).", "🚌", **ID)
T(3, 5, "Adi mau memakai sepatu.\n1. Masukkan kaki ke dalam sepatu\n2. Pakai kaus kaki yang bersih\n3. Ikat tali sepatu\nUrutan yang benar adalah …", "2 – 1 – 3", ["3 – 2 – 1", "1 – 2 – 3", "1 – 3 – 2"], "Kaus kaki dulu, lalu sepatu, lalu ikat tali.", "👟", **ID)
T(2, 5, "Lani menaruh semua krayon ungu di kotak A dan semua krayon biru di kotak B. Lani sedang … warnanya.", "mengelompokkan", ["membuang", "mengacak", "mewarnai"], "Dipisah menurut warna = mengelompokkan.", "🖍️")
T(1, 5, "⭐ ⭐ ⭐ … Bentuk untuk melengkapi pola adalah …", "⭐", ["🔵", "🖤", "🔺"], "Polanya bintang terus.")
T(2, 5, "Saat ada tugas besar seperti membersihkan rumah, agar terasa ringan kita …", "mengurai tugas menjadi tugas-tugas kecil", ["menangis", "membiarkannya saja", "menyuruh adik semuanya"], "Tugas besar dipecah jadi tugas kecil.", "🧹")
T(2, 5, "A – B – C – D – E. Huruf disusun dengan rapi. Ini contoh …", "mengurutkan data", ["mengacak data", "membandingkan data", "menghapus data"], "Urut sesuai abjad.")
T(1, 5, "Pepaya, pisang, wortel. Yang BUKAN buah-buahan adalah …", "wortel", ["pepaya", "pisang", "semuanya buah"], "Wortel adalah sayuran.", "🥕")
T(2, 5, "Merapikan kamar diurai menjadi tugas kecil. Yang termasuk tugas kecilnya adalah …", "memasukkan mainan ke kotak", ["menonton TV", "tidur siang", "bermain di luar"], "Tugas kecil: memasukkan mainan, menyapu, merapikan buku.", "🧸📦")
T(2, 5, "Mencuci tangan: urutan pertama yang benar adalah …", "menggunakan sabun pada telapak tangan", ["mengeringkan tangan", "membilas tangan", "menggosok punggung tangan"], "Sabun dulu, gosok, bilas, lalu keringkan.", "🧼")
T(2, 5, "Ban sepeda berbentuk … ", "lingkaran", ["segitiga", "persegi", "persegi panjang"], "Ban = lingkaran.", "🚲")
T(2, 5, "Potongan pizza berbentuk …", "segitiga", ["lingkaran", "persegi", "oval"], "Potongan pizza = segitiga.", "🍕")
T(2, 5, "Telur berbentuk …", "oval", ["segitiga", "persegi", "persegi panjang"], "Telur lonjong = oval.", "🥚")
T(2, 5, "Pintu dan jendela berbentuk …", "persegi panjang", ["lingkaran", "segitiga", "oval"], "Pintu = persegi panjang.", "🚪")
T(1, 5, "Ada 5 es krim di kiri dan 3 es krim di kanan. Yang kiri lebih …", "banyak", ["sedikit", "kecil", "sama"], "5 lebih banyak dari 3.", "🍦🍦🍦🍦🍦 🍦🍦🍦", **ID)
T(1, 5, "Ada 6 ikan di kiri dan 6 ikan di kanan. Banyaknya …", "sama", ["lebih banyak", "lebih sedikit", "kurang"], "6 = 6.", "🐟🐟🐟🐟🐟🐟 🐟🐟🐟🐟🐟🐟", **ID)
T(2, 5, "6, 1, 3, 2 diurutkan dari yang terkecil menjadi …", "1, 2, 3, 6", ["6, 3, 2, 1", "1, 3, 2, 6", "2, 1, 3, 6"], "Kecil ke besar.", **ID)
T(2, 5, "7, 10, 8, 6 diurutkan dari yang terbesar menjadi …", "10, 8, 7, 6", ["6, 7, 8, 10", "10, 7, 8, 6", "8, 10, 7, 6"], "Besar ke kecil.", **ID)
T(2, 5, "a, b, c, …, e. Huruf yang hilang adalah …", "d", ["f", "g", "b"], "a b c d e.")
# Sumatif 2 (TIK, komunikasi, komputer)
T(1, 1, "TIK adalah singkatan dari …", "Teknologi Informasi dan Komunikasi", ["Central Processing Unit", "Tetikus Komputer", "Tombol Internet Komputer"], "TIK = Teknologi Informasi dan Komunikasi.")
T(1, 1, "Cara kita berbicara dan saling bertegur sapa dengan teman disebut …", "komunikasi", ["menghitung", "mengurutkan", "menggambar"], "Berbicara = berkomunikasi.", "🗣️")
T(1, 1, "Asap api dan daun lontar adalah contoh alat komunikasi …", "tradisional", ["baru", "modern", "listrik"], "Cara lama = tradisional.", "🔥💨")
T(1, 1, "Agar alat komunikasi modern bisa menyala, kita membutuhkan …", "listrik", ["api", "air", "angin"], "HP, komputer butuh listrik/baterai.", "🔌")
T(3, 1, "Budi ingin mengirim pesan tertulis kepada nenek yang tinggal jauh. Ia punya kentongan dan telepon genggam. Alat yang sebaiknya dipakai …", "telepon genggam, karena bisa mengirim pesan tertulis jarak jauh", ["kentongan, karena untuk memberi tanda", "keduanya, karena fungsinya sama", "tidak ada yang bisa"], "HP bisa mengirim pesan tertulis.", "📱")
T(1, 2, "Benda pada gambar disebut …", "keyboard", ["monitor", "mouse", "CPU"], "Itu keyboard (papan ketik).", "⌨️")
T(3, 2, "Ayu menyalakan komputer:\n1. Tekan tombol power CPU\n2. Colokkan kabel ke listrik\n3. Tekan tombol power monitor\n4. Tunggu sampai menyala\nKomputer belum menyala. Apa yang salah?", "Kabel harus dicolok ke listrik sebelum tombol power CPU ditekan.", ["Tombol monitor ditekan sebelum CPU.", "Monitor harus dinyalakan paling awal.", "Tidak ada yang salah."], "Colokkan kabel dulu, baru tekan power.", "🔌🖥️")
T(2, 2, "Orang yang sedang menggunakan komputer disebut …", "brainware", ["hardware", "software", "keyboard"], "Brainware = pengguna komputer.", "🧑‍💻")
T(1, 4, "Jika kabel langsung dicabut saat komputer menyala, komputer bisa …", "rusak", ["senang", "sehat", "lebih cepat"], "Matikan komputer dengan benar dulu.")
T(1, 3, "Saat mouse digeser, kursor ikut bergerak. Kursor berbentuk gambar …", "panah", ["bintang", "kotak", "bulan"], "Kursor mouse = panah.", "🖱️")
# Asesmen TP 1.4 bagian komputer & TP 1.3 TIK tradisional/modern
T(1, 2, "Bagian komputer yang menampilkan gambar dan tulisan adalah …", "monitor", ["mouse", "keyboard", "CPU"], "Monitor = layar.", "🖥️")
T(1, 2, "Benda pada gambar disebut …", "mouse", ["keyboard", "monitor", "speaker"], "Mouse (tetikus).", "🖱️")
T(2, 2, "Kotak tempat \"otak\" komputer yang punya tombol power disebut …", "CPU", ["monitor", "mouse", "keyboard"], "CPU = otak komputer.")
T(3, 2, "Urutan menyalakan komputer yang benar adalah …", "colok kabel → power CPU → power monitor → tunggu menyala", ["power monitor → colok kabel → tunggu → power CPU", "tunggu menyala → colok kabel → power CPU → power monitor", "power CPU → tunggu → colok kabel → power monitor"], "Kabel listrik dulu, lalu CPU, monitor, tunggu.")
for pic, nm, jenis in [("🪘", "Kentongan", "tradisional"), ("📯", "Terompet", "tradisional"), ("✉️", "Surat", "tradisional"), ("🔥💨", "Asap api", "tradisional"),
                       ("☎️", "Telepon", "modern"), ("🖥️", "Komputer", "modern"), ("💻", "Laptop", "modern"), ("📷", "Kamera", "modern"), ("📻", "Radio", "modern")]:
    T(1 if nm in ("Kentongan", "Komputer", "Laptop") else 2, 1, f"{nm} termasuk alat TIK …", jenis, ["modern" if jenis == "tradisional" else "tradisional", "mainan", "alat makan"], f"{nm} = TIK {jenis}.", pic)

# =====================================================================================
# KELAS 1 · PENDIDIKAN PANCASILA  (Bab 1 Aku dan Teman-temanku · Bab 2 Aku Patuh pada Aturan)
# =====================================================================================
P = lambda *a, **k: M(1, "pancasila", *a, **k)
PI = lambda *a, **k: I(1, "pancasila", *a, **k)
# Latihan identitas diri
P(1, 1, "Keterangan diri seseorang disebut …", "identitas", ["karakter", "mainan", "hadiah"], "Identitas = keterangan diri.")
P(1, 1, "Yang merupakan identitas diri adalah …", "nama", ["mobil", "sepeda", "mainan"], "Nama adalah identitas.", "🪪")
P(1, 1, "Saat berkenalan, kita menyebutkan …", "nama", ["jabat tangan", "harga baju", "mainan"], "Sebutkan nama saat berkenalan.", "🤝")
P(1, 1, "Setiap orang memiliki nama yang diberikan oleh …", "orang tua", ["Tuhan", "teman", "guru"], "Nama diberikan orang tua.", "👨‍👩‍👧")
P(1, 1, "Nama memiliki arti, yaitu sebuah …", "doa", ["mainan", "hadiah", "lagu"], "Nama adalah doa dari orang tua.")
P(1, 1, "Tuhan menciptakan setiap orang …", "berbeda", ["sama", "kembar semua", "tanpa nama"], "Setiap orang unik.")
P(1, 1, "Seragam anak SD berwarna putih dan …", "merah", ["biru", "hijau", "cokelat"], "Seragam SD putih merah.", "👕")
P(1, 1, "Kelengkapan seragam yang dipakai di kepala disebut …", "topi", ["sabuk", "dasi", "sepatu"], "Topi di kepala.", "🧢")
P(1, 1, "Rok biasanya dipakai oleh anak …", "perempuan", ["laki-laki", "bayi", "kakek"], "Rok untuk anak perempuan.", "👗")
P(1, 1, "Aku dan teman-temanku berbeda. Sikap yang harus dimiliki adalah saling …", "menghargai", ["mengejek", "menjauhi", "bertengkar"], "Perbedaan harus dihargai.")
# Sumatif 1
P(1, 1, "Sebelum berkenalan, sebaiknya kita memberi …", "salam", ["mainan", "makanan", "uang"], "Beri salam dulu.", "👋")
P(1, 1, "Memiliki teman membuat kita merasa …", "senang", ["takut", "sedih", "marah"], "Berteman itu menyenangkan.", "😊")
P(1, 1, "Jika teman berbeda agama, kita harus …", "menghormati", ["mengejek", "menjauhi", "memaksa"], "Hormati perbedaan agama.")
P(2, 1, "Contoh ciri fisik seseorang adalah …", "berambut ikal", ["memakai celana", "penyabar", "suka menyanyi"], "Ciri fisik = yang terlihat di tubuh (rambut, kulit, tinggi).", "👧")
P(1, 1, "Dika suka bermain bola. Itu adalah …", "hobi", ["aturan", "hukuman", "suku"], "Kegemaran = hobi.", "⚽")
P(2, 1, "Suku Loloan berasal dari …", "Bali", ["Jakarta", "Jawa", "Papua"], "Suku Loloan ada di Jembrana, Bali.")
P(2, 1, "Setiap orang memiliki watak yang …", "berbeda-beda", ["sama", "sempurna", "jahat"], "Watak setiap orang berbeda.")
P(2, 1, "Karina dari suku Gayo, Devika dari suku Jawa. Keberagaman mereka adalah …", "suku", ["agama", "hobi", "umur"], "Gayo dan Jawa adalah suku.")
P(1, 1, "Saat bertemu guru pada pagi hari, kita mengucapkan …", "selamat pagi", ["selamat makan", "selamat tidur", "selamat malam"], "Pagi → selamat pagi.", "🌅")
P(2, 1, "Kamu pandai melukis. Temanmu ingin belajar denganmu. Sebaiknya kamu …", "mengajari", ["mengejek", "menolak", "pergi"], "Berbagi ilmu dengan teman.", "🎨")
# Sumatif 2
P(1, 2, "Saat bangun tidur di pagi hari, kita sebaiknya …", "merapikan tempat tidur", ["tidur lagi", "bermain", "menonton TV"], "Rapikan tempat tidur.", "🛏️")
P(1, 2, "Sebelum berangkat ke sekolah, kita harus …", "berpamitan kepada orang tua", ["bermain di luar", "langsung pergi", "menonton TV"], "Pamit dan salim orang tua.")
P(1, 2, "Saat orang tua sedang berbicara, kita harus …", "mendengarkan dengan baik", ["berteriak", "menutup telinga", "pergi begitu saja"], "Dengarkan orang tua.", "👂")
P(1, 2, "Saat bermain bersama teman, kita harus mengikuti …", "aturan", ["keinginan sendiri", "kemauan teman saja", "yang curang"], "Bermain harus sesuai aturan.")
P(1, 1, "Contoh permainan tradisional adalah …", "congklak", ["bermain gawai", "menonton televisi", "game online"], "Congklak = permainan tradisional.")
P(2, 2, "(1) Mengikuti aturan saat bermain\n(2) Boleh merebut mainan teman\n(3) Bergiliran saat bermain\n(4) Boleh marah jika kalah\nPernyataan yang benar ditunjukkan nomor …", "(1) dan (3)", ["(2) dan (4)", "(1) dan (4)", "(2) dan (3)"], "Taat aturan dan bergiliran.")
P(1, 1, "Devika suka bermain bola basket. Hobi Devika adalah …", "olahraga", ["memasak", "membaca", "menari"], "Basket = olahraga.", "🏀")
P(1, 2, "Saat melaksanakan piket, kita harus …", "bekerja sama", ["meninggalkan kelas", "bermain", "tidur"], "Piket dikerjakan bersama.", "🧹")
P(1, 2, "Sampah harus dibuang di …", "tempat sampah", ["lantai", "halaman", "sungai"], "Buang sampah pada tempatnya.", "🗑️")
P(2, 1, "Manfaat menghargai keragaman adalah …", "saling menyayangi", ["timbul konflik", "dijauhi teman", "bertengkar"], "Menghargai perbedaan membuat rukun.")
# Sumatif 3
P(1, 2, "Aturan di rumah harus kita …", "patuhi", ["langgar", "lupakan", "ejek"], "Aturan dipatuhi.")
P(1, 2, "Kita tinggal bersama …", "orang tua", ["sepupu", "teman sekelas", "guru"], "Kita tinggal bersama orang tua.", "👨‍👩‍👧")
P(2, 2, "Keluarga inti terdiri atas …", "orang tua dan anak", ["bibi, nenek, dan kakek", "paman, bibi, dan kakek", "teman dan tetangga"], "Keluarga inti = ayah, ibu, anak.")
P(2, 2, "Aturan di rumah harus ditaati oleh …", "semua anggota keluarga", ["ibu dan ayah saja", "kakek dan nenek saja", "adik saja"], "Semua anggota keluarga.")
P(1, 2, "Setelah pulang sekolah, kita meletakkan sepatu di …", "rak sepatu", ["atas meja makan", "kamar ibu", "tempat tidur"], "Sepatu di rak sepatu.", "👟")
P(2, 2, "Bangun kesiangan merupakan sikap …", "tidak menaati aturan", ["disiplin", "menaati aturan", "rajin"], "Kesiangan = tidak disiplin.", "⏰")
P(2, 2, "Ketika orang tua memberi nasihat, kita tidak mendengarkan. Sikap ini termasuk …", "tidak menaati aturan", ["sopan", "baik", "disiplin"], "Harus mendengarkan nasihat.")
P(1, 2, "Pada malam hari saat waktunya tidur, kita harus …", "gosok gigi dan berdoa", ["bertengkar dengan adik", "berteriak-teriak", "bermain HP"], "Gosok gigi dan berdoa sebelum tidur.", "🪥🙏")
P(3, 2, "Karina membuat kolase di teras, lalu langsung bermain dan lupa membersihkan sampahnya. Sikap Karina mencerminkan …", "melanggar aturan", ["taat aturan", "rajin", "disiplin"], "Harus membereskan sampah sendiri.")
# Latihan TP 1.4 aturan keluarga
P(1, 2, "Setelah bangun tidur, kita sebaiknya …", "mandi", ["bermain", "tidur lagi", "menonton TV"], "Pagi: mandi.", "🛁")
P(1, 2, "Setelah pulang sekolah pada siang hari, kita sebaiknya …", "meletakkan tas pada tempatnya", ["membuang tas", "langsung bermain", "melempar tas"], "Tas diletakkan pada tempatnya.", "🎒")
P(1, 2, "Sebelum makan siang, kita harus …", "mencuci tangan", ["bermain", "tidur", "berlari"], "Cuci tangan sebelum makan.", "🧼")
P(1, 2, "Setelah selesai bermain, mainan harus …", "dirapikan", ["dibiarkan", "dibuang", "dirusak"], "Rapikan mainan.", "🧸")
P(2, 2, "Pada malam hari setelah belajar, kita sebaiknya …", "menyiapkan perlengkapan sekolah untuk besok", ["bermain sampai larut", "berlari-lari", "menonton TV sampai pagi"], "Siapkan buku untuk besok.", "📚")
P(1, 2, "Sebelum tidur malam, kita sebaiknya …", "menggosok gigi", ["bermain terus", "menonton TV sampai larut", "makan permen"], "Gosok gigi sebelum tidur.", "🪥")
P(2, 2, "Mematuhi aturan di rumah membuat keluarga menjadi …", "tertib dan nyaman", ["berantakan", "tidak teratur", "sering bertengkar"], "Aturan membuat rumah tertib.")
# Sumatif 4 (lingkungan rumah)
P(1, 2, "Sebelum pergi bermain, kita harus … kepada orang tua.", "berpamitan", ["berteriak", "bersembunyi", "marah"], "Pamit dulu.")
P(2, 2, "Membakar sampah dapat mencemari …", "lingkungan", ["sesak napas", "selokan", "makanan"], "Asap bakar sampah mencemari lingkungan.", "🔥")
P(2, 2, "Menjaga lingkungan yang bersih dan sehat adalah … kita.", "tanggung jawab", ["hak", "mainan", "hadiah"], "Kita bertanggung jawab menjaga kebersihan.")
P(1, 2, "Salah satu manfaat menjaga kebersihan rumah adalah …", "rumah menjadi sehat", ["rumah menjadi kotor", "rumah menjadi berantakan", "banyak nyamuk"], "Rumah bersih = sehat.", "🏠✨")
P(2, 2, "Ibu sedang membersihkan rumah, tetapi Rani ingin bermain. Sikap yang sebaiknya dilakukan Rani adalah …", "membantu Ibu terlebih dahulu", ["membiarkan Ibu bekerja sendiri", "pergi bermain tanpa izin", "menonton TV"], "Bantu Ibu dulu.")
P(1, 2, "Salah satu manfaat mematuhi aturan di rumah adalah …", "keluarga menjadi rukun", ["keluarga sering bertengkar", "rumah menjadi berantakan", "adik menangis"], "Taat aturan → rukun.")
P(1, 2, "Agar kehidupan di rumah tertib dan nyaman, setiap anggota keluarga harus …", "mematuhi aturan", ["melanggar aturan", "membuat keributan", "bermain terus"], "Patuhi aturan.")
P(1, 2, "Alat yang digunakan untuk menyapu halaman rumah adalah …", "sapu lidi", ["pengki", "tong sampah", "ember"], "Halaman disapu dengan sapu lidi.", "🧹")
P(3, 2, "Saat hujan deras, selokan depan rumah Budi meluap karena tersumbat sampah. Agar tidak terulang, keluarga Budi sebaiknya …", "membersihkan selokan secara rutin", ["membuang sampah ke selokan", "membiarkan sampah menumpuk", "menutup selokan dengan tanah"], "Selokan bersih → air lancar.")
P(2, 2, "Membuang sampah ke selokan dapat menyebabkan …", "banjir", ["udara menjadi sejuk", "lingkungan menjadi bersih", "air menjadi jernih"], "Selokan tersumbat → banjir.", "🌊")
PI(2, 2, "Lingkungan yang bersih memiliki udara yang …", "segar;bersih;sejuk", "Udara segar dan bersih.")
PI(1, 2, "Alat yang digunakan untuk menyapu halaman adalah …", "sapu lidi;sapu", "Sapu lidi.")
PI(2, 2, "Pohon menjadi penghasil …", "oksigen;udara bersih;udara segar;buah", "Pohon menghasilkan oksigen (udara bersih).")
PI(2, 2, "Air dari rumah mengalir melalui …", "selokan;got;saluran air;parit", "Selokan / got.")
PI(2, 2, "Kegiatan membersihkan lingkungan yang dilakukan bersama-sama disebut …", "gotong royong;kerja bakti;gotong-royong", "Gotong royong / kerja bakti.")
# Latihan TP 1.5 tempat bermain yang aman
PI(1, 2, "Kita bermain di tempat yang …", "aman", "Pilih tempat yang aman.")
PI(1, 2, "Tempat bermain harus selalu …", "bersih;aman;rapi", "Tempat bermain bersih.")
PI(1, 2, "Kita tidak boleh bermain di tengah …", "jalan;jalan raya", "Berbahaya bermain di jalan.")
PI(1, 2, "Sampah harus dibuang ke tempat …", "sampah", "Tempat sampah.")
PI(1, 2, "Saat bermain, kita harus berhati-…", "hati", "Berhati-hati.")
PI(2, 2, "Bermain bersama teman harus saling …", "menghargai;menolong;berbagi;bergantian;menyayangi;mengalah", "Saling menghargai / berbagi.")
PI(1, 2, "Taman adalah tempat yang cocok untuk …", "bermain;bermain bersama", "Taman untuk bermain.")
PI(2, 2, "Sebelum bermain, kita harus melihat keadaan di sekitar agar tetap …", "aman;selamat", "Agar tetap aman.")
PI(2, 2, "Kita tidak boleh bermain di tempat yang …", "berbahaya;bahaya;kotor;licin", "Tempat berbahaya.")
PI(2, 2, "Tempat bermain yang bersih membuat kita merasa …", "nyaman;senang;sehat;aman", "Nyaman dan senang.")

# =====================================================================================
# KELAS 1 · AGAMA HINDU  (Bab 1 Ramayana · Bab 2 Ciptaan Hyang Widhi · Bab 3 Subha Asubha Karma)  — soal ulangan sebagian besar sudah ada di gen_tp
# =====================================================================================
H = lambda *a, **k: M(1, "agama_hindu", *a, **k)
HI = lambda *a, **k: I(1, "agama_hindu", *a, **k)
H(2, 2, "Contoh perilaku menyayangi manusia dan diri sendiri adalah …", "rukun dengan teman", ["merawat tanaman", "memberi makan hewan", "menyiram bunga"], "Menyayangi sesama manusia = rukun.")
H(1, 2, "Benda mati karya (buatan) manusia adalah …", "lemari", ["matahari", "bulan", "gunung"], "Lemari dibuat manusia.", "🗄️")
H(2, 2, "Berikut kelompok tumbuhan berbuah, KECUALI …", "pohon cemara", ["pohon mangga", "pohon rambutan", "pohon jeruk"], "Cemara tidak berbuah untuk dimakan.", "🌲")
H(2, 2, "Gambar berikut menyayangi ciptaan Sang Hyang Widhi, KECUALI …", "👦🤜👦 berkelahi", ["👧🐈 menyayangi kucing", "🧒🌳💧 menyiram pohon", "👦🍚🐈 memberi makan hewan"], "Berkelahi tidak menyayangi sesama.")
H(1, 2, "Menyiram bunga adalah sikap menyayangi …", "tumbuhan", ["hewan", "manusia", "benda mati"], "Bunga = tumbuhan.", "🌸💧")
H(1, 2, "Cara menyayangi hewan adalah …", "memberi makan hewan", ["memukul hewan", "menendang hewan", "mengurung tanpa makan"], "Beri makan dan rawat hewan.", "🐈🍚")
H(1, 2, "Cara menyayangi manusia dan diri sendiri yaitu …", "saling menghormati", ["saling mengejek", "berkelahi", "berbohong"], "Saling menghormati.")
H(1, 2, "Kelompok tumbuhan yang menghasilkan buah yaitu …", "pohon mangga", ["pohon beringin", "pohon cemara", "pohon bambu"], "Mangga berbuah.", "🥭")
for pic, nm, kel in [("🪨", "Batu", "benda mati"), ("☁️", "Awan", "benda mati"), ("☀️", "Matahari", "benda mati"), ("🐠", "Ikan", "hewan"), ("🌳", "Pohon", "tumbuhan"), ("🧒", "Anak", "manusia")]:
    H(1, 2, f"{nm} termasuk ciptaan Sang Hyang Widhi kelompok …", kel, [x for x in ["benda mati", "hewan", "tumbuhan", "manusia"] if x != kel], f"{nm} = {kel}.", pic)
for pic, t, ok in [("👦🦶🌱", "Menginjak tanaman", False), ("🗑️➡️🏞️", "Membuang sampah ke sungai", False), ("👦🥅🦋", "Menangkap kupu-kupu sembarangan", False),
                   ("👧✋🌺", "Memetik bunga sembarangan", False), ("👦🪓🌳", "Merusak pohon", False), ("👧🧹", "Menjaga kebersihan lingkungan", True)]:
    H(2, 2, f"\"{t}\" termasuk sikap …", "menyayangi ciptaan Sang Hyang Widhi" if ok else "tidak menyayangi ciptaan Sang Hyang Widhi",
      ["tidak menyayangi ciptaan Sang Hyang Widhi" if ok else "menyayangi ciptaan Sang Hyang Widhi", "Tri Murti", "Sapta Kanda"], "Kita harus menyayangi semua ciptaan-Nya.", pic)
H(1, 1, "Tokoh Ramayana berkulit biru yang membawa busur panah adalah …", "Sang Rama", ["Rahwana", "Hanoman", "Laksmana"], "Rama digambarkan berkulit biru dengan busur.", "🏹")
H(1, 1, "Tokoh Ramayana yang berkepala sepuluh adalah …", "Rahwana", ["Rama", "Sita", "Hanoman"], "Rahwana = Dasamuka (sepuluh kepala).", "👹")
H(2, 1, "Tokoh Rama, Sita, dan Hanoman memiliki sifat …", "baik", ["tidak baik", "jahat", "sombong"], "Mereka teladan dharma.")
H(2, 3, "Mengucapkan kata terima kasih termasuk bagian Tri Kaya Parisudha …", "Wacika", ["Manacika", "Kayika", "Moha"], "Ucapan baik = Wacika.", "🤝💬")
H(2, 3, "Belajar dengan rajin termasuk bagian Tri Kaya Parisudha …", "Kayika", ["Manacika", "Wacika", "Mada"], "Perbuatan baik = Kayika.", "📖")
H(2, 3, "Berbicara kasar dan berpikir negatif TIDAK termasuk …", "Tri Kaya Parisudha", ["Tri Mala", "perbuatan buruk", "Asubha Karma"], "Itu perilaku yang harus dihindari.", "🗣️💢")
H(2, 3, "Menonton TV sepanjang hari termasuk Tri Kaya Parisudha atau bukan?", "bukan", ["ya, Manacika", "ya, Wacika", "ya, Kayika"], "Itu bukan contoh perilaku yang disucikan.", "📺", **ID)
HI(1, 3, "Subha Karma artinya perbuatan …", "baik;yang baik", "Subha = baik.")
HI(1, 3, "Asubha Karma artinya perbuatan …", "buruk;tidak baik;yang buruk;jahat", "Asubha = buruk.")
HI(2, 3, "Tiga perilaku yang harus disucikan disebut …", "Tri Kaya Parisudha;trikaya parisudha", "Tri Kaya Parisudha.")
HI(2, 3, "Pikiran yang baik dan suci disebut … Parisudha.", "Manacika", "Manacika.")
HI(2, 3, "Menolong teman yang terjatuh contoh perilaku … Parisudha.", "Kayika", "Kayika = perbuatan baik.")
HI(2, 3, "Mengucapkan salam \"Om Swastyastu\" contoh perilaku … Parisudha.", "Wacika", "Wacika = ucapan baik.")
HI(2, 3, "Tiga perilaku kotor yang harus dihindari disebut …", "Tri Mala;trimala", "Tri Mala.")
HI(3, 3, "Memiliki sifat iri hati dan sombong adalah contoh perilaku …", "Moha", "Moha = pikiran kotor.")
HI(3, 3, "Kasmala adalah … yang kotor atau tidak baik.", "perbuatan;tingkah laku", "Kasmala = perbuatan kotor.")
HI(3, 3, "Perkataan yang kotor disebut …", "Mada", "Mada = perkataan kotor.")

# =====================================================================================
# KELAS 1 · BAHASA BALI (ulangan & angga sarira sudah ada di gen_tp) — jodohkan angga sarira dengan gunanya → Bab 3
# =====================================================================================
B = lambda *a, **k: M(1, "bahasa_bali", *a, **k)
for pic, nm, guna, wr in [("👁️", "Paningalan (mata)", "ngantenang / melihat 🏞️", ["ningehang / mendengar 📢", "ngamah / makan 🍲", "ngadut / mencium 👃"]),
                          ("👂", "Kuping (telinga)", "ningehang / mendengar 📢", ["ngantenang / melihat 🏞️", "ngamah / makan 🍲", "ngaba / membawa 🧺"]),
                          ("👅", "Layah (lidah)", "ngrasayang / merasakan makanan 🍲", ["ningehang / mendengar 📢", "ngantenang / melihat 🏞️", "ngaba / membawa 🧺"]),
                          ("🤲", "Lima (tangan)", "ngaba / membawa 🧺", ["ningehang / mendengar 📢", "ngantenang / melihat 🏞️", "ngrasayang / merasakan 🍲"]),
                          ("👃", "Cunguh (hidung)", "ngadut / mencium bau 🍔", ["ngaba / membawa 🧺", "ningehang / mendengar 📢", "ngantenang / melihat 🏞️"])]:
    B(2, 3, f"{nm} gunanya untuk …", guna, wr, f"{nm} → {guna}.", pic, **ID)

# =====================================================================================
# KELAS 1 · SENI RUPA (mapel baru)  (Bab 1 alat menggambar · Bab 2 pewarna · Bab 3 kolase bahan alam · Bab 4 bahan lembaran)
# =====================================================================================
S = lambda *a, **k: M(1, "seni_rupa", *a, **k)
SI = lambda *a, **k: I(1, "seni_rupa", *a, **k)
S(1, 1, "Alat yang biasa digunakan untuk membuat sketsa gambar adalah …", "pensil grafit", ["sendok", "gunting", "lem"], "Gambar dibuat dulu dengan pensil grafit.", "✏️")
S(1, 1, "Pensil grafit berwarna …", "hitam", ["putih", "warna-warni", "merah"], "Grafit menghasilkan warna hitam/abu-abu.")
S(1, 1, "Bagian luar pensil grafit terbuat dari …", "kayu", ["kertas", "plastik", "besi"], "Pensil dibungkus kayu.", "✏️")
S(2, 1, "(1) Pulpen  (2) Gunting  (3) Pensil\nBenda yang termasuk alat tulis terdapat pada nomor …", "(1) dan (3)", ["(1) dan (2)", "(2) dan (3)", "hanya (2)"], "Gunting alat potong, bukan alat tulis.")
S(1, 1, "Alat tulis yang digunakan untuk menebalkan gambar adalah …", "spidol", ["rautan", "penghapus", "gunting"], "Gambar ditebalkan dengan spidol.", "🖊️")
S(1, 1, "Posisi duduk yang benar saat menggambar adalah …", "tegak", ["bungkuk", "jongkok", "tiduran"], "Duduk tegak agar punggung sehat.", "🪑")
S(1, 1, "Alat yang digunakan untuk membuat garis lurus adalah …", "penggaris", ["rautan", "penghapus", "gunting"], "Garis lurus → penggaris.", "📏")
S(1, 1, "Benda yang digunakan untuk merekatkan kertas adalah …", "lem", ["gunting", "rautan", "penggaris"], "Lem untuk merekatkan.")
S(2, 1, "Alat tajam untuk memotong kertas yang pisaunya bisa digeser keluar-masuk disebut …", "cutter", ["penggaris", "gunting", "rautan"], "Cutter (pisau lipat kertas). Hati-hati memakainya!")
S(2, 1, "Bahan pembuat krayon adalah …", "lilin", ["tepung", "tanah liat", "kayu"], "Krayon dibuat dari lilin dan pewarna.", "🖍️")
S(1, 2, "Ada pewarna kering, ada juga pewarna …", "basah", ["campuran", "alami", "panas"], "Pewarna kering dan pewarna basah.")
S(2, 2, "Pewarna kering artinya pewarna yang tidak memerlukan …", "air", ["waktu", "warna", "kertas"], "Pewarna kering dipakai tanpa air.")
S(1, 2, "Yang termasuk pewarna kering adalah …", "pensil warna", ["cat akrilik", "cat air", "cat poster"], "Pensil warna, krayon = pewarna kering.")
S(3, 2, "Teknik arsir dilakukan dengan membuat …", "garis-garis berulang", ["warna pekat penuh", "satu titik besar", "tempelan kertas"], "Arsir = garis-garis rapat berulang.")
S(2, 2, "Krayon disebut juga …", "pastel minyak", ["grafit", "spidol", "cat air"], "Krayon = pastel minyak.", "🖍️")
S(2, 2, "Warna yang dihasilkan krayon …", "sedikit berminyak", ["samar sekali", "basah seperti air", "tidak berwarna"], "Krayon mengandung lilin/minyak.")
S(2, 2, "Teknik mewarnai secara pekat dan penuh disebut teknik …", "blok", ["arsir", "menyilang", "titik"], "Blok = warna penuh dan pekat.")
S(1, 2, "Agar terlihat indah, gambar sebaiknya diberi …", "warna", ["uang", "air", "lem"], "Gambar diwarnai agar indah.", "🎨")
S(1, 2, "Benda pada gambar adalah …", "krayon", ["spidol", "pensil warna", "kuas"], "Itu krayon.", "🖍️🖍️🖍️🖍️")
S(1, 2, "Gambar yang sebaiknya diberi warna kuning adalah …", "🍌 pisang", ["🍓 stroberi", "🍇 anggur", "🥦 brokoli"], "Pisang matang berwarna kuning.")
S(1, 3, "Bahan alam adalah bahan yang berasal dari …", "alam", ["buatan manusia", "pabrik", "toko mainan"], "Bahan alam dari alam sekitar.", "🍂")
S(1, 3, "Bahan alam merupakan ciptaan …", "Tuhan", ["manusia", "pabrik", "robot"], "Diciptakan Tuhan.")
S(2, 3, "(1) biji-bijian  (2) plastisin  (3) daun kering\nYang merupakan bahan alam adalah …", "(1) dan (3)", ["(1) dan (2)", "(2) dan (3)", "hanya (2)"], "Plastisin buatan pabrik.")
S(1, 3, "Karya seni yang dibuat dengan cara menempelkan bahan pada bidang gambar disebut …", "kolase", ["lukisan", "patung", "origami"], "Kolase = tempel-menempel.")
S(1, 3, "Alat yang digunakan untuk menempel bahan alam pada kertas adalah …", "lem", ["gunting", "penggaris", "pensil"], "Lem untuk menempel.")
S(1, 3, "Bahan alam yang termasuk biji-bijian adalah …", "kacang hijau", ["tanah liat", "daun kering", "ranting"], "Kacang hijau = biji.", "🫘")
S(2, 3, "Kolase bunga matahari dibuat dari biji jagung kuning dan biji kacang hijau. Bahannya adalah …", "biji jagung dan biji kacang hijau", ["biji jagung dan bunga kering", "lada hitam dan ranting kering", "kertas dan plastik"], "Lihat bahan bijinya.", "🌻")
S(2, 3, "Bahan alam yang lunak dan mudah dibentuk adalah …", "tanah liat", ["batu bata", "plastisin", "ranting"], "Tanah liat = bahan alam yang lunak. Plastisin buatan pabrik.")
S(2, 3, "Kolase kupu-kupu berwarna cokelat dibuat dari …", "daun kering", ["ranting kering", "biji-bijian", "kertas warna"], "Daun kering berwarna cokelat.", "🦋🍂")
S(1, 3, "Ranting kering adalah bahan alam yang berasal dari …", "tumbuhan", ["hewan", "tanah liat", "batu"], "Ranting dari pohon.", "🌿")
S(1, 4, "Bahan yang bisa dipotong, dilipat, dan ditempel disebut bahan …", "lembaran", ["alam", "pewarna", "cair"], "Kertas, kain, plastik = bahan lembaran.", "📄")
S(2, 4, "Bahan lembaran ada … jenis (kertas, kain, plastik).", "tiga", ["satu", "dua", "lima"], "Kertas, kain, plastik.")
S(2, 4, "Boneka sayur dan buah dari kain flanel terbuat dari bahan lembaran …", "kain", ["plastik", "kertas", "kayu"], "Flanel adalah kain.", "🥕🍓")
S(1, 4, "Seni melipat kertas disebut …", "origami", ["onigiri", "kolase", "batik"], "Origami = melipat kertas.", "🦢")
S(3, 4, "Ayu membuat bunga dari pipet warna-warni. Bahan lembaran yang sulit terurai itu adalah …", "plastik", ["kertas", "kain", "daun"], "Plastik sulit terurai.", "🥤")
S(2, 4, "Ibu menggambar dengan canting dan lilin di atas kain. Ibu sedang membuat …", "batik tulis", ["origami", "kolase", "lukisan pasir"], "Canting dipakai untuk membatik.")
S(2, 4, "Salah satu cara mewarnai bahan lembaran (kain) disebut …", "teknik rintang warna", ["teknik cetak pasir", "teknik melipat kertas", "teknik menggunting"], "Rintang warna: lilin menahan warna.")
S(3, 4, "Teknik rintang warna TIDAK dapat dilakukan pada media …", "plastik", ["kain", "kertas", "kain katun"], "Lilin dan pewarna tidak meresap di plastik.")
S(2, 4, "Teknik rintang warna digunakan untuk membuat …", "batik tulis", ["alat tulis", "origami", "kolase"], "Batik = rintang warna dengan lilin.")
SI(2, 4, "Bahan lembaran yang berasal dari serat kayu adalah …", "kertas", "Kertas dibuat dari serat kayu.")
SI(3, 4, "Bahan lembaran kain berasal dari wol atau …", "kapas;benang;sutra;serat", "Kain dari kapas/wol.")
SI(2, 4, "Kain batik tulis digambar menggunakan …", "canting", "Canting berisi lilin cair.")
SI(1, 2, "Krayon atau pastel termasuk pewarna …", "kering", "Tidak memakai air.")
SI(3, 4, "Lilin pada batik tulis digunakan untuk … warna.", "merintangi;menahan;menutup;menghalangi;rintang", "Lilin merintangi warna.")

# =====================================================================================
# KELAS 3 · BAHASA BALI  (STS buron lan entik-entikan sudah ada di gen_tp) — isian, adan buron, angka Bali
# =====================================================================================
B3 = lambda *a, **k: M(3, "bahasa_bali", *a, **k)
B3I = lambda *a, **k: I(3, "bahasa_bali", *a, **k)
for pic, adan, wr in [("🐂", "sampi", ["kambing", "celeng", "jaran"]), ("🐐", "kambing", ["sampi", "cicing", "meong"]), ("🐦", "kedis", ["siap", "bebek", "bikul"]),
                      ("🐕", "cicing", ["meong", "bikul", "kambing"]), ("🐈", "meong", ["cicing", "bikul", "bojog"]), ("🐓", "siap", ["kedis", "bebek", "celeng"]),
                      ("🐀", "bikul", ["meong", "cicing", "bojog"]), ("🐖", "celeng", ["sampi", "kambing", "bikul"]), ("🐒", "bojog", ["bikul", "meong", "cicing"]), ("🦆", "bebek", ["siap", "kedis", "celeng"])]:
    B3(1, 5, "Adan buron puniki (nama hewan ini) dalam bahasa Bali …", adan, wr, f"{pic} = {adan}.", pic)
B3(2, 5, "Buron kambing tata cara endahne (cara berkembang biaknya) …", "memanak (melahirkan)", ["mataluh (bertelur)", "makeber (terbang)", "ngamah (makan)"], "Kambing memanak.", "🐐")
B3(2, 5, "Kedis tata cara endahne …", "mataluh (bertelur)", ["memanak (melahirkan)", "nglangi (berenang)", "malaib (berlari)"], "Kedis mataluh.", "🐦")
B3(2, 5, "Buron bojog amahane (makanannya) …", "biu (pisang)", ["tulang", "padang", "be"], "Bojog demen biu.", "🐒")
B3(2, 5, "Amah-amahan kambinge …", "don-donan (daun-daunan)", ["be (ikan)", "tulang", "jagung"], "Kambing ngamah don-donan.", "🐐")
B3I(2, 5, "Buron kambing tata cara endahne …", "memanak;manak;melahirkan", "Kambing memanak.")
B3I(2, 5, "Buron bojog amahane …", "biu;pisang", "Biu.")
B3I(2, 5, "Buron ane demen ngamah padi …", "kedis;burung", "Kedis.")
B3I(2, 5, "Tongos siape mataluh madan …", "bada", "Bada.")
B3I(2, 5, "Akuda liune soroh entik-entikan (pala)?", "4;papat;empat", "Pala bungkah, gantung, wija, rambat.")
B3I(2, 5, "Buah gedang (pepaya) soroh entikan pala …", "gantung", "Pala gantung.")
# Angka Bali (Sumatif Harian IV) → Bab 2 Wilangan
for n, nm, wr in [(25, "selae", ["selikur", "seket", "telung dasa"]), (27, "pitu likur", ["selikur", "nem likur", "telung dasa pitu"]),
                  (35, "telung dasa lima", ["selae", "petang dasa lima", "telung dasa"]), (40, "petang dasa", ["telung dasa", "seket", "selae"]),
                  (45, "petang dasa lima", ["telung dasa lima", "seket", "petang dasa"])]:
    B3(2, 2, f"Angka {n} dalam bahasa Bali adalah …", nm, wr, f"{n} = {nm}.", **ID)
for nm, n, wr in [("selikur", 21, [20, 25, 11]), ("nem likur", 26, [16, 36, 24]), ("telung dasa kutus", 38, [28, 33, 48]), ("petang dasa pat", 44, [40, 34, 14])]:
    B3(2, 2, f"\"{nm.capitalize()}\" adalah angka …", str(n), [str(x) for x in wr], f"{nm} = {n}.", **ID)
for n, nm in [(25, "selae"), (27, "pitu likur;pitulikur"), (35, "telung dasa lima;tigang dasa lima"), (40, "petang dasa;petangdasa"), (45, "petang dasa lima")]:
    B3I(3, 2, f"Tulis adan angka {n} dalam bahasa Bali!", nm, f"{n} = {nm.split(';')[0]}.")
for nm, n in [("Selikur", 21), ("Nem likur", 26), ("Telung dasa kutus", 38), ("Petang dasa pat", 44), ("Seket", 50)]:
    B3I(2, 2, f"\"{nm}\" angkanya …", str(n), f"{nm} = {n}.")

# =====================================================================================
# KELAS 3 · BAHASA INDONESIA  (Bab 1 Kawan Seiring: huruf kapital, tanda baca, fakta/fiksi, kalimat tunggal · Bab 2: ide pokok)
# =====================================================================================
BI3 = lambda *a, **k: M(3, "bahasa_indonesia", *a, **k)
BI3I = lambda *a, **k: I(3, "bahasa_indonesia", *a, **k)
BI3(1, 1, "Kalimat yang memakai huruf kapital dengan tepat di awal kalimat adalah …", "Anak-anak bermain di halaman sekolah.", ["Anak-Anak bermain di halaman sekolah.", "Anak-anak Bermain di halaman sekolah.", "anak-anak bermain di halaman sekolah."], "Huruf kapital hanya di awal kalimat.")
BI3(1, 1, "Penulisan nama orang yang benar adalah …", "Eko Prasetyo", ["eko Prasetyo", "eko prasetyo", "Eko prasetyo"], "Setiap kata nama orang diawali huruf kapital.")
BI3(2, 1, "Penulisan nama hari yang benar di tengah kalimat adalah …", "Kami libur pada hari Senin.", ["Kami libur pada Hari senin.", "Kami libur pada hari senin.", "Kami libur pada Hari Senin."], "Nama hari (Senin) diawali kapital; kata \"hari\" tidak.")
BI3(2, 1, "Penulisan nama bulan yang benar adalah …", "Pamanku akan datang pada bulan Agustus.", ["pamanku akan datang pada Bulan Agustus.", "Pamanku akan datang pada Bulan agustus.", "Pamanku akan datang pada bulan agustus."], "Nama bulan diawali kapital; kata \"bulan\" tidak.")
BI3(3, 1, "Penulisan nama tempat (geografi) yang benar adalah …", "Siti berlibur ke kota Bandung.", ["Siti berlibur ke Kota bandung.", "Siti berlibur ke kota bandung.", "siti berlibur ke kota Bandung."], "Nama kota (Bandung) diawali kapital.")
BI3(1, 1, "Tanda titik (.) pada akhir kalimat digunakan untuk …", "mengakhiri kalimat berita/pernyataan", ["menanyakan sesuatu", "menunjukkan rasa kaget", "memisahkan kata"], "Titik untuk kalimat berita.")
BI3(2, 1, "Kalimat yang menggunakan tanda baca dengan benar adalah …", "Wah, indah sekali pemandangan ini!", ["Siapa nama guru barumu.", "Tolong ambilkan buku itu?", "Di mana kamu tinggal!"], "Kalimat seruan diakhiri tanda seru.")
BI3(1, 1, "\"Tolong tutup pintu itu …\" Tanda baca yang tepat untuk kalimat perintah tersebut adalah …", "tanda seru (!)", ["tanda titik dua (:)", "tanda koma (,)", "tanda tanya (?)"], "Kalimat perintah diakhiri tanda seru.")
BI3(2, 1, "Kalimat yang membutuhkan tanda tanya (?) di akhir adalah …", "Berapa harga buku tulis ini", ["Kakak sedang membaca buku di kamar", "Jangan bermain di tepi jalan", "Alangkah bersihnya kelas kita"], "Ada kata tanya \"berapa\".")
BI3(2, 1, "\"Aduh … kakiku sakit sekali!\" Tanda seru pada kalimat itu mengungkapkan perasaan …", "sedih dan kesakitan", ["gembira dan senang", "bingung dan bertanya", "biasa saja"], "Kata \"aduh\" dan \"sakit\".")
BI3(1, 1, "Ciri kalimat fakta adalah …", "benar-benar terjadi dan dapat dibuktikan", ["memakai kata-kata ajaib", "berdasarkan imajinasi", "menceritakan hal yang mustahil"], "Fakta = kenyataan.")
BI3(1, 1, "Kalimat berikut yang termasuk fakta adalah …", "Matahari terbit di sebelah timur.", ["Pohon kelapa itu berlari menyeberang jalan.", "Kucing itu bisa berbicara bahasa manusia.", "Awan di langit tersenyum kepada kita."], "Itu kenyataan.")
BI3(1, 1, "Pengertian kalimat fiksi yang tepat adalah …", "kalimat rekaan atau khayalan penulis", ["kalimat yang memuat data dan angka", "kalimat berita di koran", "kalimat berisi kenyataan hidup"], "Fiksi = khayalan.")
BI3(1, 1, "\"Burung merpati mempunyai dua sayap untuk terbang.\" Kalimat tersebut termasuk kalimat …", "fakta", ["fiksi", "tanya", "perintah"], "Merpati memang bersayap dua.", "🕊️")
BI3(1, 1, "Contoh kalimat fiksi adalah …", "Naga hijau itu bernapas mengeluarkan api.", ["Air mengalir dari tempat tinggi ke rendah.", "Ikan bernapas menggunakan insang.", "Siswa kelas 3 belajar di kelas."], "Naga hanya ada di khayalan.", "🐉")
BI3(2, 1, "Jenis teks yang biasanya berisi kalimat fakta adalah …", "laporan hasil pengamatan", ["dongeng kancil dan buaya", "kisah penyihir terbang", "cerita fabel"], "Laporan pengamatan berisi kenyataan.")
BI3(2, 1, "\"Ibu memasak nasi di dapur dengan penanak nasi listrik.\" Kalimat itu fakta karena …", "kejadiannya biasa terjadi dalam kehidupan nyata", ["ceritanya di negeri awan", "penanak nasinya bisa menari", "tokohnya bisa menghilang"], "Bisa terjadi sungguhan.")
BI3(1, 1, "Kalimat yang menceritakan hal fiksi adalah …", "Putri duyung berenang bersama ikan paus di dasar laut.", ["Kelinci memiliki dua telinga yang panjang.", "Ayah mengendarai sepeda motor ke kantor.", "Buku tulis digunakan untuk mencatat."], "Putri duyung tokoh khayalan.", "🧜")
BI3(2, 1, "\"Pohon pisang itu menangis saat buahnya dipetik.\" Kalimat ini fiksi karena …", "tumbuhan tidak bisa menangis seperti manusia", ["pohon pisang memang bisa berbuah", "buah pisang rasanya manis", "pohon pisang tumbuh di kebun"], "Menangis hanya ada dalam khayalan.")
BI3(1, 1, "Kalimat yang memuat fakta tentang hewan adalah …", "Sapi adalah hewan pemakan tumbuhan.", ["Ayam memakai sepatu saat berjalan.", "Kambing itu bernyanyi merdu di panggung.", "Semut membangun istana dari emas."], "Sapi memang herbivora.", "🐄")
BI3(1, 1, "Contoh kalimat tunggal adalah …", "Siti menyiram bunga.", ["Siti menyiram bunga dan ibu menyapu.", "Siti menyiram bunga ketika hujan turun.", "Siti menyiram bunga sebab tanamannya layu."], "Satu subjek, satu predikat.")
BI3(2, 1, "\"Budi membaca buku cerita di perpustakaan.\" Kalimat ini kalimat tunggal karena …", "memiliki satu gagasan atau peristiwa", ["mempunyai dua kegiatan", "memiliki kata hubung", "terdiri atas dua klausa"], "Hanya satu peristiwa.")
BI3(1, 1, "Kalimat tunggal di bawah ini adalah …", "Dini menggambar pemandangan.", ["Ayah membaca koran dan ibu memasak.", "Kucing itu tidur dan berguling.", "Edo tidak sekolah karena sakit."], "Tanpa kata hubung.")
BI3(3, 1, "1. Reno bermain bola.  2. Reno bermain di lapangan.\nGabungan menjadi kalimat tunggal yang tepat adalah …", "Reno bermain bola di lapangan.", ["Reno bermain bola lalu ke lapangan.", "Reno bermain bola sebab di lapangan.", "Reno bermain bola dan di lapangan."], "Keterangan tempat digabung tanpa kata hubung.")
BI3(2, 1, "\"Dona memetik bunga di kebun.\" Kata yang menempati subjek adalah …", "Dona", ["memetik", "bunga", "di kebun"], "Subjek = pelaku.")
BI3(2, 2, "\"Kelinci adalah hewan yang sangat lincah. Hewan ini menggunakan keempat kakinya untuk melompat ke sana kemari. Kelinci juga suka memakan wortel segar.\"\nIde pokok paragraf tersebut adalah …", "Kelinci adalah hewan yang lincah.", ["Kelinci suka makan wortel.", "Kelinci menggunakan empat kaki.", "Kelinci melompat ke sana kemari."], "Ide pokok ada di kalimat pertama.", "🐇")
BI3(3, 2, "\"Setiap hari Minggu, keluarga Rudi selalu kerja bakti membersihkan rumah. Ayah mengepel lantai, ibu menyapu halaman, dan rumah cepat selesai karena dikerjakan bersama.\"\nIde pokok terletak pada kalimat …", "pertama", ["kedua", "ketiga", "terakhir"], "Kalimat pertama berisi gagasan utama.")
BI3(2, 2, "\"Hujan deras turun sejak sore hari. Air mulai menggenangi halaman rumah warga. Beberapa anak bermain air hujan dengan gembira.\"\nIde pokok teks tersebut adalah …", "suasana saat turun hujan deras", ["anak-anak bermain air hujan", "air menggenangi halaman", "warga membersihkan halaman"], "Semua kalimat menceritakan hujan deras.", "🌧️")
BI3(2, 2, "\"Wortel adalah sayuran yang kaya akan vitamin A. Vitamin ini bermanfaat menjaga kesehatan mata. Oleh karena itu, kita dianjurkan rajin makan wortel.\"\nIde pokok paragraf tersebut adalah …", "Wortel kaya akan vitamin A.", ["Vitamin A menyehatkan mata.", "Kita dianjurkan makan wortel.", "Manfaat sayuran bagi tubuh."], "Kalimat utama di awal.", "🥕")
BI3(2, 2, "\"Buah pisang sangat baik untuk kesehatan tubuh. Buah ini mengandung banyak vitamin dan mineral. Selain itu, pisang mudah dicerna.\"\nIde pokok paragraf tersebut adalah …", "Buah pisang sangat baik untuk kesehatan tubuh.", ["Buah pisang mengandung banyak vitamin.", "Pisang mudah dicerna.", "Kandungan mineral pisang."], "Kalimat pertama = ide pokok.", "🍌")
BI3I(1, 1, "Huruf besar yang dipakai di awal kalimat, nama orang, hari, bulan, dan tempat disebut huruf …", "kapital", "Huruf kapital.")
BI3I(1, 1, "Kata \"indonesia\" adalah nama negara, sehingga penulisan yang benar adalah …", "Indonesia", "Nama negara diawali huruf kapital.")
BI3I(1, 1, "Kalimat perintah diakhiri dengan tanda …", "seru;tanda seru;!;seru (!)", "Tanda seru (!).")
BI3I(2, 1, "Bersifat khayalan dan tidak masuk akal di dunia nyata. Itu ciri kalimat …", "fiksi", "Fiksi.")
BI3I(2, 1, "\"Sekolahku terletak di Kabupaten Tabanan.\" Kalimat tersebut termasuk kalimat …", "fakta", "Bisa dibuktikan = fakta.")
BI3I(2, 1, "\"Wayan memasak sayur di dapur.\" Kata yang menempati predikat adalah …", "memasak", "Predikat = kegiatan = memasak.")
BI3I(3, 1, "Ciri kalimat tunggal adalah memiliki satu kata …", "kerja;predikat;kata kerja", "Satu predikat (kata kerja).")
BI3I(2, 2, "Ide pokok disebut juga …", "gagasan utama;gagasan pokok;ide utama;pikiran utama;gagasan", "Gagasan utama.")
BI3I(3, 2, "Agar menemukan ide pokok, kita membaca teks dengan …", "teliti;cermat;saksama;seksama", "Membaca dengan teliti.")
U(3, "bahasa_indonesia", 1, "Buatlah satu kalimat dengan menggunakan tanda baca koma!", "Contoh: Ibu membeli apel, jeruk, dan pisang di pasar.", [","])

# =====================================================================================
# KELAS 3 · TIK  (Penilaian: sikap di depan komputer & mengetik 10 jari → Bab 1/2 · pengolah kata → Bab 2)
# =====================================================================================
T3 = lambda *a, **k: M(3, "tik", *a, **k)
T3I = lambda *a, **k: I(3, "tik", *a, **k)
T3(1, 1, "Budi duduk tegak saat menggunakan komputer dan melihat layar sejajar dengan mata. Sikap Budi adalah …", "sudah benar", ["salah", "tidak baik", "berbahaya"], "Duduk tegak dan layar sejajar mata itu sikap yang benar.", "🧑‍💻")
T3(1, 1, "Cara yang benar saat di depan komputer adalah …", "badan tegak dan leher lurus", ["jarak monitor dekat dengan mata", "punggung membungkuk", "satu kaki diangkat ke kursi"], "Badan tegak, leher lurus.")
T3(2, 1, "Dodi duduk membungkuk saat menggunakan komputer setiap hari. Akibatnya Dodi bisa mengalami …", "sakit punggung", ["bahagia", "pintar", "tinggi"], "Membungkuk terus-menerus membuat punggung sakit.")
T3(2, 2, "Riko mengetik hanya dengan dua jari sehingga lambat. Agar cepat, Riko harus …", "menggunakan 10 jari", ["bermain", "tidur", "diam"], "Mengetik 10 jari lebih cepat.", "⌨️")
T3(2, 2, "Tombol W S X diketik dengan jari …", "manis kiri", ["manis kanan", "telunjuk kiri", "tengah kiri"], "W, S, X ada di lajur jari manis kiri.")
T3(2, 2, "Tombol Y U H J N M diketik dengan jari …", "telunjuk kanan", ["telunjuk kiri", "kelingking kanan", "manis kanan"], "Telunjuk kanan menjaga J dan tombol di sekitarnya.")
T3(2, 2, "Jari tengah kiri digunakan untuk mengetik huruf …", "E D C", ["A Q Z", "W S X", "I K"], "Jari tengah kiri: E, D, C.")
T3(1, 2, "Contoh program pengolah kata adalah …", "Microsoft Word", ["Calculator", "Paint", "Media Player"], "Word dipakai untuk menulis dokumen.")
T3(1, 2, "Ikon New digunakan untuk …", "membuat dokumen baru", ["membuka dokumen lama", "menyimpan dokumen", "mencetak dokumen"], "New = baru.")
T3(1, 2, "Ikon Save berfungsi untuk …", "menyimpan dokumen", ["menghapus tulisan", "mengubah warna tulisan", "membuat tabel"], "Save = simpan.", "💾")
T3(1, 2, "Ikon Bold digunakan untuk …", "menebalkan tulisan", ["memiringkan tulisan", "menghapus tulisan", "menggaris bawahi tulisan"], "Bold (B) = tebal.")
T3(1, 2, "Ikon Text Color berfungsi untuk …", "mengganti warna teks", ["mengubah warna latar halaman", "menghapus warna teks", "mengubah ukuran kertas"], "Text Color = warna tulisan.")
T3(1, 2, "Jika ingin membuat tulisan lebih besar, kita menggunakan …", "Font Size", ["New", "Save", "Picture"], "Font Size = ukuran huruf.")
T3(2, 2, "Dodi ingin memasukkan foto kegiatan sekolah ke dalam dokumen. Fitur yang tepat adalah …", "Picture", ["Bullets", "Numbering", "Underline"], "Picture untuk menyisipkan gambar/foto.", "🖼️")
T3(3, 2, "Lina ingin tulisannya rapi di sisi kiri DAN kanan. Lina sebaiknya menggunakan …", "Justify", ["Center", "Align Right", "Align Left"], "Justify = rata kiri-kanan.")
T3(2, 2, "Fitur Bullets digunakan untuk membuat daftar dengan …", "simbol atau titik di depan setiap baris", ["nomor urut 1, 2, 3", "huruf yang ditebalkan", "warna yang berbeda"], "Bullets = tanda titik/simbol; nomor urut memakai Numbering.")
U(3, "tik", 1, "Sebutkan sikap yang baik saat menggunakan komputer!", "Duduk tegak, layar sejajar dengan mata, dan jarak mata ke layar tidak terlalu dekat.", ["tegak", "sejajar", "jarak"])
U(3, "tik", 1, "Mengapa kita tidak boleh menggunakan komputer terlalu lama?", "Karena mata bisa lelah dan badan menjadi pegal/sakit.", ["mata", "lelah", "sakit"])
T3I(2, 2, "Jari kelingking kiri digunakan untuk mengetik huruf …", "Q A Z;QAZ;Q, A, Z;Q,A,Z;Q A dan Z;Q, A, dan Z", "Kelingking kiri: Q, A, Z.")
T3I(2, 2, "Jari tengah kanan digunakan untuk mengetik huruf …", "I K;IK;I, K;I,K;I dan K;I K ,", "Jari tengah kanan: I, K (dan tanda koma).")
T3I(2, 2, "Y H U J N M ditekan menggunakan jari …", "telunjuk kanan", "Telunjuk kanan.")
T3I(1, 2, "Ikon Center digunakan untuk membuat tulisan rata …", "tengah;rata tengah", "Center = rata tengah.")
T3I(1, 2, "Ikon Italic digunakan untuk membuat tulisan menjadi …", "miring;tulisan miring;huruf miring", "Italic = miring.")
T3I(1, 2, "Ikon Underline berfungsi untuk memberikan … pada tulisan.", "garis bawah;garis di bawah;garis", "Underline = garis bawah.")
T3I(1, 2, "Font Size berfungsi untuk mengatur …", "ukuran huruf;ukuran tulisan;ukuran;besar kecil huruf;ukuran font", "Font Size = ukuran huruf.")

# =====================================================================================
# KELAS 3 · MATEMATIKA  (Bab 1 bilangan sampai ribuan · Bab 2 penjumlahan & pengurangan bersusun)
# =====================================================================================
M3 = lambda *a, **k: M(3, "matematika", *a, **k)
M3I = lambda *a, **k: I(3, "matematika", *a, **k)
def susun(a, b, op):
    r = a + b if op == "+" else a - b
    return f"{a:,}".replace(",", ".") + f" {op} " + f"{b:,}".replace(",", ".") + f" = {r}"
# Latihan formatif Bab 2 (penjumlahan susun pendek) + Penilaian harian
for a, b in [(125, 235), (346, 152), (278, 315), (507, 286), (425, 163), (345, 132), (376, 241), (157, 398)]:
    M3I(2 if (a % 10 + b % 10) < 10 else 3, 2, f"Hitung dengan cara susun pendek: {a} + {b} = …", str(a + b), susun(a, b, "+") + ".")
for a, b in [(568, 274), (976, 358), (850, 427)]:
    M3I(3, 2, f"Hitung dengan cara susun pendek: {a} − {b} = …", str(a - b), susun(a, b, "−") + ".")
M3I(3, 2, "… + 175 = 408. Bilangan yang tepat adalah …", "233", "408 − 175 = 233.")
M3I(3, 2, "263 + … = 519. Bilangan yang tepat adalah …", "256", "519 − 263 = 256.")
M3I(3, 2, "… − 321 = 424. Bilangan yang tepat adalah …", "745", "424 + 321 = 745.")
M3I(3, 2, "693 − … = 447. Bilangan yang tepat adalah …", "246", "693 − 447 = 246.")
for t, ans, ex in [
  ("Ibu membeli 125 buah jeruk dan 234 buah apel. Jumlah buah yang dibeli Ibu adalah … buah.", 359, "125 + 234 = 359."),
  ("Di perpustakaan ada 325 buku cerita dan 148 buku pelajaran. Jumlah seluruh buku adalah … buku.", 473, "325 + 148 = 473."),
  ("Rina memiliki 245 stiker. Kakaknya memberi 125 stiker lagi. Sekarang Rina memiliki … stiker.", 370, "245 + 125 = 370."),
  ("Sebuah toko menjual 315 pensil hari Senin dan 275 pensil hari Selasa. Jumlah pensil yang terjual adalah …", 590, "315 + 275 = 590. Hati-hati menyimpan: 5 + 5 = 10, simpan 1 ke puluhan."),
  ("Pak Budi memanen 426 buah mangga dan 157 buah jeruk. Jumlah seluruh buah yang dipanen adalah … buah.", 583, "426 + 157 = 583."),
  ("Nyoman membeli 245 butir telur. Made membelikan lagi 134 butir. Jumlah seluruh telur sekarang adalah … butir.", 379, "245 + 134 = 379."),
  ("Perpustakaan sekolah memiliki 385 buku cerita, lalu menerima sumbangan 248 buku. Jumlah buku cerita sekarang adalah … buku.", 633, "385 + 248 = 633."),
  ("Di peternakan ada 586 ekor bebek. Hari ini dijual 352 ekor. Sisa bebek yang belum terjual adalah … ekor.", 234, "586 − 352 = 234."),
  ("Pak Nyoman mempunyai 715 kelereng. Terjual 428 buah. Sisa kelereng Pak Nyoman adalah … buah.", 287, "715 − 428 = 287. Pinjam dari puluhan dan ratusan."),
  ("Sebuah SD memiliki 524 siswa laki-laki dan 398 siswa perempuan. Selisih jumlah siswa laki-laki dan perempuan adalah … siswa.", 126, "524 − 398 = 126.")]:
    M3I(3, 2, t, str(ans), ex)
# Sumatif lingkup materi: bilangan sampai 10.000
M3(2, 1, "Nama bilangan 2.746 adalah …", "dua ribu tujuh ratus empat puluh enam", ["dua ribu tujuh ratus enam puluh empat", "dua ribu enam ratus empat puluh tujuh", "tujuh ribu dua ratus empat puluh enam"], "2 ribuan, 7 ratusan, 4 puluhan, 6 satuan.", **ID)
M3I(2, 1, "Lambang bilangan dari \"sembilan ribu tiga ratus dua puluh lima\" adalah …", "9.325;9325", "9.325.")
M3(2, 1, "Bilangan 4.608 dibaca …", "empat ribu enam ratus delapan", ["empat ribu enam ratus delapan puluh", "empat ribu enam puluh delapan", "empat ratus enam puluh delapan"], "Angka 0 di puluhan tidak dibaca.", **ID)
M3I(2, 1, "Bilangan yang terdiri dari 7 ribuan, 5 ratusan, 2 puluhan, dan 8 satuan adalah …", "7.528;7528", "7.000 + 500 + 20 + 8 = 7.528.")
M3(2, 1, "Tanda yang tepat untuk 5.437 … 5.473 adalah …", "5.437 < 5.473", ["5.437 > 5.473", "5.437 = 5.473", "5.473 < 5.437"], "Ribuan & ratusan sama; puluhan 3 < 7.", **ID)
M3(2, 1, "Tanda yang tepat untuk 8.625 … 8.265 adalah …", "8.625 > 8.265", ["8.625 < 8.265", "8.625 = 8.265", "8.265 > 8.625"], "Ratusan 6 > 2.", **ID)
M3(3, 1, "Urutan dari TERKECIL ke terbesar: 2.845, 2.485, 2.548, 2.854 adalah …", "2.485, 2.548, 2.845, 2.854", ["2.854, 2.845, 2.548, 2.485", "2.485, 2.845, 2.548, 2.854", "2.548, 2.485, 2.845, 2.854"], "Bandingkan ratusan dulu, lalu puluhan.", **ID)
M3(3, 1, "Urutan dari TERBESAR ke terkecil: 7.315, 7.531, 7.153, 7.351 adalah …", "7.531, 7.351, 7.315, 7.153", ["7.153, 7.315, 7.351, 7.531", "7.531, 7.315, 7.351, 7.153", "7.351, 7.531, 7.315, 7.153"], "Ratusan terbesar dulu: 5, lalu 3 (puluhan 5 > 1), lalu 1.", **ID)
M3(2, 1, "Pada bilangan 6.284, angka 2 menempati tempat …", "ratusan", ["ribuan", "puluhan", "satuan"], "6 ribuan, 2 ratusan, 8 puluhan, 4 satuan.", **ID)
M3(2, 1, "Pada bilangan 9.573, angka 5 memiliki nilai …", "500", ["5", "50", "5.000"], "5 di tempat ratusan bernilai 500.", **ID)
M3(2, 1, "Nilai angka 8 pada bilangan 3.842 adalah …", "800", ["8", "80", "8.000"], "8 di tempat ratusan.", **ID)
M3(2, 1, "Nilai angka 4 pada bilangan 6.419 adalah …", "400", ["4", "40", "4.000"], "4 di tempat ratusan.", **ID)
for tempat, ans in [("ribuan", "5"), ("ratusan", "3"), ("puluhan", "2"), ("satuan", "7")]:
    M3I(1, 1, f"Angka yang menempati tempat {tempat} pada 5.327 adalah …", ans, "5.327 = 5 ribuan, 3 ratusan, 2 puluhan, 7 satuan.")
M3(3, 1, "Pada bilangan 7.648, angka 6 menempati tempat … dan nilainya …", "ratusan, nilainya 600", ["puluhan, nilainya 60", "ribuan, nilainya 6.000", "ratusan, nilainya 6"], "7 ribuan, 6 ratusan → 600.", **ID)
M3(2, 1, "Uraian bilangan 3.725 berdasarkan nilai tempatnya adalah …", "3.000 + 700 + 20 + 5", ["3.000 + 70 + 20 + 5", "300 + 700 + 20 + 5", "3 + 7 + 2 + 5"], "3 ribuan, 7 ratusan, 2 puluhan, 5 satuan.", **ID)
M3(3, 1, "Uraian bilangan 9.406 berdasarkan nilai tempatnya adalah …", "9.000 + 400 + 6", ["9.000 + 40 + 6", "900 + 400 + 6", "9.000 + 400 + 60"], "Puluhannya 0, jadi tidak ada puluhan.", **ID)
M3I(2, 1, "Bilangan yang terbentuk dari 6.000 + 800 + 30 + 4 adalah …", "6.834;6834", "6.834.")
M3I(3, 1, "Bilangan yang terbentuk dari 4.000 + 500 + 7 adalah …", "4.507;4507", "Tidak ada puluhan, jadi tulis 0: 4.507.")
M3(2, 1, "Bentuk penjumlahan nilai tempat dari 8.263 adalah …", "8.000 + 200 + 60 + 3", ["8.000 + 200 + 6 + 3", "800 + 200 + 60 + 3", "8.000 + 2.000 + 60 + 3"], "8 ribuan, 2 ratusan, 6 puluhan, 3 satuan.", **ID)
M3(3, 1, "Beni menulis 5.742 = 5.000 + 700 + 40 + 2. Apakah jawaban Beni benar?", "Benar", ["Salah, seharusnya 5.000 + 700 + 4 + 2", "Salah, seharusnya 500 + 700 + 40 + 2", "Salah, seharusnya 5.000 + 70 + 40 + 2"], "5 ribuan, 7 ratusan, 4 puluhan, 2 satuan — sudah benar.", **ID)

# =====================================================================================
# buang soal yang sudah ada di bank, lalu simpan
# =====================================================================================
norm = lambda s: re.sub(r"[^a-z0-9]", "", str(s).lower())
def key(q):
    a = q["choices"][q["answer"]] if q.get("type", "mc") == "mc" else q["answer"]
    return norm(q["q"]), norm(a)
def existing(g, s):
    f = f"data/kelas{g}/{s}.json"
    qs = [q for q in json.load(open(f, encoding="utf-8"))["questions"] if not q.get("lembar")] if os.path.exists(f) else []
    tp = f"data/_sumber/kelas{g}_tp.json"
    if os.path.exists(tp): qs += json.load(open(tp, encoding="utf-8")).get(s, [])
    return [key(q) for q in qs]
def dedupe(g, s, qs):
    seen, keep, drop = existing(g, s), [], 0
    for q in qs:
        kq, ka = key(q)
        if any(ka == a and (kq == x or difflib.SequenceMatcher(None, kq, x).ratio() > 0.86) for x, a in seen): drop += 1; continue
        seen.append((kq, ka)); keep.append(q)
    return keep, drop

for g in (1, 3):
    res = {}
    for s, qs in OUT[g].items():
        res[s], drop = dedupe(g, s, qs)
        print(f"kelas {g} {s:18} +{len(res[s]):3}  (dobel dilewati: {drop})")
    json.dump(res, open(f"data/_sumber/kelas{g}_lembar.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

for g in (1, 3):
    f = f"data/kelas{g}/matematika.json"
    d = json.load(open(f, encoding="utf-8"))
    MATH[g], drop = dedupe(g, "matematika", MATH[g])
    d["questions"] = [q for q in d["questions"] if not q.get("lembar")] + MATH[g]
    for i, q in enumerate(d["questions"]): q["id"] = f"k{g}-matematika-{i+1:03d}"
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"kelas {g} matematika         +{len(MATH[g]):3}  (dobel dilewati: {drop})")
