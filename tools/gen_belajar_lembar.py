"""Mini materi 📖 Belajar Dulu yang diringkas dari LEMBAR SOAL SEKOLAH (buku/_sumber_soal) — pasangan tools/gen_lembar.py.
- Kelas 1 Informatika & Bahasa Inggris: topik baru DITAMBAHKAN ke file materi yang sudah ada (topik lama tidak diubah).
- Kelas 1 Seni Rupa, Kelas 3 Bahasa Bali & Bahasa Indonesia: file materi baru + field "lessons" di file mapelnya.
Jalankan: python3 tools/gen_belajar_lembar.py  (aman diulang: topik buatan skrip ini diganti, bukan ditumpuk)"""
import json

def W(word, info, **kw):
    d = {"en": word, "id": info}; d.update(kw); return d
def Q(q, right, wrong, ex, img=None, **kw):
    d = {"q": q, "choices": [right] + wrong, "answer": 0, "explain": ex}
    if img: d["img"] = img
    d.update(kw); return d
def R(title, rows, tip=None, say=None, lang="id"):
    d = {"type": "rule", "title": title, "rows": [dict(zip(("pic", "a", "b", "c"), (r[0], r[1], r[2] or r[1]) + tuple(r[3:]))) for r in rows]}
    if tip: d["tip"] = tip
    d["say"] = [{"text": say or (title + ". " + ". ".join(f"{r[1]}, {r[2]}" if r[2] else r[1] for r in rows)), "lang": lang}]
    return d
def T(id, icon, color, title, sub, cards, quiz, steps=("cards", "quiz"), orders=None):
    t = {"id": id, "icon": icon, "color": color, "title": title, "sub": sub, "steps": list(steps), "cards": cards, "quiz": quiz, "quizMix": min(5, len(quiz)), "lembar": True}
    if orders: t["orders"] = orders
    return t
def load(path): return json.load(open(path, encoding="utf-8"))
def dump(path, d): json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def append(path, topics):
    d = load(path)
    d["topics"] = [t for t in d["topics"] if not t.get("lembar")] + topics
    dump(path, d); print(path, "+", len(topics), "topik →", len(d["topics"]))
def new(grade, subject, note, topics, lang="id"):
    name = "belajar_" + subject
    dump(f"data/kelas{grade}/{name}.json", {"title": "Belajar Dulu", "lang": lang, "note": note, "topics": topics})
    f = f"data/kelas{grade}/{subject}.json"; d = load(f)
    if d.get("lessons") != name:  # taruh "lessons" setelah "icon" supaya rapi
        d = {k: v for k, v in d.items() if k != "lessons"}
        d = dict(list(d.items())[:2] + [("lessons", name)] + list(d.items())[2:])
        dump(f, d)
    print(f"data/kelas{grade}/{name}.json", len(topics), "topik")

# ======================================================================== KELAS 1 · INFORMATIKA (tambahan)
TIK = [
 T("tikdulu", "📡", "var(--c5)", "TIK Dulu & Sekarang", "alat komunikasi tradisional & modern",
   [R("TIK = Teknologi Informasi dan Komunikasi", [("🗣️", "Komunikasi", "berbicara, bertegur sapa, berkirim kabar"),
                                                    ("🪘", "Tradisional", "cara lama, tanpa listrik"), ("📱", "Modern", "memakai listrik atau baterai")]),
    W("kentongan / kulkul", "tradisional — dipukul untuk memberi tanda", pic="🪘"), W("asap api", "tradisional — tanda dari jauh", pic="🔥💨"),
    W("surat", "tradisional — diantar pak pos", pic="✉️"), W("terompet", "tradisional — ditiup", pic="📯"),
    W("telepon", "modern — bicara jarak jauh", pic="☎️"), W("HP", "modern — telepon dan kirim pesan", pic="📱"),
    W("komputer & laptop", "modern", pic="💻"), W("radio & kamera", "modern", pic="📻📷")],
   [Q("TIK adalah singkatan dari …", "Teknologi Informasi dan Komunikasi", ["Tetikus Komputer", "Tombol Internet Komputer"], "TIK = Teknologi Informasi dan Komunikasi."),
    Q("Asap api dan daun lontar adalah alat komunikasi …", "tradisional", ["modern", "listrik"], "Cara lama = tradisional.", "🔥💨"),
    Q("Alat komunikasi modern butuh … supaya menyala.", "listrik", ["api", "air"], "Listrik atau baterai.", "🔌"),
    Q("Yang termasuk alat komunikasi modern adalah …", "HP", ["kentongan", "surat"], "HP = modern.", "📱"),
    Q("Mengirim pesan tertulis ke nenek yang jauh paling cepat memakai …", "telepon genggam", ["kentongan", "terompet"], "Pesan HP sampai dalam hitungan detik.")]),
 T("komputer", "🖥️", "var(--c1)", "Bagian Komputer", "monitor, CPU, keyboard, mouse",
   [W("monitor", "layar, menampilkan gambar dan tulisan", pic="🖥️"), W("CPU", "kotak 'otak' komputer, ada tombol power", svg="cpu"),
    W("keyboard", "papan ketik untuk mengetik", pic="⌨️"), W("mouse", "tetikus, menggerakkan kursor berbentuk panah", pic="🖱️"),
    R("Hardware, software, brainware", [("🖥️", "Hardware", "perangkat yang bisa dipegang"), ("💿", "Software", "program / aplikasi"),
                                        ("🧑‍💻", "Brainware", "orang yang memakai komputer")]),
    R("Jaga komputer", [("🔌", "Jangan cabut kabel", "saat komputer menyala, bisa rusak"), ("🍫", "Jangan makan-minum", "di dekat komputer")])],
   [Q("Bagian komputer yang menampilkan gambar adalah …", "monitor", ["mouse", "keyboard"], "Monitor = layar.", "🖥️"),
    Q("Benda ini disebut …", "keyboard", ["monitor", "mouse"], "Papan ketik.", "⌨️"),
    Q("Orang yang memakai komputer disebut …", "brainware", ["hardware", "software"], "Brainware = pengguna."),
    Q("Kursor mouse berbentuk gambar …", "panah", ["bintang", "bulan"], "Panah.", "🖱️"),
    Q("Langkah PERTAMA menyalakan komputer adalah …", "colokkan kabel ke listrik", ["tekan power monitor", "tunggu menyala"], "Kabel dulu, baru tombol power.", "🔌")],
   steps=("cards", "match", "listen", "order", "quiz"),
   orders=[{"title": "Menyalakan komputer", "icon": "🖥️", "steps": [{"pic": "🔌", "t": "colokkan kabel ke listrik"}, {"pic": "🔘", "t": "tekan tombol power CPU"},
                                                                    {"pic": "🖥️", "t": "tekan tombol power monitor"}, {"pic": "⏳", "t": "tunggu sampai menyala"}]}]),
 T("bandingkan", "⚖️", "var(--c3)", "Membandingkan, Mengelompokkan, Mengurutkan", "cara mengolah data",
   [R("Tiga cara mengolah data", [("⚖️", "Membandingkan", "mencari perbedaan: lebih besar, lebih kecil, lebih banyak, sama"),
                                  ("🧺", "Mengelompokkan", "memisahkan yang sama: warna, bentuk, jenis"),
                                  ("🔢", "Mengurutkan", "menyusun rapi: 1-2-3, A-B-C, kecil ke besar")]),
    W("lebih besar", "🏀 lebih besar daripada ⚽", pic="🏀⚽"), W("lebih banyak", "5 es krim lebih banyak dari 3", pic="🍦🍦🍦🍦🍦"),
    W("sama banyak", "6 ikan dan 6 ikan", pic="🐟🐟🐟"), W("kelompok buah", "pepaya, pisang — wortel itu sayur", pic="🍌🥭"),
    W("urut angka", "1, 2, 3, 6 (kecil ke besar)", pic="1️⃣2️⃣3️⃣"), W("urut huruf", "a, b, c, d, e", pic="🔤")],
   [Q("Menemukan perbedaan beberapa data disebut …", "membandingkan data", ["mengelompokkan data", "mengurutkan data"], "Mencari beda."),
    Q("Krayon ungu di kotak A, krayon biru di kotak B. Itu …", "mengelompokkan", ["mengurutkan", "mengacak"], "Dipisah menurut warna.", "🖍️"),
    Q("A – B – C – D – E adalah contoh …", "mengurutkan data", ["mengacak data", "membandingkan data"], "Urut abjad."),
    Q("1, 3, 2 diurutkan dari terkecil menjadi …", "1, 2, 3", ["3, 2, 1", "2, 1, 3"], "Kecil ke besar."),
    Q("Pepaya, pisang, wortel. Yang bukan buah adalah …", "wortel", ["pepaya", "pisang"], "Wortel sayur.", "🥕")]),
 T("komputasional", "🧠", "var(--c2)", "Berpikir Komputasional", "mengurai tugas besar jadi tugas kecil",
   [R("Berpikir komputasional", [("🧠", "Artinya", "berpikir runtut dan logis"), ("🧩", "Mengurai", "tugas besar dipecah jadi tugas kecil"),
                                 ("🔁", "Pola", "yang berulang teratur"), ("📝", "Algoritma", "urutan langkah")]),
    W("tugas besar: mandi pagi", "tugas kecil: menggosok gigi, memakai sabun", pic="🛁"),
    W("tugas besar: merapikan kamar", "masukkan mainan ke kotak, menyapu, rapikan buku", pic="🧸📦"),
    W("teh manis", "ambil gelas → masukkan gula → tuang air panas", pic="🍵"),
    W("memakai sepatu", "kaus kaki → sepatu → ikat tali", pic="👟")],
   [Q("Cara berpikir yang terstruktur dan logis disebut …", "berpikir komputasional", ["pola", "data"], "Berpikir komputasional."),
    Q("Salah satu tugas kecil dari mandi pagi adalah …", "menggosok gigi", ["memakai sepatu", "bermain bola"], "Bagian dari mandi."),
    Q("Agar tugas besar terasa ringan, kita …", "mengurainya menjadi tugas kecil", ["menangis", "membiarkannya"], "Dipecah jadi kecil-kecil."),
    Q("Membuat teh manis: langkah pertama …", "ambil gelas", ["tuang air panas", "minum teh"], "Siapkan gelas dulu.", "🍵")],
   steps=("cards", "order", "quiz"),
   orders=[{"title": "Merapikan kamar", "icon": "🛏️", "steps": [{"pic": "🧸", "t": "masukkan mainan ke kotak"}, {"pic": "📚", "t": "rapikan buku di rak"},
                                                               {"pic": "🧹", "t": "sapu lantai"}, {"pic": "✨", "t": "kamar bersih dan rapi"}]},
           {"title": "Mencuci tangan", "icon": "🧼", "steps": [{"pic": "🧼", "t": "pakai sabun di telapak tangan"}, {"pic": "👐", "t": "gosok tangan dan sela jari"},
                                                              {"pic": "🚿", "t": "bilas dengan air bersih"}, {"pic": "🧻", "t": "keringkan tangan"}]}]),
]
append("data/kelas1/belajar_tik.json", TIK)
d = load("data/kelas1/belajar_tik.json"); d["note"] = "Materi singkat Informatika: TIK, bagian komputer, data, pola, algoritma. Ketuk kartu untuk mendengar penjelasannya."; dump("data/kelas1/belajar_tik.json", d)

# ======================================================================== KELAS 1 · BAHASA INGGRIS (tambahan): angka 1–10
EN = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
IDN = ["satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh"]
PIC = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
INGG = [T("numbers", "🔢", "var(--c1)", "Numbers 1–10", "one, two … ten · before, after, minus",
   [W(EN[i], f"{IDN[i]} ({i + 1})", pic=PIC[i]) for i in range(10)] +
   [R("Before, after, minus", [("⬅️", "before", "sebelum", "The number before ten is nine."), ("➡️", "after", "sesudah", "The number after two is three."),
                               ("➖", "minus", "dikurangi", "Ten minus three is seven.")], say="Before. After. Minus. Ten minus three is seven.", lang="en")],
   [Q("\"Seven\" adalah angka …", "7", ["6", "9", "1"], "Seven = 7.", choiceLang="id"),
    Q("What is the number before ten?", "nine", ["eight", "eleven", "seven"], "9, 10."),
    Q("What is the number after two?", "three", ["one", "four", "five"], "2, 3."),
    Q("Ten minus one is …", "nine", ["eight", "ten", "seven"], "10 − 1 = 9."),
    Q("How many umbrellas?", "eight", ["six", "ten", "four"], "Ada 8.", "☂️☂️☂️☂️☂️☂️☂️☂️")],
   steps=("cards", "match", "listen", "quiz"))]
append("data/kelas1/belajar_bahasa_inggris.json", INGG)

# ======================================================================== KELAS 1 · SENI RUPA (baru)
SR = [
 T("alat", "✏️", "var(--c1)", "Alat Menggambar", "pensil, penghapus, penggaris …",
   [W("pensil grafit", "untuk membuat sketsa; isinya hitam, luarnya kayu", pic="✏️"), W("penghapus", "menghapus garis yang salah", svg="eraser"),
    W("penggaris", "membuat garis lurus", pic="📏"), W("rautan", "meruncingkan pensil", svg="sharpener"),
    W("spidol", "menebalkan gambar", pic="🖊️"), W("lem", "merekatkan kertas", svg="glue"), W("gunting", "memotong (bukan alat tulis)", pic="✂️"),
    R("Cara menggambar yang benar", [("🪑", "Duduk tegak", "jangan bungkuk"), ("✍️", "Pegang pensil", "dengan tiga jari"), ("💡", "Tempat terang", "agar mata sehat")])],
   [Q("Alat untuk membuat garis lurus adalah …", "penggaris", ["penghapus", "lem"], "Penggaris.", "📏"),
    Q("Pensil grafit berwarna …", "hitam", ["putih", "merah"], "Grafit hitam."),
    Q("Untuk menebalkan gambar kita pakai …", "spidol", ["rautan", "penghapus"], "Spidol."),
    Q("Posisi duduk saat menggambar sebaiknya …", "tegak", ["bungkuk", "jongkok"], "Duduk tegak."),
    Q("Benda untuk merekatkan kertas adalah …", "lem", ["gunting", "rautan"], "Lem.")],
   steps=("cards", "match", "listen", "quiz")),
 T("pewarna", "🖍️", "var(--c4)", "Pewarna Kering & Basah", "krayon, pensil warna, cat air",
   [R("Dua jenis pewarna", [("🖍️", "Pewarna kering", "tidak memakai air: krayon, pensil warna, pastel"), ("🎨", "Pewarna basah", "memakai air: cat air, cat akrilik, cat poster")]),
    W("krayon", "pastel minyak dari lilin, warnanya sedikit berminyak", pic="🖍️"), W("pensil warna", "pewarna kering", pic="✏️🌈"),
    W("cat air", "pewarna basah, dipakai dengan kuas", pic="🎨🖌️"),
    R("Teknik mewarnai", [("▦", "Arsir", "garis-garis berulang yang rapat"), ("⬛", "Blok", "warna pekat dan penuh")], "Pilih warna yang cocok: pisang 🍌 kuning, daun 🍃 hijau, langit biru.")],
   [Q("Krayon disebut juga …", "pastel minyak", ["grafit", "cat air"], "Pastel minyak.", "🖍️"),
    Q("Pewarna kering tidak memerlukan …", "air", ["warna", "kertas"], "Tanpa air."),
    Q("Yang termasuk pewarna basah adalah …", "cat air", ["krayon", "pensil warna"], "Cat air pakai air.", "🎨"),
    Q("Mewarnai secara pekat dan penuh disebut teknik …", "blok", ["arsir", "lipat"], "Blok."),
    Q("Pisang sebaiknya diwarnai …", "kuning", ["biru", "ungu"], "Pisang matang kuning.", "🍌")]),
 T("kolase", "🍂", "var(--c3)", "Kolase Bahan Alam", "menempel biji, daun, ranting",
   [R("Bahan alam", [("🌍", "Berasal dari alam", "ciptaan Tuhan, bukan buatan pabrik"), ("🧩", "Kolase", "karya dengan cara menempelkan bahan"),
                     ("📌", "Alat menempel", "lem")], "Plastisin BUKAN bahan alam (buatan pabrik). Tanah liat bahan alam yang lunak."),
    W("biji-bijian", "kacang hijau, jagung, beras", pic="🫘🌽"), W("daun kering", "warnanya cokelat", pic="🍂"),
    W("ranting kering", "berasal dari tumbuhan", pic="🌿"), W("tanah liat", "lunak, mudah dibentuk", pic="🟤")],
   [Q("Karya seni dengan cara menempelkan bahan disebut …", "kolase", ["lukisan", "patung"], "Kolase."),
    Q("Yang merupakan bahan alam adalah …", "daun kering", ["plastisin", "kertas warna"], "Daun dari tumbuhan.", "🍂"),
    Q("Bahan alam yang lunak dan mudah dibentuk adalah …", "tanah liat", ["batu bata", "ranting"], "Tanah liat."),
    Q("Kacang hijau termasuk bahan alam jenis …", "biji-bijian", ["daun", "ranting"], "Biji.", "🫘"),
    Q("Bahan alam merupakan ciptaan …", "Tuhan", ["pabrik", "manusia"], "Ciptaan Tuhan.")],
   steps=("cards", "match", "listen", "quiz")),
 T("lembaran", "📄", "var(--c5)", "Bahan Lembaran", "kertas, kain, plastik",
   [R("Bahan lembaran = bisa dipotong, dilipat, ditempel", [("📄", "Kertas", "dari serat kayu"), ("🧵", "Kain", "dari kapas atau wol, misalnya flanel"),
                                                            ("🛍️", "Plastik", "sulit terurai, misalnya pipet")]),
    W("origami", "seni melipat kertas", pic="🦢"), W("batik tulis", "digambar di kain dengan canting dan lilin", pic="🖌️🧵"),
    W("canting", "alat berisi lilin cair untuk membatik", svg="canting"),
    R("Teknik rintang warna", [("🕯️", "Lilin", "menahan (merintangi) warna"), ("👕", "Bisa di kain dan kertas", "tidak bisa di plastik")])],
   [Q("Seni melipat kertas disebut …", "origami", ["kolase", "batik"], "Origami.", "🦢"),
    Q("Bahan lembaran ada … jenis.", "tiga", ["dua", "lima"], "Kertas, kain, plastik."),
    Q("Kertas berasal dari …", "serat kayu", ["plastik", "wol"], "Serat kayu."),
    Q("Batik tulis dibuat dengan …", "canting dan lilin", ["gunting dan lem", "krayon"], "Canting + lilin."),
    Q("Pipet berasal dari bahan lembaran …", "plastik", ["kain", "kertas"], "Plastik.", "🥤")]),
]
new(1, "seni_rupa", "Mini materi Seni Rupa kelas 1, diringkas dari penilaian sumatif sekolah. Ketuk kartu untuk mendengar.", SR)

# ======================================================================== KELAS 3 · BAHASA BALI (baru)
BB3 = [
 T("buron", "🐄", "var(--c3)", "Adan Buron", "nama hewan, amahan, tata cara endah",
   [W("sampi", "sapi · ngamah padang (rumput) · memanak", pic="🐂"), W("kambing", "kambing · ngamah don-donan · memanak", pic="🐐"),
    W("cicing / kuluk", "anjing · ngamah tulang · memanak", pic="🐕"), W("meong", "kucing · ngamah be (ikan) · memanak", pic="🐈"),
    W("bojog", "monyet · ngamah biu (pisang) · memanak", pic="🐒"), W("celeng", "babi · memanak di kandang", pic="🐖"),
    W("siap", "ayam · ngamah jagung · mataluh", pic="🐓"), W("kedis", "burung · ngamah padi · mataluh di sebun", pic="🐦"),
    W("bebek", "itik · mataluh", pic="🦆"), W("bikul", "tikus · memanak", pic="🐀"),
    R("Tata cara endah (berkembang biak)", [("🍼", "Memanak", "melahirkan: sampi, kambing, cicing, meong, celeng"), ("🥚", "Mataluh", "bertelur: siap, kedis, bebek")]),
    R("Adan khusus", [("🐣", "pitik", "anak ayam"), ("🐓", "manuk", "ayam jantan"), ("🐔", "pangina", "ayam betina yang bertelur"), ("🐄", "godel", "anak sapi"),
                      ("🐷", "kucit", "anak babi"), ("🐖", "bangkung", "babi betina yang beranak")]),
    R("Tongos (tempat)", [("🪺", "sebun", "sarang burung"), ("🧺", "bada", "tempat ayam bertelur"), ("🏠", "kandang", "tempat celeng / sampi")])],
   [Q("Bahasa Bali dari kucing adalah …", "meong", ["cicing", "bikul"], "Meong.", "🐈"),
    Q("Siap tata cara endahne …", "mataluh", ["memanak", "makeber"], "Ayam bertelur."),
    Q("Panak sampi madan …", "godel", ["kucit", "pitik"], "Godel = anak sapi."),
    Q("Amah-amahan bojoge …", "biu", ["tulang", "padang"], "Monyet makan pisang.", "🐒"),
    Q("Tongos kedis mataluh madan …", "sebun", ["bada", "kandang"], "Sebun = sarang burung.")],
   steps=("cards", "match", "listen", "quiz")),
 T("entik", "🌴", "var(--c4)", "Entik-entikan", "pala bungkah, gantung, wija, rambat",
   [R("Soroh pala (4 jenis)", [("🍠", "Pala bungkah", "umbi-umbian: sela, kladi"), ("🥭", "Pala gantung", "buahnya menggantung: poh, nyuh, buluan, gedang, sukun"),
                               ("🌽", "Pala wija", "biji-bijian: jagung, padi, kacang"), ("🥒", "Pala rambat", "merambat: timun, labu")]),
    W("poh", "mangga · pala gantung", pic="🥭"), W("nyuh", "kelapa · pala gantung", pic="🥥"), W("gedang", "pepaya · pala gantung", svg="papaya"),
    W("jagung", "pala wija", pic="🌽"), W("sela", "ubi · pala bungkah", pic="🍠"),
    R("Don (daun)", [("🍂", "kraras", "daun pisang kering"), ("🍃", "plosor", "daun pisang muda"), ("🌿", "busung", "janur, daun kelapa muda"),
                     ("🌱", "ambu", "daun enau (jaka) muda")], "Apang entik-entikanne subur patut siam (disiram) 💧")],
   [Q("Sela lan kladi soroh pala …", "bungkah", ["gantung", "wija"], "Umbi = pala bungkah.", "🍠"),
    Q("Jagung soroh pala …", "wija", ["bungkah", "rambat"], "Biji = pala wija.", "🌽"),
    Q("Buah poh soroh pala …", "gantung", ["wija", "bungkah"], "Menggantung.", "🥭"),
    Q("Don nyuh ane muda madan …", "busung", ["kraras", "plosor"], "Busung = janur."),
    Q("Akuda soroh pala?", "4", ["2", "3"], "Bungkah, gantung, wija, rambat.")],
   steps=("cards", "match", "listen", "quiz")),
 T("angka", "🔢", "var(--c1)", "Angka Bali 20–50", "duang dasa, selikur … seket",
   [W("duang dasa", "20", pic="2️⃣0️⃣"), W("selikur", "21", pic="2️⃣1️⃣"), W("nem likur", "26", pic="2️⃣6️⃣"), W("pitu likur", "27", pic="2️⃣7️⃣"),
    W("selae", "25", pic="2️⃣5️⃣"), W("telung dasa", "30", pic="3️⃣0️⃣"), W("telung dasa lima", "35", pic="3️⃣5️⃣"), W("telung dasa kutus", "38", pic="3️⃣8️⃣"),
    W("petang dasa", "40", pic="4️⃣0️⃣"), W("petang dasa pat", "44", pic="4️⃣4️⃣"), W("petang dasa lima", "45", pic="4️⃣5️⃣"), W("seket", "50", pic="5️⃣0️⃣"),
    R("Cara membaca", [("➕", "… likur", "21–29: selikur, dualikur … sangalikur (kecuali 25 = selae)"), ("🔟", "… dasa", "30 telung dasa, 40 petang dasa"),
                       ("5️⃣0️⃣", "seket", "lima puluh")])],
   [Q("Angka 25 dalam bahasa Bali …", "selae", ["selikur", "seket"], "25 = selae."),
    Q("\"Seket\" adalah angka …", "50", ["40", "15"], "Seket = 50."),
    Q("Angka 27 dalam bahasa Bali …", "pitu likur", ["nem likur", "selikur"], "27 = pitu likur."),
    Q("\"Petang dasa pat\" adalah angka …", "44", ["40", "34"], "44."),
    Q("Angka 35 dalam bahasa Bali …", "telung dasa lima", ["selae", "petang dasa lima"], "35.")],
   steps=("cards", "match", "listen", "quiz")),
]
new(3, "bahasa_bali", "Mini materi Bahasa Bali kelas 3, diringkas dari sumatif sekolah. Ketuk kartu untuk mendengar.", BB3)

# ======================================================================== KELAS 3 · BAHASA INDONESIA (baru)
BI3 = [
 T("kapital", "🔠", "var(--c1)", "Huruf Kapital", "awal kalimat, nama orang, hari, bulan, tempat",
   [R("Huruf kapital dipakai untuk …", [("✍️", "Awal kalimat", "Anak-anak bermain di halaman."), ("👤", "Nama orang", "Eko Prasetyo"),
                                        ("📅", "Nama hari & bulan", "hari Senin, bulan Agustus"), ("🗺️", "Nama tempat & negara", "kota Bandung, Indonesia")],
      "Kata \"hari\", \"bulan\", \"kota\" ditulis kecil kalau di tengah kalimat; NAMA-nya yang kapital.")],
   [Q("Penulisan nama orang yang benar …", "Eko Prasetyo", ["eko prasetyo", "Eko prasetyo"], "Setiap kata nama diawali kapital."),
    Q("Yang benar adalah …", "Kami libur hari Senin.", ["Kami libur hari senin.", "kami libur hari Senin."], "Awal kalimat dan nama hari kapital."),
    Q("Nama negara yang benar …", "Indonesia", ["indonesia", "INdonesia"], "Huruf pertama kapital."),
    Q("Yang benar adalah …", "Paman datang bulan Agustus.", ["Paman datang bulan agustus.", "paman datang bulan Agustus."], "Nama bulan kapital.")]),
 T("tandabaca", "❗", "var(--c2)", "Tanda Baca", "titik, koma, tanya, seru",
   [R("Tanda baca di akhir kalimat", [("⏺️", "Titik ( . )", "kalimat berita: Ibu memasak nasi."), ("❓", "Tanya ( ? )", "kalimat tanya: Berapa harga buku ini?"),
                                      ("❗", "Seru ( ! )", "perintah atau perasaan: Tolong tutup pintu! Aduh, sakit!")]),
    R("Tanda koma ( , )", [("🍎", "Memisahkan daftar", "Ibu membeli apel, jeruk, dan pisang."), ("🗣️", "Setelah seruan", "Wah, indah sekali!")])],
   [Q("\"Tolong tutup pintu itu …\" diakhiri tanda …", "seru (!)", ["tanya (?)", "koma (,)"], "Kalimat perintah."),
    Q("\"Berapa harga buku ini …\" diakhiri tanda …", "tanya (?)", ["titik (.)", "seru (!)"], "Ada kata tanya."),
    Q("Tanda titik dipakai untuk mengakhiri kalimat …", "berita", ["tanya", "perintah"], "Kalimat berita/pernyataan."),
    Q("\"Aduh … kakiku sakit!\" mengungkapkan perasaan …", "kesakitan", ["gembira", "bingung"], "Aduh = sakit.")]),
 T("fakta", "🔍", "var(--c3)", "Fakta & Fiksi", "nyata atau khayalan?",
   [R("Bedanya", [("✅", "Fakta", "benar-benar terjadi dan dapat dibuktikan"), ("🦄", "Fiksi", "khayalan / rekaan, tidak masuk akal di dunia nyata")]),
    W("Matahari terbit di sebelah timur.", "FAKTA", pic="🌅"), W("Burung merpati punya dua sayap.", "FAKTA", pic="🕊️"),
    W("Naga hijau mengeluarkan api.", "FIKSI", pic="🐉"), W("Pohon pisang itu menangis.", "FIKSI", pic="🌴😢"),
    W("Laporan hasil pengamatan", "biasanya berisi fakta", pic="📋"), W("Dongeng dan fabel", "biasanya berisi fiksi", pic="📖🦊")],
   [Q("\"Sapi adalah hewan pemakan tumbuhan.\" Kalimat …", "fakta", ["fiksi", "perintah"], "Kenyataan.", "🐄"),
    Q("\"Kucing itu bisa berbicara bahasa manusia.\" Kalimat …", "fiksi", ["fakta", "berita"], "Khayalan.", "🐈"),
    Q("Ciri kalimat fakta adalah …", "dapat dibuktikan", ["berdasarkan khayalan", "mustahil terjadi"], "Fakta bisa dibuktikan."),
    Q("Teks yang biasanya berisi fakta …", "laporan pengamatan", ["dongeng kancil", "kisah penyihir"], "Laporan = nyata.")]),
 T("tunggal", "1️⃣", "var(--c4)", "Kalimat Tunggal", "satu subjek, satu predikat",
   [R("Kalimat tunggal", [("👤", "Subjek (S)", "pelaku: Dona, Wayan, Siti"), ("🏃", "Predikat (P)", "kegiatan: memetik, memasak, menyiram"),
                          ("1️⃣", "Ciri", "hanya satu S dan satu P, tanpa kata hubung dan, karena, sebab, lalu")]),
    W("Siti menyiram bunga.", "kalimat tunggal ✔", pic="🌷"), W("Siti menyiram bunga dan ibu menyapu.", "bukan tunggal (ada \"dan\")", pic="🌷🧹"),
    W("Reno bermain bola di lapangan.", "tunggal — keterangan tempat boleh", pic="⚽")],
   [Q("Contoh kalimat tunggal …", "Dini menggambar pemandangan.", ["Ayah membaca dan ibu memasak.", "Edo tidak sekolah karena sakit."], "Satu S, satu P."),
    Q("\"Dona memetik bunga di kebun.\" Subjeknya …", "Dona", ["memetik", "bunga"], "Pelaku."),
    Q("\"Wayan memasak sayur.\" Predikatnya …", "memasak", ["Wayan", "sayur"], "Kegiatan."),
    Q("Kalimat tunggal memiliki … predikat.", "satu", ["dua", "tiga"], "Satu.")]),
 T("idepokok", "💡", "var(--c5)", "Ide Pokok", "gagasan utama paragraf",
   [R("Ide pokok", [("💡", "Artinya", "gagasan utama / pikiran utama sebuah paragraf"), ("1️⃣", "Letaknya", "sering di kalimat pertama"),
                    ("🔍", "Caranya", "baca teks dengan teliti, cari kalimat yang dijelaskan kalimat lain")]),
    W("Kelinci adalah hewan yang lincah.", "ide pokok — kalimat lain menjelaskan kelinci", pic="🐇"),
    W("Wortel kaya akan vitamin A.", "ide pokok — lalu dijelaskan manfaatnya", pic="🥕"),
    W("Buah pisang baik untuk kesehatan.", "ide pokok — lalu vitamin, mudah dicerna", pic="🍌")],
   [Q("Ide pokok disebut juga …", "gagasan utama", ["judul", "kalimat tanya"], "Gagasan utama."),
    Q("Ide pokok sering terletak di kalimat …", "pertama", ["terakhir saja", "tengah saja"], "Kalimat pertama."),
    Q("Untuk menemukan ide pokok, kita membaca dengan …", "teliti", ["cepat-cepat", "asal"], "Teliti."),
    Q("\"Hujan deras turun sejak sore. Air menggenangi halaman. Anak-anak bermain air.\" Ide pokoknya …", "hujan deras turun", ["anak bermain air", "halaman tergenang"], "Semua tentang hujan deras.", "🌧️")]),
]
new(3, "bahasa_indonesia", "Mini materi Bahasa Indonesia kelas 3, diringkas dari sumatif tengah semester sekolah. Ketuk kartu untuk mendengar.", BI3)
