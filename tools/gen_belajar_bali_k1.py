"""Mini materi 📖 Belajar Dulu — Bahasa Bali kelas 1 → data/kelas1/belajar_bahasa_bali.json
Kata utama (field "en") = kata Bahasa Bali, "id" = artinya. Dibacakan dengan suara bahasa Indonesia.
Jalankan: python3 tools/gen_belajar_bali_k1.py"""
import json

def W(bl, idn, **kw):
    d = {"en": bl, "id": idn}; d.update(kw); return d
def Q(q, right, wrong, ex, img=None, **kw):
    d = {"q": q, "choices": [right] + wrong, "answer": 0, "explain": ex}
    if img: d["img"] = img
    d.update(kw); return d
def say(t): return [{"text": t, "lang": "id"}]

T = []
# 1 ---------------------------------------------------------------- kulawarga (LKS Bab 3 Keluargaku, dengan basa alus)
T.append({"id": "kulawarga", "icon": "👪", "color": "var(--c1)", "title": "Kulawarga", "sub": "mémé, bapa, pekak, dadong + basa alus",
  "cards": [
    {"type": "rule", "title": "Kulawarga = keluarga", "rows": [
        {"pic": "👨👩", "a": "rerama", "b": "orang tua", "c": "bapa lan mémé"},
        {"pic": "👨", "a": "muani", "b": "laki-laki", "c": "bapa tuah rerama ané muani"},
        {"pic": "👩", "a": "luh", "b": "perempuan", "c": "mémé tuah rerama ané luh"},
        {"pic": "👦👧", "a": "nyama", "b": "saudara", "c": "alusné semeton"}],
     "tip": "Ketuk tiap baris untuk mendengar.", "say": say("Rerama artinya orang tua. Muani artinya laki-laki. Luh artinya perempuan. Nyama artinya saudara.")},
    W("mémé", "ibu", pic="👩", note="Alusné: biang / ibu"),
    W("bapa", "ayah", pic="👨", note="Alusné: aji"),
    W("pekak", "kakek", pic="👴", note="Alusné: kakiang"),
    W("dadong", "nenek", pic="👵", note="Disebut juga odah · Alusné: niang / nini"),
    W("beli", "kakak laki-laki", pic="👦", note="Alusné: raka"),
    W("embok", "kakak perempuan", pic="👧", note="Alusné: raka"),
    W("adi", "adik", pic="👶", note="Alusné: rai"),
    W("tiang", "saya", pic="🙋", note="Alusné: titiang"),
    W("timpal", "teman", pic="🤝", note="Alusné: sawitra")],
  "quiz": [Q("\"Mémé\" artinya …", "ibu", ["ayah", "nenek", "kakak"], "Mémé = ibu.", "👩", choiceLang="id"),
           Q("Kakak perempuan dalam bahasa Bali disebut …", "embok", ["beli", "adi", "mémé"], "Kakak perempuan = embok.", "👧"),
           Q("Basa alus \"bapa\" adalah …", "aji", ["raka", "rai", "niang"], "Bapa → alusné aji."),
           Q("Basa alus \"adi\" adalah …", "rai", ["raka", "aji", "biang"], "Adi → alusné rai."),
           Q("Bapa tuah rerama ané …", "muani", ["luh", "cenik", "tua"], "Bapa = orang tua laki-laki (muani).")],
  "quizMix": 3})
# 2 ---------------------------------------------------------------- kelihan / cenikan (lebih besar / lebih kecil secara umur)
T.append({"id": "umur", "icon": "🧓", "color": "var(--c2)", "title": "Kelihan & Cenikan", "sub": "lebih tua · lebih muda",
  "steps": ["cards", "order", "quiz"],
  "cards": [
    {"type": "rule", "title": "Kelihan · Cenikan", "rows": [
        {"pic": "⬆️", "a": "kelihan", "b": "lebih besar / lebih tua", "c": "umurnya lebih banyak"},
        {"pic": "⬇️", "a": "cenikan", "b": "lebih kecil / lebih muda", "c": "umurnya lebih sedikit"}],
     "tip": "Teken = daripada. Beli kelihan teken adi = Kakak lebih tua daripada adik.",
     "say": say("Kelihan artinya lebih besar, lebih tua. Cenikan artinya lebih kecil, lebih muda. Beli kelihan teken adi.")},
    {"type": "rule", "title": "Contoh", "rows": [
        {"pic": "👦", "a": "Nyama muani kelihan", "b": "madan beli", "c": "kakak laki-laki"},
        {"pic": "👧", "a": "Nyama luh kelihan", "b": "madan embok", "c": "kakak perempuan"},
        {"pic": "👶", "a": "Adi", "b": "nyama ané cenikan", "c": "adik = saudara yang lebih kecil"}],
     "say": say("Nyama muani kelihan madan beli. Nyama luh kelihan madan embok. Adi tuah nyama ané cenikan.")},
    {"type": "rule", "title": "Urutan anak di Bali", "rows": [
        {"pic": "1️⃣", "a": "Wayan / Putu / Gede", "b": "anak pertama", "c": "paling kelih (tua)"},
        {"pic": "2️⃣", "a": "Made / Kadek", "b": "anak kedua"},
        {"pic": "3️⃣", "a": "Nyoman / Komang", "b": "anak ketiga"},
        {"pic": "4️⃣", "a": "Ketut", "b": "anak keempat", "c": "paling cenik (muda)"}],
     "tip": "Wayan kelihan teken Made. Ketut cenikan teken Nyoman.",
     "say": say("Wayan anak pertama, paling kelih. Made anak kedua. Nyoman anak ketiga. Ketut anak keempat, paling cenik.")}],
  "orders": [
    {"title": "Urutkan dari ané paling kelih (tua)", "icon": "👴", "steps": [{"pic": "👴", "t": "pekak (70 tahun)"}, {"pic": "👨", "t": "bapa (40 tahun)"}, {"pic": "👦", "t": "beli (9 tahun)"}, {"pic": "👶", "t": "adi (3 tahun)"}]},
    {"title": "Urutkan dari ané paling kelih (tua)", "icon": "👵", "steps": [{"pic": "👵", "t": "dadong (65 tahun)"}, {"pic": "👩", "t": "mémé (35 tahun)"}, {"pic": "👧", "t": "embok (10 tahun)"}, {"pic": "👶", "t": "adi (2 tahun)"}]},
    {"title": "Urutkan anak dari ané paling kelih", "icon": "👨‍👩‍👧‍👦", "steps": [{"pic": "1️⃣", "t": "Wayan"}, {"pic": "2️⃣", "t": "Made"}, {"pic": "3️⃣", "t": "Nyoman"}, {"pic": "4️⃣", "t": "Ketut"}]}],
  "quiz": [Q("\"Kelihan\" artinya …", "lebih besar / lebih tua", ["lebih kecil / lebih muda", "sama besar", "paling kecil"], "Kelihan = lebih tua.", choiceLang="id"),
           Q("\"Cenikan\" artinya …", "lebih kecil / lebih muda", ["lebih besar / lebih tua", "sama besar", "paling tua"], "Cenikan = lebih muda.", choiceLang="id"),
           Q("Adi tuah nyama ané …", "cenikan", ["kelihan", "samping", "muani"], "Adi = saudara yang lebih kecil.", "👶"),
           Q("Nyama luh kelihan madan …", "embok", ["beli", "adi", "raka"], "Kakak perempuan = embok.", "👧"),
           Q("Beli 9 tahun, adi 3 tahun. Beli … teken adi.", "kelihan", ["cenikan", "luh", "patuh"], "9 lebih banyak dari 3 → beli kelihan.", "👦👶"),
           Q("Siapa ané paling kelih (paling tua)?", "pekak", ["bapa", "beli", "adi"], "Pekak (kakek) paling tua.", "👴👨👦👶"),
           Q("Siapa ané cenikan: Made atau Ketut?", "Ketut", ["Made", "patuh (sama)", "Wayan"], "Ketut anak keempat, lebih muda dari Made.")],
  "quizMix": 5})
# 3 ---------------------------------------------------------------- wilangan 1–10 (LKS Bab 1)
ANGKA = [("1️⃣", "besik", "satu", "🍎"), ("2️⃣", "dua", "dua", "🍎🍎"), ("3️⃣", "telu", "tiga", "🍎🍎🍎"), ("4️⃣", "papat", "empat", "🍎🍎🍎🍎"),
         ("5️⃣", "lima", "lima", "🕷️×5"), ("6️⃣", "nenem", "enam", "🐞×6"), ("7️⃣", "pitu", "tujuh", "🍦×7"), ("8️⃣", "kutus", "delapan", "🎁×8"),
         ("9️⃣", "sia", "sembilan", "🍭×9 · alusné: sanga"), ("🔟", "dasa", "sepuluh", "🌸×10")]
T.append({"id": "angka", "icon": "🔢", "color": "var(--c4)", "title": "Wilangan 1–10", "sub": "besik, dua, telu … dasa",
  "steps": ["cards", "match", "listen", "order", "quiz"],
  "cards": [W(bl, idn, pic=k, note=n) for k, bl, idn, n in ANGKA],
  "orders": [{"title": "Urutkan angka 1 sampai 5", "icon": "🔢", "steps": [{"pic": k, "t": bl} for k, bl, _, _ in ANGKA[:5]]},
             {"title": "Urutkan angka 6 sampai 10", "icon": "🔢", "steps": [{"pic": k, "t": bl} for k, bl, _, _ in ANGKA[5:]]}],
  "quiz": [Q("🥕🥕🥕🥕🥕🥕🥕🥕 Kuda ada wortel? (berapa?)", "kutus", ["sia", "pitu", "nenem"], "Ada 8 = kutus."),
           Q("🍎🍎 + 🍎🍎 Kuda dadiné? (jadi berapa?)", "papat", ["lima", "nenem", "telu"], "2 + 2 = 4 = papat."),
           Q("Angka 6 dalam bahasa Bali adalah …", "nenem", ["lima", "pitu", "sia"], "6 = nenem.")],
  "quizMix": 2})
# 4 ---------------------------------------------------------------- angga sarira (gambar tubuh + panah), nama & basa alus sesuai LKS
AWAK = [("duur", "kepala", "prabu"), ("bok", "rambut", "rambut"), ("gidat", "dahi", ""), ("alis", "alis", "wimba / rarik"),
        ("paningalan", "mata", "panyingakan"), ("kuping", "telinga", "karna"), ("cunguh", "hidung", "irung"), ("pipi", "pipi", "pangarasan"),
        ("bibih", "mulut", "lambé"), ("jagut", "dagu", "lelenték"), ("baong", "leher", "kanta"), ("pala", "bahu", "bahu"),
        ("tangkah", "dada", "dada / wijang"), ("pungsed", "pusar", "udel"), ("siku", "siku", "lentuk"), ("lima", "tangan", "tangan"),
        ("jeriji lima", "jari tangan", "agrakara"), ("entud", "lutut", "jejengku"), ("batis", "kaki", "cokor"), ("jeriji batis", "jari kaki", "jerijin cokor")]
T.append({"id": "awak", "icon": "🧍", "color": "var(--c3)", "title": "Angga Sarira", "sub": "duur, paningalan, pala, siku …",
  "cards": [{"type": "rule", "title": "Angga sarira = bagian tubuh", "rows": [
        {"pic": "👀", "a": "paningalan", "b": "anggon ningalin (melihat)"}, {"pic": "👂", "a": "kuping", "b": "anggon ningeh (mendengar)"},
        {"pic": "👃", "a": "cunguh", "b": "anggon ngadek bo (mencium)"}, {"pic": "🦶", "a": "batis", "b": "anggon majalan (berjalan)"}],
     "tip": "Lihat panah merah di gambar, lalu sebutkan nama bagiannya.",
     "say": say("Angga sarira artinya bagian tubuh. Paningalan untuk melihat. Kuping untuk mendengar. Cunguh untuk mencium bau. Batis untuk berjalan.")}]
     + [W(bl, idn, body=bl, **({"note": f"Alusné: {al}"} if al else {})) for bl, idn, al in AWAK]
     + [W("gigi", "gigi", pic="😁", note="Alusné: untu"), W("layah", "lidah", pic="👅", note="Alusné: ilat"), W("kuku", "kuku", pic="💅", note="Alusné: kuku")]
     + [{"type": "rule", "title": "Ngraksa awak (menjaga tubuh)", "rows": [
        {"pic": "🪥", "a": "Siaktin giginé", "b": "apang kedas (bersih)"}, {"pic": "🧴", "a": "Boké daki", "b": "patut mambuh (keramas)"},
        {"pic": "🚿", "a": "Panjusang awaké", "b": "apang kedas"}, {"pic": "💅", "a": "Kukuné lantang", "b": "patut getep (dipotong)"}],
        "say": say("Sikat gigi supaya bersih. Rambut kotor harus keramas. Mandi supaya badan bersih. Kuku panjang harus dipotong.")}],
  "quiz": [Q("Kuping gunané anggon …", "ningeh", ["mamunyi", "ngugut", "majalan"], "Kuping untuk mendengar.", "👂"),
           Q("Duur paningalan ada …", "alis", ["gidat", "poni", "pipi"], "Di atas mata ada alis."),
           Q("Kukuné lantang patut …", "getep", ["depang", "piara", "cet"], "Kuku panjang harus dipotong (getep).", "💅")],
  "quizMix": 2})
# 5 ---------------------------------------------------------------- warna (LKS Bab 2)
T.append({"id": "warna", "icon": "🎨", "color": "var(--c6)", "title": "Adan Warna", "sub": "barak, pelung, kuning, tangi …",
  "cards": [W("barak", "merah", color="#E53935", note="Liu buah mawarna barak 🍎🍓"), W("pelung", "biru", color="#1E88E5", note="Langité masi pelung"),
            W("kuning", "kuning", color="#FDD835", note="Matan ainé kuning ☀️"), W("coklat", "coklat", color="#8D5524", note="Tanahé warnané coklat"),
            W("tangi", "ungu", color="#8E24AA", note="Angguré mawarna tangi 🍇"), W("putih", "putih", color="#FFFFFF", note="Putih ento kedas ⛄"),
            W("selem", "hitam", color="#222222", note="Lelawah (kelelawar) mawarna selem 🦇"), W("gadang", "hijau", color="#43A047", note="Don (daun) mawarna gadang 🍃")],
  "quiz": [Q("Warnan bendéra Indonésiané …", "barak-putih", ["tangi-putih", "pelung-putih", "gadang-kuning"], "Merah putih = barak-putih.", "🇮🇩"),
           Q("Warnan tanahé …", "coklat", ["kuning", "selem", "pelung"], "Tanah = coklat.", "🟫"),
           Q("Angguré mawarna …", "tangi", ["pelung", "barak", "kuning"], "Anggur = tangi (ungu).", "🍇")],
  "quizMix": 2})
# 6 ---------------------------------------------------------------- dedemenan (LKS Bab 2)
HOBI = [("ngigel", "menari", "💃"), ("magending", "bernyanyi", "🎤"), ("mamaca", "membaca", "📖"), ("mancing", "memancing", "🎣"),
        ("main bal", "main bola", "⚽"), ("ngelangi", "berenang", "🏊"), ("masepéda", "bersepeda", "🚲"), ("mendaki", "mendaki gunung", "🥾"),
        ("masak", "memasak", "🍳"), ("magambel", "main gamelan", "🥁")]
T.append({"id": "hobi", "icon": "⚽", "color": "var(--c5)", "title": "Dedemenan", "sub": "ngigel, magending, mamaca …",
  "cards": [{"type": "rule", "title": "Dedemenan = kegemaran", "rows": [
        {"pic": "😊", "a": "dedemenan", "b": "kegemaran / hobi", "c": "ané liang (senang) kalaksanayang"}],
     "tip": "Liang mamaca, ngigel, masepéda madan dedemenan.", "say": say("Dedemenan artinya kegemaran. Liang mamaca, ngigel, masepéda madan dedemenan.")}]
     + [W(bl, idn, pic=em, ex=f"Anak {bl}.") for bl, idn, em in HOBI],
  "quiz": [Q("Liang mamaca, ngigel, masepéda madan …", "dedemenan", ["geginan", "gegaén", "pelajahan"], "Kegemaran = dedemenan."),
           Q("Suara ngiringin anak ngigel madan …", "gamelan", ["piano", "radio", "suling"], "Tari Bali diiringi gamelan.", "💃🥁")],
  "quizMix": 2})
# 7 ---------------------------------------------------------------- adan dina (LKS Bab 2)
DINA = [("Redité", "Minggu", "Nyiapin buku lan PR"), ("Soma", "Senin", "Muridé upacara bendéra"), ("Anggara", "Selasa", "PRné liu tondén magaé"),
        ("Buda", "Rabu", "Jalané tusing bes macet"), ("Wraspati", "Kamis", "Rahina mabaju adat Bali"), ("Sukra", "Jumat", "Galah masuk kejep"),
        ("Saniscara", "Sabtu", "Muridé tusing masuk")]
KAPING = ["Kapertama", "Kaping kalih", "Kaping tiga", "Kaping pat", "Kaping lima", "Kaping nem", "Kaping pitu"]
T.append({"id": "dina", "icon": "📅", "color": "var(--c4)", "title": "Adan Dina", "sub": "Redité, Soma, Anggara …",
  "steps": ["cards", "order", "quiz"],
  "cards": [{"type": "rule", "title": "Mamaca adan dina", "rows": [{"pic": str(k + 1), "a": f"{bl} · {idn}", "b": c, "c": KAPING[k]} for k, (bl, idn, c) in enumerate(DINA)],
     "tip": "Seminggu ada 7 (pitu) dina. Ketuk tiap baris untuk mendengar.",
     "say": say(". ".join(f"{KAPING[k]} {bl}, {idn}" for k, (bl, idn, _) in enumerate(DINA)) + ".")},
    {"type": "rule", "title": "Dibi · Jani · Mani", "rows": [
        {"pic": "⬅️", "a": "dibi", "b": "kemarin"}, {"pic": "📍", "a": "jani", "b": "sekarang / hari ini"}, {"pic": "➡️", "a": "mani", "b": "besok"}],
     "tip": "Jani Redité → dibi Saniscara, mani Soma.", "say": say("Dibi artinya kemarin. Jani artinya hari ini. Mani artinya besok. Jani Redité, dibi Saniscara, mani Soma.")}],
  "orders": [{"title": "Urutkan dina dari Redité", "icon": "📅", "steps": [{"pic": "📅", "t": f"{bl} ({idn})"} for bl, idn, _ in DINA]},
             {"title": "Urutkan dina dari Soma", "icon": "📅", "steps": [{"pic": "📅", "t": bl} for bl, _, _ in DINA[1:] + DINA[:1]]}],
  "quiz": [Q("\"Soma\" Indonésiané hari …", "Senin", ["Minggu", "Selasa", "Rabu"], "Soma = Senin.", choiceLang="id"),
           Q("Rabu basa Baliné …", "Buda", ["Sukra", "Anggara", "Soma"], "Rabu = Buda."),
           Q("Jani Redité, buin mani …", "Soma", ["Anggara", "Buda", "Saniscara"], "Setelah Redité adalah Soma."),
           Q("Mani Buda, buin aminggu …", "Buda", ["Wraspati", "Soma", "Sukra"], "Seminggu lagi harinya sama."),
           Q("Muridé upacara bendéra dina …", "Soma", ["Sukra", "Saniscara", "Redité"], "Upacara hari Senin = Soma."),
           Q("Wraspati Indonésiané …", "Kamis", ["Selasa", "Rabu", "Jumat"], "Wraspati = Kamis.", choiceLang="id"),
           Q("Jani Anggara. Dibi …", "Soma", ["Buda", "Redité", "Sukra"], "Sebelum Anggara adalah Soma.")],
  "quizMix": 5})
# 8 ---------------------------------------------------------------- salam rahajeng
RAH = [("Rahajeng semeng", "Selamat pagi", "🌅"), ("Rahajeng tengai", "Selamat siang", "☀️"), ("Rahajeng sanja", "Selamat sore", "🌇"), ("Rahajeng wengi", "Selamat malam", "🌙")]
T.append({"id": "rahajeng", "icon": "🌅", "color": "var(--c5)", "title": "Salam Rahajeng", "sub": "semeng, tengai, sanja, wengi",
  "steps": ["cards", "match", "listen", "order", "quiz"],
  "cards": [{"type": "rule", "title": "Rahajeng … = Selamat …", "rows": [{"pic": em, "a": bl, "b": idn} for bl, idn, em in RAH],
     "tip": "Semeng = pagi, tengai = siang, sanja = sore, wengi = malam.",
     "say": say(". ".join(f"{bl}, {idn}" for bl, idn, _ in RAH) + ".")}]
     + [W(bl, idn, pic=em) for bl, idn, em in RAH],
  "orders": [{"title": "Urutkan dari semeng (pagi) kanti wengi (malam)", "icon": "🕐", "steps": [{"pic": em, "t": bl} for bl, _, em in RAH]}],
  "quiz": [Q("Pagi-pagi bertemu guru di sekolah. Kita mengucapkan …", "Rahajeng semeng", ["Rahajeng wengi", "Rahajeng sanja", "Rahajeng tengai"], "Pagi → Rahajeng semeng.", "🌅🏫"),
           Q("Bulan sudah bersinar 🌙. Salam yang tepat adalah …", "Rahajeng wengi", ["Rahajeng semeng", "Rahajeng tengai", "Suksma"], "Malam → Rahajeng wengi.", "🌙")],
  "quizMix": 2})
# 9 ---------------------------------------------------------------- piranti masekolah (LKS Bab 4)
T.append({"id": "piranti", "icon": "✏️", "color": "var(--c3)", "title": "Piranti Masekolah", "sub": "potlot, pengapus, pengaris …",
  "cards": [W("potlot", "pensil", pic="✏️", note="anggon nulis (menulis)"), W("pengapus", "penghapus", svg="eraser", note="anggon ngapus · disebut juga pengosok"),
            W("pengaris", "penggaris", pic="📏", note="anggon ngaris · disebut juga garisan"), W("tas", "tas", pic="🎒", note="anggon ngaba buku"),
            W("krayon", "krayon", pic="🖍️", note="anggon ngwarnin gambar"), W("gunting", "gunting", pic="✂️", note="anggon ngunting"),
            W("klip kertas", "penjepit kertas", pic="📎", note="anggon nyepit kertas"), W("buku gambar", "buku gambar", pic="🎨", note="anggon ngambar"),
            {"type": "rule", "title": "Piranti lianan (lainnya)", "rows": [
                {"pic": "✏️", "a": "pengerot", "b": "rautan", "c": "anggon nglanyingin pénsil"},
                {"pic": "📄", "a": "kacip", "b": "stapler", "c": "anggon ngacip kertas"},
                {"pic": "🩹", "a": "pléster", "b": "selotip"},
                {"pic": "📓", "a": "buku garis telu", "b": "untuk menulis halus"}],
             "say": say("Pengerot untuk meruncingkan pensil. Kacip untuk menjepret kertas. Pléster adalah selotip. Buku garis telu untuk menulis halus.")}],
  "quiz": [Q("Piranti anggon nulis madan …", "potlot", ["pengapus", "tas", "pengaris"], "Pensil = potlot.", "✏️"),
           Q("Piranti anggon nglanyingin pénsil …", "pengerot", ["kacip", "pléster", "pengaris"], "Rautan = pengerot."),
           Q("Ené tongos iraga … (sekolah)", "malajah", ["macanda", "malaib", "masare"], "Sekolah tempat kita belajar.", "🏫")],
  "quizMix": 2})
# 10 ---------------------------------------------------------------- liang lan sebet (LKS Bab 4)
T.append({"id": "keneh", "icon": "😊", "color": "var(--c2)", "title": "Liang lan Sebet", "sub": "senang dan sedih",
  "cards": [W("liang", "senang", pic="😄", ex="Tiang liang melali ka kebun binatang."), W("sebet", "sedih", pic="😢", ex="Made sebet meongné ilang."),
            W("gedeg", "marah", pic="😠", ex="Mang Yusa gedeg ejekne teken timpalne."), W("jejeh", "takut", pic="😨", ex="Lampu kamar mandi mati, tiang jejeh."),
            W("demen", "senang / suka", pic="🥰", ex="Sari demen maan juara.")],
  "quiz": [Q("Maan hadiah (dapat hadiah) 🎁, kenehné …", "liang", ["sebet", "gedeg", "jejeh"], "Dapat hadiah → liang (senang).", "🎁"),
           Q("Meongné ilang (kucingnya hilang), kenehné …", "sebet", ["liang", "gedeg", "jejeh"], "Kucing hilang → sebet (sedih).", "🐈")],
  "quizMix": 2})

OUT = {"title": "Belajar Dulu", "lang": "id", "langName": "Bali",
       "note": "Mini materi Bahasa Bali kelas 1, kosakata sesuai LKS sekolah. Ketuk kartu untuk mendengar.", "topics": T}
json.dump(OUT, open("data/kelas1/belajar_bahasa_bali.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(T), "topik")
