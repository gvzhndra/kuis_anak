"""Mini materi 📖 Belajar Dulu kelas 1 untuk Matematika, Bahasa Indonesia, Agama Hindu, dan PJOK.
Isi diringkas dari ulangan/LKPD sekolah. → data/kelas1/belajar_<mapel>.json
Jalankan: python3 tools/gen_belajar_k1_lain.py"""
import json

def W(word, info, **kw):
    d = {"en": word, "id": info}; d.update(kw); return d
def Q(q, right, wrong, ex, img=None, **kw):
    d = {"q": q, "choices": [right] + wrong, "answer": 0, "explain": ex}
    if img: d["img"] = img
    d.update(kw); return d
def R(title, rows, tip=None, say=None):
    d = {"type": "rule", "title": title, "rows": [dict(zip(("pic", "a", "b", "c"), (r[0], r[1], r[2] or r[1]) + tuple(r[3:]))) for r in rows]}
    if tip: d["tip"] = tip
    d["say"] = [{"text": say or (title + ". " + ". ".join(f"{r[1]}, {r[2]}" if r[2] else r[1] for r in rows)), "lang": "id"}]
    return d
def T(id, icon, color, title, sub, cards, quiz, steps=None, orders=None, mix=None):
    t = {"id": id, "icon": icon, "color": color, "title": title, "sub": sub, "cards": cards, "quiz": quiz}
    if steps: t["steps"] = steps
    if orders: t["orders"] = orders
    t["quizMix"] = mix if mix is not None else min(5, len(quiz))
    return t
def save(name, note, topics):
    json.dump({"title": "Belajar Dulu", "lang": "id", "note": note, "topics": topics},
              open(f"data/kelas1/{name}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, len(topics), "topik")

# ======================================================================== MATEMATIKA
ANG = ["satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh"]
EMO = ["🍎", "🐤", "⭐", "🍌", "🎈", "🐟", "🍓", "🚗", "🌸", "🍪"]
MAT = [
 T("angka", "🔢", "var(--c1)", "Membilang 1–10", "satu, dua, tiga … sepuluh",
   [W(ANG[n - 1], f"angka {n}", pic=EMO[n - 1] * n) for n in range(1, 11)],
   [Q("Lambang bilangan enam adalah …", "6", ["3", "5", "9"], "Enam = 6."),
    Q("Bilangan sebelum 8 adalah …", "7", ["9", "6", "10"], "… 7, 8 → sebelum 8 adalah 7."),
    Q("Bilangan sesudah 4 adalah …", "5", ["3", "6", "7"], "4, 5 → sesudah 4 adalah 5."),
    Q("Aku di angka 9, mundur 3 langkah ke kiri. Sekarang di angka …", "6", ["8", "7", "12"], "9 − 3 = 6."),
    Q("Jumlah jari pada kedua tangan kita adalah …", "10", ["5", "15", "8"], "5 + 5 = 10.", "🖐️🖐️")],
   steps=["cards", "match", "listen", "order", "quiz"],
   orders=[{"title": "Hitung maju 1 sampai 5", "icon": "➡️", "steps": [{"pic": f"{n}️⃣", "t": ANG[n - 1]} for n in range(1, 6)]},
           {"title": "Hitung mundur dari 10", "icon": "⬅️", "steps": [{"pic": "🔟" if n == 10 else f"{n}️⃣", "t": ANG[n - 1]} for n in range(10, 5, -1)]}], mix=3),
 T("banding", "⚖️", "var(--c2)", "Lebih Banyak, Lebih Sedikit", "membandingkan banyak benda",
   [R("Membandingkan", [("🍎🍎🍎🍎 · 🍌🍌", "lebih banyak", "4 apel lebih banyak dari 2 pisang"),
                        ("🍌🍌 · 🍎🍎🍎🍎", "lebih sedikit", "2 pisang lebih sedikit dari 4 apel"),
                        ("⚽⚽⚽ · 📕📕📕", "sama banyak", "3 bola sama banyak dengan 3 buku")]),
    R("Lebih dari, kurang dari", [("10 · 8", "10 lebih dari 8", "10 lebih besar"), ("5 · 7", "5 kurang dari 7", "5 lebih kecil"), ("6 · 6", "6 sama dengan 6", "")],
      "Hitung mundur dimulai dari angka yang paling besar.")],
   [Q("🧁🧁🧁🧁🧁 dan 🍬🍬🍬. Kue … daripada permen.", "lebih banyak", ["lebih sedikit", "sama banyak", "kurang"], "5 lebih banyak dari 3."),
    Q("Bilangan 10 … 8", "lebih dari", ["kurang dari", "sama dengan", "sebelum"], "10 lebih besar dari 8."),
    Q("Putu punya 6 kelereng, Made punya 6 kelereng. Kelereng Putu … kelereng Made.", "sama banyak dengan", ["lebih banyak dari", "lebih sedikit dari", "kurang dari"], "6 dan 6 sama banyak."),
    Q("Menghitung mundur dimulai dari angka yang paling …", "besar", ["kecil", "tengah", "sedikit"], "10, 9, 8, … dari yang besar."),
    Q("🐦🐦🐦 dan 🐇🐇🐇🐇🐇. Jumlah burung lebih … dari kelinci.", "sedikit", ["banyak", "besar", "sama"], "3 lebih sedikit dari 5.")], steps=["cards", "quiz"]),
 T("tambah", "➕", "var(--c3)", "Penjumlahan", "ditambah, digabung, maju",
   [R("Penjumlahan = digabung", [("🦆 + 🦆🦆", "1 + 2 = 3", "satu ditambah dua sama dengan tiga"), ("🍎🍎🍎 + 🍎🍎", "3 + 2 = 5", "tiga ditambah dua"),
                                ("➕", "simbol tambah", "dibaca ditambah")], "3 + 6 dibaca: tiga ditambah enam."),
    R("Penjumlahan di garis bilangan", [("➡️", "maju ke kanan", "4 + 2: mulai di 4, maju 2 langkah → 6"), ("🔁", "penjumlahan berulang", "🦋🦋 + 🦋🦋 = 2 + 2")]),
    R("Pasangan bilangan", [("⚪", "4 dan 3", "jika digabung menjadi 7"), ("⚪", "5 dan 3", "jika digabung menjadi 8")], "Soal cerita: tulis dulu kalimat matematikanya, misalnya 3 + 2 = 5.")],
   [Q("Operasi 3 + 6 dibaca …", "tiga ditambah enam", ["tiga dikurangi enam", "enam ditambah lima", "tiga kali enam"], "+ dibaca ditambah."),
    Q("Aku di angka 6, maju 4 langkah ke kanan. Sekarang di angka …", "10", ["9", "8", "2"], "6 + 4 = 10."),
    Q("Ada 4 mobil merah dan 4 mobil putih. Jumlah semua mobil …", "4 + 4 = 8", ["4 + 3 = 8", "4 + 5 = 8", "4 − 4 = 0"], "4 + 4 = 8.", "🚗🚗🚗🚗🚙🚙🚙🚙"),
    Q("Robin punya 3 mangga, ibu memberi 2 lagi. Mangga Robin sekarang …", "5", ["3", "4", "6"], "3 + 2 = 5.", "🥭🥭🥭 + 🥭🥭"),
    Q("🦋🦋 dan 🦋🦋. Penjumlahan berulangnya …", "2 + 2", ["3 + 3", "4 + 4", "2 − 2"], "Dua kelompok berisi 2.")], steps=["cards", "quiz"]),
 T("kurang", "➖", "var(--c4)", "Pengurangan", "diambil, berkurang, mundur",
   [R("Pengurangan = diambil", [("🍊🍊🍊🍊🍊🍊🍊 − 🍊", "7 − 1 = 6", "dimakan ibu 1, sisa 6"), ("➖", "simbol kurang", "jumlahnya menjadi berkurang"),
                                ("⬅️", "garis bilangan", "10 − 2: mulai di 10, mundur 2 → 8")]),
    R("Pengurangan kebalikan penjumlahan", [("🔄", "6 + 3 = 9", "maka 9 − 3 = 6"), ("🔄", "8 + 2 = 10", "maka 10 − 2 = 8"), ("⚪", "9 = 5 + …", "9 − 5 = 4")],
      "Selisih 8 dan 4 adalah 8 − 4 = 4.")],
   [Q("Simbol pengurangan adalah …", "−", ["+", "=", "×"], "Kurang = −."),
    Q("Lima dikurangi tiga sama dengan dua ditulis …", "5 − 3 = 2", ["5 − 2 = 3", "5 + 3 = 8", "3 − 5 = 2"], "5 − 3 = 2."),
    Q("Jika 6 + 3 = 9, maka 9 − 3 = …", "6", ["4", "5", "3"], "Kebalikan penjumlahan."),
    Q("Aku di angka 10, mundur 2 langkah ke kiri. Sekarang di angka …", "8", ["12", "7", "6"], "10 − 2 = 8."),
    Q("Nesya punya 7 jeruk, dimakan ibu 1. Sisa jeruk …", "6", ["8", "7", "5"], "7 − 1 = 6.", "🍊")], steps=["cards", "quiz"]),
 T("bentuk", "🔺", "var(--c6)", "Bangun Datar", "lingkaran, segitiga, segi empat",
   [W("lingkaran", "tidak punya sudut, garisnya lengkung", shape="circle", note="contoh: roda, bola, jam"),
    W("segitiga", "3 sisi lurus dan 3 sudut", shape="triangle", note="contoh: atap rumah, potongan pizza"),
    W("segi empat", "4 sisi sama panjang (persegi)", shape="square", note="contoh: dadu, jendela"),
    W("persegi panjang", "4 sisi, dua panjang dua pendek", shape="rectangle", note="contoh: pintu, buku, papan tulis"),
    R("Menyusun & mengurai bentuk", [("🔺🔺", "menyusun bentuk", "2 segitiga disatukan jadi gambar rumah"), ("⬛✂️", "mengurai bentuk", "segi empat dipotong jadi 2 segitiga"),
                                    ("🍎🍅", "mengelompokkan", "apel merah dan tomat merah sama warnanya")])],
   [Q("Benda berbentuk segi empat adalah …", "pintu", ["roda", "tenda", "bola"], "Pintu berbentuk segi empat.", "🚪"),
    Q("Segitiga memiliki … sisi lurus.", "3", ["2", "4", "5"], "Segitiga: 3 sisi, 3 sudut."),
    Q("Bentuk yang garisnya lengkung dan tidak bersudut adalah …", "lingkaran", ["segitiga", "segi empat", "persegi panjang"], "Lingkaran tidak bersudut."),
    Q("Rina menyatukan 2 segitiga menjadi rumah. Kegiatan Rina disebut …", "menyusun bentuk", ["mengurai bentuk", "mengelompokkan", "menghitung"], "Disatukan = menyusun."),
    Q("Bangunan 🏠 terbentuk dari …", "segitiga dan segi empat", ["segitiga dan lingkaran", "segi empat dan lingkaran", "lingkaran saja"], "Atap segitiga, badan segi empat.")], mix=3)]
save("belajar_matematika", "Mini materi Matematika kelas 1, diringkas dari ulangan sekolah. Ketuk kartu untuk mendengar.", MAT)

# ======================================================================== BAHASA INDONESIA
BIN = [
 T("vokal", "🔤", "var(--c1)", "Huruf Vokal & Kapital", "a i u e o, huruf besar",
   [R("Huruf vokal", [("🅰️", "a  i  u  e  o", "ada 5 huruf vokal"), ("🐴", "keledai", "huruf vokalnya e, a, i"), ("🔡", "huruf lainnya", "disebut konsonan")]),
    R("Huruf kapital = huruf besar", [("🅱️", "b → B", "huruf kapital b adalah B"), ("📝", "awal kalimat", "Anak-anak bermain."), ("👦", "nama orang", "Beni, Siti, Wayan")],
      "Huruf kedua dalam abjad adalah b.")],
   [Q("Huruf vokal ada … buah.", "5", ["3", "4", "26"], "a, i, u, e, o."),
    Q("Huruf vokal pada kata \"keledai\" adalah …", "e, a, i", ["k, l, d", "l, d, i", "a, u, o"], "k-e-l-e-d-a-i."),
    Q("Huruf besar disebut juga huruf …", "kapital", ["vokal", "konsonan", "kecil"], "Huruf besar = kapital."),
    Q("Huruf kapital dari \"l\" adalah …", "L", ["I", "K", "J"], "l → L."),
    Q("Huruf kedua dalam abjad adalah …", "b", ["d", "c", "a"], "a, b, c, …")], steps=["cards", "quiz"]),
 T("awal", "🅰️", "var(--c2)", "Huruf Awal", "bola diawali huruf b",
   [W("bola", "diawali huruf b", pic="⚽"), W("apel", "diawali huruf a", pic="🍎"), W("ikan", "diawali huruf i", pic="🐟"),
    W("ular", "diawali huruf u", pic="🐍"), W("ember", "diawali huruf e", pic="🪣"), W("lalat", "diawali huruf l", pic="🪰"), W("cicak", "diawali huruf c", pic="🦎"), W("bintang", "diawali huruf b", pic="⭐")],
   [Q("Hewan yang diawali huruf l adalah …", "lalat", ["ular", "cicak", "kodok"], "l-a-l-a-t.", "🪰"),
    Q("Rangkaian huruf b-a-l-o-n membentuk kata …", "balon", ["bola", "bolu", "botol"], "b-a-l-o-n = balon.")], mix=2),
 T("suku", "🧩", "var(--c3)", "Suku Kata", "bo-la, ha-ri-mau, ca-cing",
   [R("Suku kata", [("⚽", "bo – la", "2 suku kata"), ("🪆", "bo – ne – ka", "3 suku kata"), ("🐯", "ha – ri – mau", "3 suku kata"), ("🌙", "bu – lan", "bukan bul-an")],
      "Suku kata dirangkai menjadi kata. Kata dirangkai menjadi kalimat."),
    R("Suku kata ha hi hu he ho", [("📅", "ha – ri", "hari"), ("👃", "hi – dung", "hidung"), ("🌧️", "hu – jan", "hujan"), ("🐾", "he – wan", "hewan"), ("🎨", "ho – bi", "hobi")]),
    R("Suku kata ca ci cu ce co", [("🌶️", "ca – bai", "cabai"), ("🦎", "ci – cak", "cicak"), ("🧼", "cu – ci", "cuci"), ("👖", "ce – la – na", "celana"), ("✅", "co – ba", "coba")])],
   [Q("Suku kata dari kata boneka adalah …", "bo-ne-ka", ["bon-e-ka", "bone-ka", "b-o-n-e-k-a"], "bo-ne-ka."),
    Q("Kata \"ha-ri-mau\" memiliki … suku kata.", "3", ["1", "2", "4"], "ha, ri, mau."),
    Q("Suku kata awal kata cicak adalah …", "ci", ["ca", "ce", "co"], "ci-cak."),
    Q("Cara membaca suku kata \"katak\" adalah …", "ka-tak", ["k-atak", "kat-ak", "kata-k"], "ka-tak."),
    Q("Suku kata dirangkai menjadi …", "kata", ["huruf", "kalimat", "angka"], "Suku kata → kata.")], steps=["cards", "quiz"]),
 T("tanda", "❓", "var(--c4)", "Tanda Baca", "titik, tanya, seru",
   [R("Tanda baca", [(".", "titik ( . )", "akhir kalimat berita: Aku makan."), ("?", "tanya ( ? )", "kalimat tanya: Siapa nama ibumu?"), ("!", "seru ( ! )", "kalimat perintah atau perasaan: Tolong tutup pintu!"),
                     (",", "koma ( , )", "jeda: Ibu membeli apel, jeruk, dan pisang.")])],
   [Q("Siapa nama ibumu (…) Tanda yang tepat adalah …", "tanda tanya (?)", ["titik (.)", "koma (,)", "seru (!)"], "Kalimat tanya pakai ?."),
    Q("\"Tolong tutup pintu itu ….\" Tanda yang tepat adalah …", "tanda seru (!)", ["tanda tanya (?)", "koma (,)", "titik dua (:)"], "Perintah pakai !."),
    Q("Tanda titik dipakai di akhir kalimat …", "berita", ["tanya", "seru", "panggilan"], "Kalimat berita diakhiri titik.")], steps=["cards", "quiz"]),
 T("bunyi", "🔊", "var(--c5)", "Bunyi di Sekitar", "kukuruyuk, petok, kwek",
   [W("kukuruyuk", "suara ayam jantan", pic="🐓"), W("petok petok", "suara ayam betina", pic="🐔"), W("kwek kwek", "suara bebek", pic="🦆"),
    W("krok krok", "suara katak", pic="🐸"), W("meong", "suara kucing", pic="🐈"), W("mooh", "suara sapi", pic="🐄"), W("byur byur", "bunyi ombak", pic="🌊")],
   [Q("Kukuruyuk termasuk suara …", "ayam jantan", ["ayam betina", "bebek", "sapi"], "Kukuruyuk = ayam jantan."),
    Q("Byur byur byur adalah bunyi …", "ombak", ["angin", "hujan", "kodok"], "Bunyi ombak.", "🌊")], mix=2),
 T("gerak", "🐸", "var(--c6)", "Gerak Hewan", "melompat, melata, merayap",
   [W("melompat", "seperti kodok", pic="🐸"), W("melata", "seperti ular", pic="🐍"), W("merayap", "seperti cicak", pic="🦎"),
    W("terbang", "seperti burung", pic="🐦"), W("berenang", "seperti ikan", pic="🐟"), W("berlari", "seperti kuda", pic="🐎"),
    R("Gerakan yang bisa kita lakukan", [("🚶", "berjalan", "berpindah tempat"), ("🏃", "berlari", ""), ("🦘", "melompat", "seperti main engklek"), ("🪣", "menimba", "gerakan menimba air")])],
   [Q("Gerakan saat bermain engklek adalah …", "melompat", ["berlari", "berjalan", "melata"], "Engklek = melompat pada kotak."),
    Q("Cara cicak bergerak adalah …", "merayap", ["melata", "berjalan", "terbang"], "Cicak merayap."),
    Q("Kata \"melompat\" terdiri dari … suku kata.", "3", ["2", "4", "1"], "me-lom-pat.")], mix=3),
 T("bersih", "🧼", "var(--c3)", "Awas Kuman!", "mandi, cuci tangan, gosok gigi",
   [R("Kuman", [("🦠", "kuman", "makhluk kecil yang tidak dapat dilihat mata"), ("🛁", "mandi", "sehari 2 kali"), ("🪥", "gosok gigi", "sebelum tidur, agar gigi tidak berlubang"),
                ("🧼", "cuci tangan", "sebelum makan dan sesudah bermain"), ("🏞️", "sungai kotor", "tegur dan bersihkan, jangan buang sampah")])],
   [Q("Makhluk hidup kecil yang tidak dapat dilihat mata disebut …", "kuman", ["kuku", "kuda", "kumbang"], "Kuman sangat kecil."),
    Q("Malas menggosok gigi membuat gigi …", "berlubang", ["kuat", "bersih", "putih"], "Gigi bisa berlubang."),
    Q("Aldo terjatuh di kubangan dan tubuhnya kotor. Aldo sebaiknya …", "mandi", ["makan", "tidur", "belajar"], "Tubuh kotor → mandi.")],
   steps=["cards", "order", "quiz"],
   orders=[{"title": "Urutan mencuci tangan", "icon": "🧼", "steps": [{"pic": "💧", "t": "basahi tangan"}, {"pic": "🧴", "t": "beri sabun"}, {"pic": "👐", "t": "gosok sela-sela jari"}, {"pic": "🚿", "t": "bilas dengan air bersih"}, {"pic": "🧻", "t": "keringkan dengan handuk"}]}]),
 T("tradisional", "🪀", "var(--c2)", "Permainan Tradisional", "engklek, congklak, egrang",
   [R("Permainan tradisional", [("🏛️", "dari daerah", "diwariskan turun-temurun"), ("🦶", "engklek", "melompat pada kotak dengan satu kaki"), ("🥥", "congklak", "biji dan papan berlubang"),
                                ("🎋", "egrang", "berjalan dengan bambu"), ("🪢", "lompat tali", "melompati tali")],
      "Bermain bersama melatih kerja sama. Harus adil dan menaati aturan. Setelah selesai, rapikan alat permainan.")],
   [Q("Permainan yang sudah ada sejak dahulu disebut permainan …", "tradisional", ["modern", "baru", "digital"], "Tradisional = sejak dahulu."),
    Q("Permainan yang menggunakan biji dan papan yaitu …", "congklak", ["egrang", "lompat tali", "engklek"], "Congklak."),
    Q("Permainan melompat dengan satu kaki disebut …", "engklek", ["congklak", "gobak sodor", "egrang"], "Engklek."),
    Q("Setelah selesai bermain, alat permainan sebaiknya …", "dirapikan", ["dibuang", "dibiarkan", "dirusak"], "Rapikan kembali.")], steps=["cards", "quiz"])]
save("belajar_bahasa_indonesia", "Mini materi Bahasa Indonesia kelas 1, diringkas dari ulangan sekolah. Ketuk kartu untuk mendengar.", BIN)

# ======================================================================== AGAMA HINDU
HIN = [
 T("ramayana", "🏹", "var(--c1)", "Cerita Ramayana", "Walmiki, Sapta Kanda, Ayodya",
   [R("Kitab Ramayana", [("📜", "bahasa Sanskerta", "bahasa kitab Ramayana"), ("✍️", "Maharsi Walmiki", "penulis Ramayana"), ("🚶", "Rama + Ayana", "perjalanan Sang Rama"),
                         ("7️⃣", "Sapta Kanda", "tujuh bagian kitab Ramayana")]),
    R("Tempat", [("🏰", "Ayodya", "kerajaan Sang Rama"), ("🏯", "Alengka", "kerajaan Rahwana"), ("🌉", "Situbanda", "jembatan buatan Rama dan pasukan kera"), ("🌳", "hutan", "Rama dan Laksmana di hutan 14 tahun")])] +
   [W("Rama", "putra mahkota Ayodya, berkulit biru, baik hati", pic="🏹"), W("Sita", "istri Rama yang setia dan sabar", pic="👸"),
    W("Laksmana", "adik Rama yang menemani ke hutan", pic="🤴"), W("Hanoman", "kera putih yang setia membantu Rama", pic="🐒"),
    W("Jatayu", "burung baik hati yang menolong Sita", pic="🦅"), W("Rahwana", "raja Alengka yang jahat, berkepala sepuluh", pic="👹"),
    W("Dewi Kosalya", "ibu Sang Rama", pic="👩‍👦")],
   [Q("Kitab Ramayana ditulis oleh …", "Maharsi Walmiki", ["Maharsi Vyasa", "Hanoman", "Dewi Sita"], "Walmiki."),
    Q("Tujuh bagian kitab Ramayana disebut …", "Sapta Kanda", ["Sapta Wara", "Sapta Rsi", "Tri Murti"], "Sapta Kanda."),
    Q("Jembatan yang dibangun Rama dan pasukan kera adalah …", "Situbanda", ["Suramadu", "Ampera", "Alengka"], "Situbanda.")], mix=3),
 T("dharma", "😇", "var(--c2)", "Dharma & Adharma", "sifat baik dan tidak baik",
   [R("Dharma = kebaikan", [("😊", "Rama, Sita, Laksmana", "sifat baik"), ("🐒", "Hanoman, Jatayu", "setia dan penolong"), ("🤝", "jujur dan baik hati", "sikap Dharma yang patut ditiru")]),
    R("Adharma = kejahatan", [("👹", "Rahwana", "jahat, menculik Sita"), ("😴", "Kumbhakarna", "raksasa adik Rahwana"), ("💥", "adharma", "membawa kehancuran")],
      "Dharma membawa kebaikan, adharma membawa kehancuran.")],
   [Q("Contoh sikap Dharma adalah …", "jujur dan baik hati", ["sombong dan jahat", "rakus dan pemalas", "suka berbohong"], "Dharma = baik."),
    Q("Tokoh berperilaku Adharma adalah …", "Rahwana", ["Rama", "Jatayu", "Hanoman"], "Rahwana jahat.")], steps=["cards", "quiz"]),
 T("trimurti", "🕉️", "var(--c3)", "Tri Murti", "Brahma, Wisnu, Siwa",
   [R("Tri Murti = tiga perwujudan Sang Hyang Widhi", [("🌱", "Dewa Brahma", "pencipta"), ("🛡️", "Dewa Wisnu", "pemelihara"), ("🔥", "Dewa Siwa", "pelebur")],
      say="Tri Murti. Dewa Brahma, pencipta. Dewa Wisnu, pemelihara. Dewa Siwa, pelebur.")],
   [Q("Sang Hyang Widhi sebagai pencipta diwujudkan oleh …", "Dewa Brahma", ["Dewa Wisnu", "Dewa Siwa", "Dewa Indra"], "Brahma = pencipta."),
    Q("Sang Hyang Widhi sebagai pemelihara diwujudkan oleh …", "Dewa Wisnu", ["Dewa Brahma", "Dewa Siwa", "Dewa Indra"], "Wisnu = pemelihara."),
    Q("Sang Hyang Widhi sebagai pelebur diwujudkan oleh …", "Dewa Siwa", ["Dewa Brahma", "Dewa Wisnu", "Dewa Indra"], "Siwa = pelebur."),
    Q("Tiga perwujudan Sang Hyang Widhi disebut …", "Tri Murti", ["Tri Mala", "Tri Kona", "Tri Kaya"], "Tri Murti.")], steps=["cards", "quiz"]),
 T("ciptaan", "🌏", "var(--c6)", "Ciptaan Sang Hyang Widhi", "makhluk hidup & benda mati",
   [W("manusia", "makhluk hidup, punya akal budhi", pic="🧒"), W("hewan", "makhluk hidup", pic="🐄"), W("tumbuhan", "makhluk hidup", pic="🌳"),
    W("benda mati", "batu, gunung, bulan, matahari, awan", pic="🪨"),
    R("Ciptaan dan buatan", [("🌏", "ciptaan Sang Hyang Widhi", "alam semesta dan isinya"), ("🏔️", "benda mati ciptaan", "gunung, batu, pasir, bulan"), ("🪑", "karya manusia", "meja, lemari, sepeda, rumah")]),
    R("Tempat hidup hewan", [("🐟", "di air", "ikan, buaya, udang"), ("🐄", "di darat", "sapi, kambing, kerbau"), ("🦋", "di udara", "burung, kupu-kupu, capung")])],
   [Q("Makhluk hidup paling sempurna karena memiliki akal budhi adalah …", "manusia", ["hewan", "tumbuhan", "batu"], "Manusia."),
    Q("Benda mati karya manusia adalah …", "lemari", ["matahari", "bulan", "gunung"], "Lemari dibuat manusia."),
    Q("Ciptaan Sang Hyang Widhi yang hidup di air …", "ikan, buaya, udang", ["sapi, kambing, kerbau", "burung, kupu-kupu", "ayam, bebek"], "Hidup di air.")], mix=3),
 T("sayang", "💚", "var(--c3)", "Menyayangi Ciptaan-Nya", "tumbuhan, hewan, sesama",
   [R("Menyayangi", [("💧🌱", "tumbuhan", "menyiram tanaman"), ("🍚🐈", "hewan", "memberi makan hewan"), ("🤝", "sesama manusia", "rukun, saling menghormati"),
                     ("🧹", "lingkungan", "menjaga kebersihan")]),
    R("Tidak menyayangi", [("🦶🌱", "menginjak tanaman", ""), ("🪓🌳", "merusak pohon", ""), ("🗑️🏞️", "buang sampah ke sungai", ""), ("👊", "berkelahi", ""), ("🌺✋", "memetik bunga sembarangan", "")])],
   [Q("Menyiram bunga adalah sikap menyayangi …", "tumbuhan", ["hewan", "manusia", "batu"], "Menyiram = tumbuhan."),
    Q("Cara menyayangi hewan adalah …", "memberi makan hewan", ["memukul hewan", "menendang hewan", "menangkap kupu-kupu"], "Beri makan."),
    Q("Yang TIDAK menyayangi ciptaan Sang Hyang Widhi adalah …", "berkelahi", ["menyiram tanaman", "memberi makan kucing", "membersihkan lingkungan"], "Berkelahi tidak baik.")], steps=["cards", "quiz"]),
 T("karma", "🙏", "var(--c4)", "Subha & Asubha Karma", "Tri Kaya Parisudha, Tri Mala",
   [R("Karma = perbuatan", [("😊", "Subha Karma", "perbuatan baik"), ("😠", "Asubha Karma", "perbuatan tidak baik")]),
    R("Tri Kaya Parisudha (harus disucikan)", [("💭", "Manacika", "pikiran yang baik, contoh: berdoa sungguh-sungguh"), ("💬", "Wacika", "ucapan yang baik, contoh: Om Swastyastu, terima kasih"),
                                                ("🤝", "Kayika", "perbuatan yang baik, contoh: menolong teman, belajar rajin")]),
    R("Tri Mala (harus dihindari)", [("😤", "Moha", "pikiran kotor: iri hati, sombong"), ("🗯️", "Mada", "perkataan kotor"), ("👎", "Kasmala", "perbuatan kotor")])],
   [Q("Pikiran yang baik disebut … Parisudha.", "Manacika", ["Wacika", "Kayika", "Moha"], "Manacika."),
    Q("Mengucapkan \"Om Swastyastu\" contoh … Parisudha.", "Wacika", ["Manacika", "Kayika", "Mada"], "Ucapan baik."),
    Q("Menolong teman yang jatuh contoh … Parisudha.", "Kayika", ["Manacika", "Wacika", "Kasmala"], "Perbuatan baik."),
    Q("Tiga perilaku kotor yang harus dihindari disebut …", "Tri Mala", ["Tri Murti", "Tri Kaya Parisudha", "Tri Kona"], "Tri Mala."),
    Q("Iri hati dan sombong adalah contoh …", "Moha", ["Mada", "Kasmala", "Wacika"], "Moha.")], steps=["cards", "quiz"])]
save("belajar_agama_hindu", "Mini materi Agama Hindu kelas 1, diringkas dari ulangan dan LKPD sekolah. Ketuk kartu untuk mendengar.", HIN)

# ======================================================================== PJOK
PJ = [
 T("ditempat", "🙆", "var(--c1)", "Gerak di Tempat", "non-lokomotor",
   [R("Gerak non-lokomotor = di tempat", [("🙆", "mengayun tangan", "tidak berpindah tempat"), ("🙇", "membungkuk", "menekuk badan ke depan"),
                                          ("🔄", "memutar badan / kepala", "ke kanan dan ke kiri"), ("🤸", "peregangan", "sambil menghitung 1 sampai 8")])],
   [Q("Gerak yang dilakukan tanpa berpindah tempat disebut gerak …", "non-lokomotor", ["lokomotor", "manipulatif", "berlari"], "Di tempat = non-lokomotor."),
    Q("Mengayunkan tangan termasuk gerak …", "non-lokomotor", ["lokomotor", "manipulatif", "berpindah"], "Dilakukan di tempat."),
    Q("Memutar kepala termasuk gerak …", "non-lokomotor", ["lokomotor", "manipulatif", "berjalan"], "Di tempat.")], steps=["cards", "quiz"]),
 T("berpindah", "🏃", "var(--c2)", "Gerak Berpindah Tempat", "lokomotor",
   [W("berjalan", "berpindah tempat dengan langkah perlahan", pic="🚶"), W("berlari", "berpindah tempat dengan langkah cepat", pic="🏃"),
    W("melompat", "bertolak dengan dua kaki", pic="🦘"), W("meloncat", "bertolak dengan satu kaki bergantian", pic="🦵"),
    R("Gerak lokomotor = berpindah tempat", [("🏫", "berjalan ke sekolah", "termasuk gerak lokomotor"), ("➖", "berjalan di garis lurus", "melatih keseimbangan")])],
   [Q("Gerak berpindah tempat disebut gerak …", "lokomotor", ["non-lokomotor", "manipulatif", "diam"], "Lokomotor."),
    Q("Melompat dilakukan menggunakan … saat bertolak.", "dua kaki", ["satu kaki", "dua tangan", "kepala"], "Dua kaki."),
    Q("Meloncat dilakukan menggunakan … secara bergantian.", "satu kaki", ["dua kaki", "dua tangan", "badan"], "Satu kaki bergantian."),
    Q("Berjalan di garis lurus melatih …", "keseimbangan", ["kecepatan", "suara", "kekuatan tangan"], "Keseimbangan.")], mix=3),
 T("benda", "⚽", "var(--c3)", "Gerak dengan Benda", "manipulatif",
   [W("menendang", "bola dengan kaki", pic="⚽"), W("melempar", "bola dengan tangan", pic="🤾"), W("menangkap", "bola dengan kedua tangan", pic="🧤"),
    W("memantulkan", "bola ke lantai", pic="🏀"),
    R("Gerak manipulatif", [("🪢", "memakai alat", "bola, tali, simpai (hula hoop)"), ("🎈", "memukul balon", "ke atas dengan tangan")])],
   [Q("Gerak yang menggunakan alat seperti bola, tali, dan simpai disebut gerak …", "manipulatif", ["lokomotor", "non-lokomotor", "berpindah"], "Manipulatif."),
    Q("Untuk bermain sepak bola kita perlu … bola.", "menendang", ["memeluk", "menyimpan", "menggigit"], "Menendang."),
    Q("Menangkap dan … adalah contoh gerak manipulatif dengan bola.", "melempar", ["berjalan", "tidur", "memutar kepala"], "Melempar.")], mix=3),
 T("aman", "🦺", "var(--c5)", "Berolahraga dengan Aman", "pemanasan & pendinginan",
   [R("Olahraga yang aman", [("🤸", "pemanasan", "sebelum berolahraga"), ("🧘", "pendinginan", "setelah berolahraga"), ("↔️", "menjaga jarak", "agar tidak bertabrakan"),
                             ("💪", "tubuh lebih kuat", "bermain sambil bergerak membuat sehat")])],
   [Q("Sebelum berolahraga kita melakukan …", "pemanasan", ["pendinginan", "tidur", "makan banyak"], "Pemanasan."),
    Q("Setelah berolahraga kita melakukan …", "pendinginan", ["pemanasan", "lomba lari", "berteriak"], "Pendinginan."),
    Q("Saat bergerak kita menjaga jarak agar tidak …", "bertabrakan", ["berkeringat", "senang", "lapar"], "Bertabrakan.")],
   steps=["cards", "order", "quiz"],
   orders=[{"title": "Urutan berolahraga", "icon": "🏅", "steps": [{"pic": "🤸", "t": "pemanasan"}, {"pic": "🏃", "t": "latihan inti (bermain, berlari)"}, {"pic": "🧘", "t": "pendinginan"}, {"pic": "💧", "t": "minum air dan istirahat"}]}])]
save("belajar_pjok", "Mini materi PJOK kelas 1, diringkas dari ulangan sekolah. Ketuk kartu untuk mendengar.", PJ)
