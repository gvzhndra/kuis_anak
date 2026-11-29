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
# ======== Bahasa Bali kelas 1 — kosakata disamakan dengan LKS sekolah (Bahasa Bali Kelas 1 SD/MI Semester 1, Kurikulum Merdeka)
# Bab LKS → bab di aplikasi: Diriku (angga sarira, angka) → Bab 2/3 · Kegemaranku (dedemenan, warna, adan dina) → Bab 3/4
#                            Keluargaku (kulawarga + basa alus) → Bab 1 · Pengalamanku (liang/sebet, piranti) → Bab 5
# ---- Kulawarga + basa alus (LKS Bab 3) → Bab 1
KUL = [("mémé", "ibu", "biang"), ("bapa", "ayah", "aji"), ("tiang", "saya", "titiang"), ("beli", "kakak laki-laki", "raka"),
       ("embok", "kakak perempuan", "raka"), ("adi", "adik", "rai"), ("pekak", "kakek", "kakiang"), ("dadong", "nenek", "niang"),
       ("nyama", "saudara", "semeton"), ("timpal", "teman", "sawitra")]
for i, (bl, idn, al) in enumerate(KUL):
    if bl in ("pekak", "beli"): continue  # sudah ada di bank lama
    others = [k[1] for k in KUL if k[1] != idn]
    B(1 + (i % 3), 1, f"\"{bl.capitalize()}\" artinya …", idn, [others[(i + 1) % 9], others[(i + 4) % 9], others[(i + 7) % 9]], f"{bl.capitalize()} = {idn}. Alusné: {al}.", **ID)
for i, (bl, idn, al) in enumerate(KUL):
    if bl in ("embok",): continue  # raka dipakai untuk beli & embok
    others = [a for a in dict.fromkeys(k[2] for k in KUL) if a != al]
    B(2 + (i % 2), 1, f"Basa alus \"{bl}\" ({idn}) adalah …", al, [others[(i + 2) % len(others)], others[(i + 5) % len(others)], others[(i + 7) % len(others)]], f"{bl.capitalize()} → alusné {al}.")
B(1, 1, "Bahasa Bali dari \"kakak perempuan\" adalah …", "embok", ["beli", "adi", "mémé"], "Kakak perempuan = embok.", "👧")
B(1, 1, "Odah artinya …", "nenek", ["kakek", "ibu", "adik"], "Odah / dadong = nenek.", "👵", **ID)
B(2, 1, "Bapa tuah rerama ané …", "muani", ["luh", "cenik", "tua"], "Bapa (ayah) = orang tua laki-laki (muani).")
B(2, 1, "Mémé tuah rerama ané …", "luh", ["muani", "wayah", "cenik"], "Mémé (ibu) = orang tua perempuan (luh).")
B(2, 1, "\"Rerama\" artinya …", "orang tua (ayah dan ibu)", ["teman", "adik", "guru"], "Rerama = orang tua.", **ID)
B(2, 1, "\"Muani\" artinya … , \"luh\" artinya …", "laki-laki, perempuan", ["perempuan, laki-laki", "besar, kecil", "tua, muda"], "Muani = laki-laki, luh = perempuan.", **ID)
B(2, 1, "Adi tuah nyama ané …", "cenikan", ["kelihan", "samping", "tuaan"], "Adi = saudara yang lebih kecil (lebih muda) = cenikan.", "👶")
B(2, 1, "Nyama luh kelihan madan …", "embok", ["beli", "adi", "raka"], "Saudara perempuan yang lebih besar (lebih tua) = embok.", "👧")
B(2, 1, "Nyama muani kelihan madan …", "beli", ["embok", "adi", "pekak"], "Saudara laki-laki yang lebih besar (lebih tua) = beli.", "👦")
B(3, 1, "\"Kelihan\" artinya …", "lebih besar / lebih tua", ["lebih kecil / lebih muda", "sama besar", "paling kecil"], "Kelihan = lebih besar (lebih tua). Cenikan = lebih kecil (lebih muda).", **ID)
B(3, 1, "\"Cenikan\" artinya …", "lebih kecil / lebih muda", ["lebih besar / lebih tua", "sama besar", "paling tua"], "Cenikan = lebih kecil (lebih muda).", **ID)
B(3, 1, "Beli 9 tiban (tahun), adi 4 tiban. Beli … teken adi.", "kelihan", ["cenikan", "patuh", "luh"], "9 lebih banyak dari 4 → beli kelihan (lebih tua).", "👦👶")
B(3, 1, "Embok 10 tiban, Made 6 tiban. Made … teken embok.", "cenikan", ["kelihan", "muani", "tua"], "6 lebih sedikit dari 10 → Made cenikan (lebih muda).", "👧🧒")
B(3, 1, "Anak cerik (anak kecil) ané kakeh ngajak anak lingsir (nenek) nyebrang. Ené gambar anak …", "nyebrang", ["ulung", "nuncep", "malaib"], "Nyebrang = menyeberang.", "👵🧒🚦")
B(3, 1, "Luh Raka … ngajak adiné (bermain dengan adiknya).", "maplalian", ["malaib", "miyegan", "masare"], "Maplalian = bermain. Malaib = berlari, miyegan = bertengkar.", "👧🧒")
B(3, 1, "Anak miyegan (bertengkar). Ené parilaksana ané …", "jelé", ["beneh", "luung", "becik"], "Bertengkar = perilaku jelé (buruk).", "😠😢")
B(3, 1, "Dina Redité galah … (waktunya bersih-bersih rumah).", "makedas-kedas", ["nyampat di sekolah", "ngumbah piring di warung", "masuk sekolah"], "Hari Minggu libur → makedas-kedas (bersih-bersih).", "🧹")
I(1, "bahasa_bali", 2, 1, "Kakak perempuan dalam bahasa Bali: …", "embok;mbok", "Kakak perempuan = embok.")
I(1, "bahasa_bali", 2, 1, "Basa alus \"nyama\" (saudara) adalah …", "semeton;sameton", "Nyama → alusné semeton.")
I(1, "bahasa_bali", 3, 1, "Adi nyama ané … (lebih kecil)", "cenikan", "Adi = nyama ané cenikan.")
U(1, "bahasa_bali", 1, "Sebutkan anggota kulawarga (keluarga) dalam bahasa Bali dan basa alusnya!", "Mémé (biang), bapa (aji), beli (raka), embok (raka), adi (rai), pekak (kakiang), dadong (niang).", ["mémé", "meme", "bapa", "beli", "embok", "adi", "pekak", "dadong", "biang", "aji", "raka", "rai", "kakiang", "niang"])

# ---- Angka 1–10 (LKS Bab 1) → Bab 2
ANGKA = [(1, "besik"), (2, "dua"), (3, "telu"), (4, "papat"), (5, "lima"), (6, "nenem"), (7, "pitu"), (8, "kutus"), (9, "sia"), (10, "dasa")]
for n, bl in ANGKA:
    if n in (1, 2, 3, 4, 6, 7, 8, 9): continue  # sudah ada di bank lama
    others = [b for m, b in ANGKA if m != n]
    B(1 + n % 3, 2, f"Angka {n} dalam bahasa Bali adalah …", bl, [others[(n + 1) % 9], others[(n + 3) % 9], others[(n + 6) % 9]], f"{n} = {bl}.")
B(2, 2, "\"Nenem\" adalah angka …", "6", ["5", "7", "9"], "Nenem = 6.", **ID)
B(2, 2, "\"Dasa\" adalah angka …", "10", ["9", "8", "1"], "Dasa = 10.", **ID)
B(2, 2, "Ené (ini) lima, alusné \"niki …\"", "lima", ["sanga", "dasa", "nenem"], "Niki lima. 9 alusné sanga.")
B(3, 2, "Angka 9 basa alusné …", "sanga", ["sia", "dasa", "kutus"], "Ené sia → alusné niki sanga.")
B(1, 2, "🥕🥕🥕🥕🥕🥕🥕🥕 Kuda ada wortel? (berapa wortel?)", "8 (kutus)", ["9 (sia)", "7 (pitu)", "6 (nenem)"], "Ada 8 wortel = kutus.")
B(1, 2, "🍎🍎 + 🍎🍎 Kuda dadiné? (jadi berapa?)", "4 (papat)", ["5 (lima)", "6 (nenem)", "3 (telu)"], "2 + 2 = 4 = papat.")
B(2, 2, "8 − 1 = … (kutus kuangin besik)", "7 (pitu)", ["6 (nenem)", "8 (kutus)", "9 (sia)"], "8 − 1 = 7 = pitu.")
B(2, 2, "7 − 2 = …", "5 (lima)", ["3 (telu)", "4 (papat)", "6 (nenem)"], "7 − 2 = 5 = lima.")
B(3, 2, "1, 2, …, 4, …, 6, …, 8, 9, 10. Angka ané ilang (yang hilang) …", "3, 5, 7", ["2, 3, 1", "5, 6, 7", "3, 4, 5"], "Yang hilang 3 (telu), 5 (lima), 7 (pitu).")
B(3, 2, "\"Kuda\" dalam \"Kuda ada wortel?\" artinya …", "berapa", ["kuda (hewan)", "di mana", "siapa"], "Kuda = berapa.", **ID)
I(1, "bahasa_bali", 1, 2, "Angka 6 dalam bahasa Bali adalah …", "nenem;nem", "6 = nenem.")
I(1, "bahasa_bali", 2, 2, "Angka 10 dalam bahasa Bali adalah …", "dasa", "10 = dasa.")
U(1, "bahasa_bali", 2, "Hitung dalam bahasa Bali dari 1 sampai 10!", "Besik, dua, telu, papat, lima, nenem, pitu, kutus, sia, dasa.", ["besik", "dua", "telu", "papat", "lima", "nenem", "pitu", "kutus", "sia", "dasa"])

# ---- Angga sarira (LKS Bab 1) → Bab 3. "body" = gambar anak + panah (js/tubuh.js); Alusné ditulis sesuai LKS.
AWAK = [("duur", "kepala", "prabu"), ("bok", "rambut", "rambut"), ("gidat", "dahi", ""), ("alis", "alis", "wimba"),
        ("paningalan", "mata", "panyingakan"), ("kuping", "telinga", "karna"), ("cunguh", "hidung", "irung"), ("pipi", "pipi", "pangarasan"),
        ("bibih", "mulut", "lambé"), ("jagut", "dagu", "lelenték"), ("baong", "leher", "kanta"), ("pala", "bahu", "bahu"),
        ("tangkah", "dada", "wijang"), ("pungsed", "pusar", "udel"), ("siku", "siku", "lentuk"), ("lima", "tangan", "tangan"),
        ("jeriji lima", "jari tangan", "agrakara"), ("entud", "lutut", "jejengku"), ("batis", "kaki", "cokor"), ("jeriji batis", "jari kaki", "jerijin cokor")]
BL = [a[0] for a in AWAK]
for i, (bl, idn, al) in enumerate(AWAK):
    wrong = [BL[(i + k) % len(BL)] for k in (3, 7, 12)]
    B(1 + (i % 3), 3, "Angga sarira (bagian tubuh) ané ditunjuk panah madan …", bl, wrong, f"Ené madan {bl}, Indonésiané {idn}." + (f" Alusné {al}." if al else ""), body=bl)
for i, (bl, idn, al) in enumerate(AWAK):
    if bl in ("alis", "pipi", "siku") or i % 2: continue  # kata yang sama di dua bahasa tidak ditanyakan
    wrong = [AWAK[(i + k) % len(AWAK)][1] for k in (2, 5, 9)]
    B(2, 3, f"\"{bl.capitalize()}\" Indonésiané …", idn, wrong, f"{bl.capitalize()} = {idn}.", body=bl, **ID)
B(1, 3, "Ené gambar … (bahasa Bali)", "gigi", ["bibih", "layah", "alis"], "Ené madan gigi. Alusné untu.", "😁")
B(1, 3, "Ené gambar … (bahasa Bali)", "layah", ["gigi", "bibih", "cunguh"], "Ené madan layah (lidah). Alusné ilat.", "👅")
B(1, 3, "Ené gambar … (bahasa Bali)", "kuping", ["bibih", "lima", "alis"], "Ené madan kuping (telinga).", "👂")
B(1, 3, "Ené gambar … (bahasa Bali)", "kuku", ["gigi", "bok", "pipi"], "Ené madan kuku. Alusné kuku.", "💅")
B(1, 3, "Kuping gunané anggon …", "ningeh (mendengar)", ["mamunyi", "ngugut", "majalan"], "Kuping untuk ningeh (mendengar).", "👂")
B(2, 3, "Paningalan gunané anggon …", "ningalin (melihat)", ["ningeh", "ngadek bo", "majalan"], "Paningalan (mata) untuk melihat.", "👀")
B(2, 3, "Batis gunané anggon …", "majalan (berjalan)", ["ningalin", "ningeh", "ngamah"], "Batis (kaki) untuk berjalan.", "🦶")
B(2, 3, "Cunguh gunané anggon …", "ngadek bo (mencium bau)", ["ningeh", "majalan", "nulis"], "Cunguh (hidung) untuk mencium bau.", "👃")
B(2, 3, "Duur paningalan ada … (di atas mata ada …)", "alis", ["gidat", "pipi", "jagut"], "Di atas paningalan ada alis.")
B(2, 3, "Kepala dalam bahasa Bali adalah …", "duur", ["bok", "baong", "pala"], "Kepala = duur. Alusné prabu.", body="duur")
B(2, 3, "Mata dalam bahasa Bali adalah …", "paningalan", ["alis", "gidat", "pipi"], "Mata = paningalan. Alusné panyingakan.", body="paningalan")
B(3, 3, "Siaktin giginé apang … (sikat giginya supaya …)", "kedas (bersih)", ["selem", "daki", "barak"], "Sikat gigi supaya kedas (bersih).", "🪥")
B(3, 3, "Boké daki patut … (rambut kotor harus …)", "mambuh (keramas)", ["depang", "getep", "sikat"], "Rambut kotor harus dikeramas (mambuh).", "🧴")
B(3, 3, "Panjusang awaké apang … (mandikan badan supaya …)", "kedas (bersih)", ["daki", "matatu", "selem"], "Mandi supaya badan kedas (bersih).", "🚿")
B(3, 3, "Kukuné lantang patut … (kuku panjang harus …)", "getep (dipotong)", ["depang", "piara", "cet"], "Kuku panjang harus digetep (dipotong).", "💅")
B(3, 3, "Basa alus \"duur\" (kepala) adalah …", "prabu", ["karna", "irung", "cokor"], "Duur → alusné prabu.")
B(3, 3, "Basa alus \"batis\" (kaki) adalah …", "cokor", ["prabu", "lambé", "kanta"], "Batis → alusné cokor.")
B(3, 3, "Basa alus \"kuping\" (telinga) adalah …", "karna", ["irung", "ilat", "untu"], "Kuping → alusné karna.")
I(1, "bahasa_bali", 1, 3, "Bahasa Bali dari \"kepala\" adalah …", "duur", "Kepala = duur.")
I(1, "bahasa_bali", 2, 3, "Bahasa Bali dari \"mata\" adalah …", "paningalan", "Mata = paningalan.")
I(1, "bahasa_bali", 2, 3, "Bahasa Bali dari \"pusar\" adalah …", "pungsed", "Pusar = pungsed.")
I(1, "bahasa_bali", 3, 3, "Bahasa Bali dari \"lutut\" adalah …", "entud", "Lutut = entud.")
I(1, "bahasa_bali", 3, 3, "Bahasa Bali dari \"dagu\" adalah …", "jagut", "Dagu = jagut.")
U(1, "bahasa_bali", 3, "Sebutkan lima angga sarira (bagian tubuh) dalam bahasa Bali!", "Duur, bok, paningalan, kuping, cunguh, bibih, gigi, layah, baong, pala, tangkah, lima, siku, entud, batis.", BL + ["gigi", "layah", "kuku"])

# ---- Warna (LKS Bab 2) → Bab 3
WARNA = [("barak", "merah", "🍎"), ("pelung", "biru", "🐬"), ("kuning", "kuning", "🍌"), ("coklat", "coklat", "🐻"),
         ("tangi", "ungu", "🍇"), ("putih", "putih", "⛄"), ("selem", "hitam", "🦇"), ("gadang", "hijau", "🍃")]
WB = [w[0] for w in WARNA]
for i, (bl, idn, em) in enumerate(WARNA):
    if bl in ("barak", "selem", "gadang", "putih"): continue  # sudah ada di bank lama
    B(1 + (i % 3), 3, f"Warna \"{bl}\" Indonésiané …", idn, [WARNA[(i + k) % 8][1] for k in (1, 3, 6)], f"{bl.capitalize()} = {idn}.", em, **ID)
B(1, 3, "Bahasa Bali dari warna biru adalah …", "pelung", ["tangi", "gadang", "selem"], "Biru = pelung. Langité masi pelung.", "🔵")
B(1, 3, "Bahasa Bali dari warna ungu adalah …", "tangi", ["pelung", "barak", "coklat"], "Ungu = tangi. Angguré mawarna tangi.", "🍇")
B(2, 3, "Warnan bendéra Indonésiané …", "barak-putih", ["tangi-putih", "pelung-putih", "gadang-kuning"], "Bendera Indonesia barak-putih (merah putih).", "🇮🇩")
B(2, 3, "Warnan tanahé …", "coklat", ["kuning", "selem", "pelung"], "Tanah warnanya coklat.", "🟫")
B(2, 3, "Matan ai (matahari) warnané …", "kuning", ["putih", "pelung", "selem"], "Matan ai warnanya kuning.", "☀️")
B(2, 3, "Langité warnané …", "pelung", ["barak", "coklat", "tangi"], "Langit warnanya pelung (biru).", "🌤️")
B(2, 3, "Biu (pisang) ané tasak (matang) warnané …", "kuning", ["gadang", "selem", "barak"], "Pisang matang kuning. Yang matah (mentah) gadang.", "🍌")
B(2, 3, "Biu ané matah (mentah) warnané …", "gadang", ["kuning", "tangi", "putih"], "Pisang mentah warnanya gadang (hijau).", "🍌")
B(3, 3, "Don (daun) warnané …", "gadang", ["barak", "pelung", "coklat"], "Daun warnanya gadang (hijau).", "🍃")
B(3, 3, "Tomat ané cenik (masih kecil) warnané …", "gadang", ["barak", "putih", "tangi"], "Tomat kecil masih gadang, kalau matang barak.", "🍅")
B(3, 3, "Ené gambar apa? Apa warnané?", "anggur, tangi", ["biu, kuning", "tomat, barak", "don, gadang"], "Anggur warnanya tangi (ungu).", "🍇")
I(1, "bahasa_bali", 1, 3, "Bahasa Bali dari warna biru adalah …", "pelung", "Biru = pelung.")
I(1, "bahasa_bali", 2, 3, "Bahasa Bali dari warna ungu adalah …", "tangi", "Ungu = tangi.")
I(1, "bahasa_bali", 3, 3, "Bahasa Bali dari warna hitam adalah …", "selem", "Hitam = selem.")
U(1, "bahasa_bali", 3, "Sebutkan empat adan warna (nama warna) dalam bahasa Bali!", "Barak, pelung, kuning, coklat, tangi, putih, selem, gadang.", WB)

# ---- Adan dina (LKS Bab 2) → Bab 4. Ejaan sesuai LKS: Redité.
DINA = [("Redité", "Minggu"), ("Soma", "Senin"), ("Anggara", "Selasa"), ("Buda", "Rabu"), ("Wraspati", "Kamis"), ("Sukra", "Jumat"), ("Saniscara", "Sabtu")]
for i, (bl, idn) in enumerate(DINA):
    others = [x[1] for x in DINA if x[1] != idn]
    B(1 + (i % 3), 4, f"\"{bl}\" Indonésiané hari …", idn, [others[(i + 1) % 6], others[(i + 3) % 6], others[(i + 5) % 6]], f"{bl} = {idn}.", **ID)
B(2, 4, "Bahasa Bali dari hari Senin adalah …", "Soma", ["Redité", "Buda", "Sukra"], "Senin = Soma.")
B(2, 4, "Bahasa Bali dari hari Minggu adalah …", "Redité", ["Soma", "Saniscara", "Anggara"], "Minggu = Redité.")
B(2, 4, "Rabu basa Baliné …", "Buda", ["Sukra", "Anggara", "Soma"], "Rabu = Buda.")
B(2, 4, "Muridé upacara bendéra dina …", "Soma", ["Sukra", "Saniscara", "Redité"], "Upacara bendera hari Senin = Soma.", "🇮🇩")
B(2, 4, "Kaping lima (hari kelima) Wraspati. Rahina mabaju …", "adat Bali", ["olahraga", "pramuka", "piyama"], "Wraspati (Kamis) memakai baju adat Bali.")
B(2, 4, "Kaping pitu Saniscara. Muridé …", "tusing masuk (libur)", ["upacara", "mabaju adat", "masuk kejep"], "Saniscara murid tidak masuk sekolah.")
B(3, 4, "Jani Redité, buin mani … (hari ini Minggu, besok …)", "Soma", ["Anggara", "Buda", "Saniscara"], "Redité → besok Soma.")
B(3, 4, "Mani Buda, buin aminggu … (besok Rabu, seminggu lagi …)", "Buda", ["Wraspati", "Soma", "Sukra"], "Seminggu lagi harinya sama: Buda.")
B(3, 4, "Jani Anggara. Dibi (kemarin) …", "Soma", ["Buda", "Redité", "Sukra"], "Sebelum Anggara adalah Soma.")
B(3, 4, "Jani Sukra. Mani (besok) …", "Saniscara", ["Wraspati", "Redité", "Buda"], "Setelah Sukra adalah Saniscara.")
B(3, 4, "\"Dibi\", \"jani\", \"mani\" artinya …", "kemarin, hari ini, besok", ["besok, hari ini, kemarin", "pagi, siang, malam", "satu, dua, tiga"], "Dibi = kemarin, jani = sekarang/hari ini, mani = besok.", **ID)
B(3, 4, "Hari setelah Soma adalah …", "Anggara", ["Redité", "Buda", "Wraspati"], "Redité, Soma, Anggara, Buda, Wraspati, Sukra, Saniscara.")
B(3, 4, "Hari sebelum Redité adalah …", "Saniscara", ["Soma", "Sukra", "Buda"], "Saniscara (Sabtu) → Redité (Minggu).")
B(3, 4, "Dalam satu minggu ada … dina.", "7 (pitu)", ["5 (lima)", "6 (nenem)", "10 (dasa)"], "Sapta Wara = 7 dina.", **ID)
I(1, "bahasa_bali", 1, 4, "Bahasa Bali dari hari Rabu adalah …", "Buda", "Rabu = Buda.")
I(1, "bahasa_bali", 2, 4, "Bahasa Bali dari hari Jumat adalah …", "Sukra", "Jumat = Sukra.")
I(1, "bahasa_bali", 3, 4, "Bahasa Bali dari hari Kamis adalah …", "Wraspati;Wrespati", "Kamis = Wraspati.")
I(1, "bahasa_bali", 3, 4, "Jani Redité, mani …", "Soma", "Setelah Redité adalah Soma.")
U(1, "bahasa_bali", 4, "Tuliskan nama-nama dina (hari) dalam bahasa Bali secara berurutan!", "Redité, Soma, Anggara, Buda, Wraspati, Sukra, Saniscara.", ["redité", "redite", "soma", "anggara", "buda", "wraspati", "sukra", "saniscara"])
# ---- Dedemenan / kegemaran (LKS Bab 2) → Bab 4
HOBI = [("ngigel", "menari", "💃"), ("magending", "bernyanyi", "🎤"), ("mamaca", "membaca", "📖"), ("mancing", "memancing", "🎣"),
        ("main bal", "main bola", "⚽"), ("ngelangi", "berenang", "🏊"), ("masepéda", "bersepeda", "🚲"), ("mendaki", "mendaki gunung", "🥾"),
        ("masak", "memasak", "🍳"), ("magambel", "main gamelan", "🥁")]
for i, (bl, idn, em) in enumerate(HOBI):
    others = [h[0] for h in HOBI if h[0] != bl]
    B(1 + (i % 3), 4, "Anak ané di gambar demen (suka) …", bl, [others[(i + 1) % 9], others[(i + 4) % 9], others[(i + 7) % 9]], f"{em} = anak {bl} ({idn}).", em)
B(1, 4, "Liang mamaca, ngigel, masepéda madan …", "dedemenan", ["geginan", "gegaén", "pelajahan"], "Yang kita sukai = dedemenan (kegemaran).")
B(2, 4, "\"Dedemenan\" artinya …", "kegemaran (hobi)", ["pekerjaan", "keluarga", "pelajaran"], "Dedemenan = kegemaran.", **ID)
B(2, 4, "Anak ngwarnin gambar nganggon …", "krayon", ["pancing", "papan", "bal"], "Mewarnai gambar memakai krayon.", "🖍️")
B(2, 4, "Suara ngiringin anak ngigel madan …", "gamelan", ["piano", "kendang saja", "radio"], "Tari Bali diiringi gamelan.", "💃🥁")
B(3, 4, "Sulingé mamunyi krana …", "maupin (ditiup)", ["depin (dibiarkan)", "pabalih (ditonton)", "pukul"], "Suling berbunyi karena ditiup.", "🎶")
B(3, 4, "🎤 Ené piranti anggon …", "magending (bernyanyi)", ["magambel", "ngigel", "mancing"], "Mikrofon untuk magending.", "🎤")
# ---- Salam rahajeng sesuai waktu → Bab 4
RAH = [("Rahajeng semeng", "Selamat pagi", "🌅"), ("Rahajeng tengai", "Selamat siang", "☀️"), ("Rahajeng sanja", "Selamat sore", "🌇"), ("Rahajeng wengi", "Selamat malam", "🌙")]
for i, (bl, idn, em) in enumerate(RAH):
    B(1 + (i % 2), 4, f"\"{bl}\" artinya …", idn, [x[1] for x in RAH if x[1] != idn], f"{bl} = {idn}.", **ID)
    B(1 + (i % 3), 4, f"Bahasa Bali dari \"{idn.lower()}\" adalah …", bl, [x[0] for x in RAH if x[0] != bl], f"{idn} = {bl}.")
B(2, 4, "Semeng-semeng (pagi hari) Made matemu ajak guru di sekolah. Made ngucapang …", "Rahajeng semeng", ["Rahajeng wengi", "Rahajeng sanja", "Rahajeng tengai"], "Pagi hari → Rahajeng semeng.", "🌅🏫")
B(2, 4, "Bulan suba nyunar (bulan sudah bersinar). Salam yang tepat adalah …", "Rahajeng wengi", ["Rahajeng semeng", "Rahajeng tengai", "Suksma"], "Malam hari → Rahajeng wengi.", "🌙⭐")
B(3, 4, "Jam 12 tengai (siang), Komang matemu ajak kakiang (kakek). Komang ngucapang …", "Rahajeng tengai", ["Rahajeng semeng", "Rahajeng sanja", "Rahajeng wengi"], "Siang hari → Rahajeng tengai.", "☀️")
B(3, 4, "Matan ai suba lakar engseb (matahari hampir terbenam). Salam yang tepat adalah …", "Rahajeng sanja", ["Rahajeng semeng", "Rahajeng wengi", "Rahajeng tengai"], "Sore hari → Rahajeng sanja.", "🌇")
I(1, "bahasa_bali", 1, 4, "Selamat pagi = Rahajeng …", "semeng", "Selamat pagi = Rahajeng semeng.")
I(1, "bahasa_bali", 2, 4, "Selamat malam = Rahajeng …", "wengi", "Selamat malam = Rahajeng wengi.")

# ---- Piranti masekolah (LKS Bab 4) → Bab 5
B(1, 5, "Piranti anggon nulis madan …", "potlot", ["pengapus", "tas", "pengaris"], "Alat untuk menulis = potlot (pensil).", "✏️")
B(1, 5, "Piranti anggon ngapus (menghapus) madan …", "pengapus", ["potlot", "pengaris", "krayon"], "Pengapus = penghapus.")
B(1, 5, "Piranti anggon ngaris (menggaris) madan …", "pengaris", ["pengosok", "méteran", "potlot"], "Pengaris = penggaris.", "📏")
B(1, 5, "Ené madan …", "krayon", ["potlot", "pulpén", "pengaris"], "Ené madan krayon.", "🖍️")
B(1, 5, "Tas gunané anggon …", "ngaba buku (membawa buku)", ["ngaba jaja", "ngaba sepatu", "ngaba yéh"], "Tas untuk membawa buku.", "🎒")
B(2, 5, "Piranti anggon nglanyingin (meruncingkan) pénsil madan …", "pengerot", ["kacip", "pléster", "pengapus"], "Pengerot = rautan pensil.")
B(2, 5, "Ené gambar … (tempat pensil)", "kotak pensil", ["kotak", "tas", "buku"], "Tempat pensil = kotak pensil.", "✏️📦")
B(2, 5, "Anggon nulis alus (menulis halus) madan buku …", "garis telu", ["gambar", "garis", "koran"], "Buku untuk menulis halus = buku garis telu.")
B(2, 5, "Buku anggon ngambar madan …", "buku gambar", ["koran", "kertas", "buku garis"], "Untuk menggambar = buku gambar.", "🎨")
B(2, 5, "Kacip (stapler) gunané anggon …", "ngacip kertas", ["ngunting", "ngaris", "nulis"], "Stapler untuk ngacip (menjepret) kertas.")
B(2, 5, "📎 Klip kertas gunané anggon …", "nyepit kertas", ["nulis", "nguék kertas", "ngaris"], "Klip untuk menjepit kertas.", "📎")
B(3, 5, "✂️ Gunting gunané anggon …", "ngunting", ["nulis", "ngapus", "ngaris"], "Gunting untuk menggunting.", "✂️")
B(3, 5, "Ené tongos iraga … (sekolah tempat kita …)", "malajah", ["macanda", "malaib", "masare"], "Sekolah tempat kita malajah (belajar).", "🏫")
B(3, 5, "Ené tongos … (perpustakaan / rak tempat …)", "buku", ["sepatu", "baju", "piring"], "Perpustakaan tempat buku.", "📚")
B(3, 5, "Yang BUKAN piranti masekolah adalah …", "piring", ["potlot", "pengapus", "pengaris"], "Piring adalah alat makan.", "🍽️")
I(1, "bahasa_bali", 1, 5, "Pensil dalam bahasa Bali adalah …", "potlot;pensil", "Pensil = potlot.")
I(1, "bahasa_bali", 2, 5, "Penghapus dalam bahasa Bali adalah …", "pengapus;pangapus", "Penghapus = pengapus.")
U(1, "bahasa_bali", 5, "Sebutkan tiga piranti masekolah!", "Potlot, pengapus, pengaris, buku, tas, krayon, gunting, pengerot, kotak pensil.", ["potlot", "pensil", "buku", "pengapus", "pangapus", "pengaris", "tas", "krayon", "gunting", "pengerot"])
# ---- Liang lan sebet (LKS Bab 4) → Bab 5
B(1, 5, "\"Liang\" artinya …", "senang / gembira", ["sedih", "marah", "takut"], "Liang = senang.", "😄", **ID)
B(1, 5, "\"Sebet\" artinya …", "sedih", ["senang", "lapar", "ngantuk"], "Sebet = sedih.", "😢", **ID)
B(2, 5, "Komang maan hadiah (dapat hadiah). Keneh Komang (perasaan Komang) …", "liang", ["sebet", "jejeh", "gedeg"], "Dapat hadiah → liang (senang).", "🎁")
B(2, 5, "Meong Made ilang (kucing Made hilang). Keneh Made …", "sebet", ["liang", "kedek", "becik"], "Kucing hilang → sebet (sedih).", "🐈")
B(2, 5, "Melali ka kebun binatang ngajak kulawarga. Keneh tiangé …", "liang", ["sebet", "gedeg", "jejeh"], "Jalan-jalan ke kebun binatang → liang (senang).", "🦁🐘")
B(3, 5, "Bahasa Bali dari \"senang\" adalah …", "liang", ["sebet", "jejeh", "gedeg"], "Senang = liang.")
B(3, 5, "Bahasa Bali dari \"sedih\" adalah …", "sebet", ["liang", "becik", "kedek"], "Sedih = sebet.")
I(1, "bahasa_bali", 2, 5, "Bahasa Bali dari \"senang\" adalah …", "liang;demen", "Senang = liang.")
I(1, "bahasa_bali", 3, 5, "Bahasa Bali dari \"sedih\" adalah …", "sebet", "Sedih = sebet.")
# ---- Wacana "Luu" (sumatif LKS) → Bab 5
LUU = "Luu\nDina Redité. Tiang melali ka pasih. Ditu tiang meli lumpia. Luuné entungang tiang di tong luu. Sawiréh tusing dadi ngura. Apang stata bersih pasihé. Tusing ada luu ané mura."
B(2, 5, "Baca wacana! Dina apa ané sambatanga?", "Redité", ["Saniscara", "Sukra", "Soma"], "Dina Redité.", LUU, imgType="passage", imgSpeak=LUU)
B(2, 5, "Baca wacana! Kija ia melali?", "ka pasih (ke pantai)", ["ka desa", "ka gunung", "ka pasar"], "Tiang melali ka pasih.", LUU, imgType="passage", imgSpeak=LUU)
B(2, 5, "Baca wacana! Meli apa ia ditu?", "lumpia", ["yéh", "nasi", "jaja"], "Ditu tiang meli lumpia.", LUU, imgType="passage", imgSpeak=LUU)
B(3, 5, "Baca wacana! Dija ngentungang luu?", "tong luu (tempat sampah)", ["biasé (pasir)", "pasihé (laut)", "jalan"], "Luuné entungang di tong luu.", LUU, imgType="passage", imgSpeak=LUU)
B(3, 5, "Luu ané anggon pupuk madan …", "organik", ["residu", "anorganik", "plastik"], "Sampah organik bisa jadi pupuk.", "♻️")

# ---- Pendidikan Pancasila kelas 1 — disamakan dengan LKS sekolah (Pendidikan Pancasila Kelas 1 SD/MI Semester 1)
P = lambda *a, **k: M(1, "pancasila", *a, **k)
# Bab 1 Aku dan Teman-Temanku (halaman Asesmen yang dikirim)
P(1, 1, "Wira senang bermain drum. Zizi suka memasak. Wira dan Zizi memiliki … yang berbeda.", "kegemaran", ["cita-cita", "kebiasaan", "rumah"], "Hal yang disukai = kegemaran.", "🥁🍳")
P(1, 1, "Saat berkenalan, selain nama lengkap kita juga menyebutkan …", "nama panggilan", ["nama ibu", "nama ayah", "nomor rumah"], "Berkenalan: sebutkan nama lengkap dan nama panggilan.")
P(1, 1, "Bermain harus rukun, supaya …", "disukai teman", ["dibenci teman", "banyak musuh", "cepat pulang"], "Anak yang rukun disukai teman.")
P(1, 1, "Saat bermain, hari sudah sore. Sebaiknya kamu …", "segera pulang", ["melanjutkan bermain", "pergi membeli jajan", "bersembunyi"], "Sore hari segera pulang, mandi, membantu orang tua.", "🌇")
P(2, 1, "Manfaat menghargai kegemaran teman adalah …", "tercipta kerukunan", ["teman sedikit", "terjadi perselisihan", "teman marah"], "Menghargai kegemaran teman → rukun.")
P(2, 1, "Hepi berasal dari suku Rote, Wita dari suku Betawi. Supaya tetap rukun, mereka sebaiknya …", "saling menghormati", ["saling merendahkan", "saling mencela", "tidak berteman"], "Berbeda suku tetap saling menghormati.")
P(2, 1, "Bianca mengejek temannya yang berambut keriting. Sikap Bianca sebaiknya …", "menghargai perbedaan", ["mengajak teman lain mengejek", "menjauhi teman itu", "tertawa saja"], "Setiap orang berbeda, kita harus menghargai.")
P(2, 1, "Perbedaan suku harus disikapi dengan saling menghargai, seperti semboyan …", "Bhinneka Tunggal Ika", ["Tut Wuri Handayani", "Maju Tak Gentar", "Merdeka"], "Bhinneka Tunggal Ika = berbeda-beda tetapi tetap satu.", "🦅")
P(2, 1, "Namaku Cut. Aku perempuan. Nama Cut biasanya berasal dari …", "Aceh", ["Sunda", "Jakarta", "Bali"], "Cut adalah nama dari Aceh.")
P(2, 1, "Permainan boi-boian menggunakan bola dan …", "pecahan genting", ["kelereng", "tali karet", "layang-layang"], "Boi-boian memakai bola dan tumpukan pecahan genting.")
P(2, 1, "Permainan lompat tali dilakukan minimal … orang.", "3", ["1", "2", "10"], "Dua orang memegang tali, satu orang melompat.", "🪢")
P(3, 1, "Hidup rukun mencerminkan sila ke- … Pancasila.", "3 (Persatuan Indonesia)", ["1", "2", "5"], "Sila ke-3 Persatuan Indonesia.")
P(3, 1, "Setiap hari Senin, sekolah mengadakan …", "upacara bendera", ["kerja bakti", "lomba", "libur"], "Senin = upacara bendera.", "🇮🇩")
P(3, 1, "Saat kelas gaduh (ramai), siswa tidak bisa fokus …", "belajar", ["bermain", "tidur", "makan"], "Kelas gaduh mengganggu belajar.")
P(3, 1, "Aturan di sekolah disebut juga …", "tata tertib", ["hadiah", "permainan", "pelajaran"], "Aturan sekolah = tata tertib.", "🏫")
P(3, 1, "Sikap yang harus diutamakan saat berkenalan adalah …", "sopan dan ramah", ["sombong", "malu-malu dan diam", "berteriak"], "Berkenalan dengan sopan dan ramah.", "🤝")
P(3, 1, "Apa akibat tata tertib tidak diterapkan?", "kelas menjadi tidak tertib / kacau", ["kelas menjadi rapi", "semua senang", "belajar lebih tenang"], "Tanpa tata tertib, keadaan jadi kacau.")
I(1, "pancasila", 2, 1, "Aturan di sekolah disebut tata …", "tertib", "Tata tertib.")
I(1, "pancasila", 3, 1, "Perbedaan harus dihargai, sesuai semboyan Bhinneka Tunggal …", "Ika", "Bhinneka Tunggal Ika.")
# Bab 1 — A. Aku mengenal diriku
P(1, 1, "Sebelum ke sekolah, kita mandi sendiri. Kita harus sudah …", "mandiri", ["malas", "manja", "dimandikan"], "Anak kelas 1 harus mandiri: mandi dan memakai sepatu sendiri.", "🚿")
P(1, 1, "Sebelum ke sekolah kita memakai sepatu. Tali sepatu harus diikat dengan …", "erat", ["longgar", "lepas", "gunting"], "Sepatu diikat erat, lakukan sendiri.", "👟")
P(1, 1, "Memberitahukan identitas diri disebut …", "perkenalan", ["permainan", "perpisahan", "pertengkaran"], "Memberitahukan identitas diri = perkenalan.", "🙋")
P(1, 1, "Saat berkenalan, kita bisa mengajak teman …", "berjabat tangan", ["berkelahi", "berlari", "bersembunyi"], "Berjabat tangan supaya saling mengenal.", "🤝")
P(1, 1, "Sebelum berkenalan sebaiknya memberi …", "salam", ["makanan", "nasihat", "hadiah"], "Awali dengan salam.")
P(1, 1, "Berkenalan dapat … teman.", "menambah", ["mengurangi", "menghilangkan", "memarahi"], "Berkenalan menambah teman.")
P(1, 1, "Yang merupakan penyampaian salam adalah …", "selamat pagi", ["siapa namamu?", "sampai jumpa", "terima kasih"], "Selamat pagi = salam.", "🌅")
P(1, 1, "Perkenalkan dirimu dengan …", "percaya diri", ["malu-malu", "marah", "menangis"], "Berkenalan dengan percaya diri.")
P(2, 1, "Manfaat berkenalan adalah …", "memiliki banyak teman", ["dimusuhi", "tidak punya teman", "sering bertengkar"], "Dengan berkenalan kita punya banyak teman yang bisa membantu.")
P(2, 1, "Memiliki banyak teman bisa membuat kita …", "senang", ["sedih", "marah", "sendirian"], "Banyak teman membuat senang.", "😊")
P(2, 1, "Apa fungsi menyebutkan nama panggilan saat berkenalan?", "supaya mudah dipanggil teman", ["supaya ditertawakan", "supaya teman pergi", "supaya terlihat sombong"], "Nama panggilan memudahkan teman memanggil kita.")
# anggota tubuh (gambar + panah)
for bl, idn in [("gidat", "dahi"), ("duur", "kepala"), ("paningalan", "mata"), ("kuping", "telinga"), ("cunguh", "hidung"), ("pipi", "pipi"),
                ("bibih", "mulut"), ("jagut", "dagu"), ("pala", "bahu"), ("lima", "tangan"), ("jeriji lima", "jari"), ("batis", "kaki")]:
    opts = ["dahi", "kepala", "mata", "telinga", "hidung", "pipi", "mulut", "dagu", "bahu", "tangan", "jari", "kaki"]
    k = opts.index(idn); wrong = [opts[(k + d) % 12] for d in (1, 4, 7)]
    P(1 + (k % 3), 1, "Bagian tubuh yang ditunjuk panah adalah …", idn, wrong, f"Yang ditunjuk adalah {idn}.", body=bl)
P(2, 1, "Kita mengenal anggota tubuh sebagai rasa syukur terhadap …", "ciptaan Tuhan", ["teman", "guru", "mainan"], "Tubuh adalah ciptaan Tuhan.")
# B. Aku mengenal teman-temanku: karakteristik individu
P(1, 1, "Nisa berambut panjang, keriting, berkulit putih, dan matanya sipit. Itu adalah ciri … Nisa.", "fisik", ["hobi", "agama", "suku"], "Rambut, kulit, mata = ciri fisik.")
P(1, 1, "Jenis kelamin ada …", "dua: laki-laki dan perempuan", ["satu", "tiga", "empat"], "Jenis kelamin: laki-laki dan perempuan.", "👦👧")
P(1, 1, "🎤 Anak suka bernyanyi. Hobi anak tersebut adalah …", "menyanyi", ["menari", "melukis", "memasak"], "Hobi menyanyi.", "🎤")
P(1, 1, "Kamu pandai menggambar. Temanmu ingin belajar menggambar darimu. Sebaiknya kamu …", "mengajari", ["mengejek", "menasihati", "menolak"], "Bantu teman belajar.", "🎨")
P(1, 1, "Kamu pandai menari. Temanmu ingin belajar menari darimu. Sebaiknya kamu …", "mengajari", ["mengejek", "menasihati", "pergi"], "Ajari teman dengan senang hati.", "💃")
P(1, 1, "Teman-teman dari berbagai agama harus …", "dihormati", ["dihindari", "dimusuhi", "diejek"], "Hormati teman yang berbeda agama.")
P(2, 1, "Contoh sikap positif terhadap perbedaan adalah …", "saling menghargai", ["saling mencaci", "saling mengejek", "saling memukul"], "Perbedaan disikapi dengan saling menghargai.")
P(2, 1, "Manfaat menghargai keragaman fisik teman adalah …", "saling menyayangi", ["timbul konflik", "mengurangi teman", "bertengkar"], "Menghargai perbedaan → saling menyayangi.")
P(2, 1, "Anton dari suku Jawa, Bela dari suku Batak. Keberagaman mereka adalah …", "suku", ["agama", "hobi", "umur"], "Jawa dan Batak adalah suku.")
P(2, 1, "(1) Dinar suka makan permen. (2) Feri suka bermain sepak bola. (3) Rudi selalu bermain bersama. (4) Gani gemar mewarnai. Yang termasuk keberagaman kegemaran adalah nomor …", "(2) dan (4)", ["(1) dan (3)", "(3) dan (4)", "(1) dan (2)"], "Sepak bola dan mewarnai adalah kegemaran/hobi.")
P(2, 1, "Keberagaman hobi menumbuhkan …", "kebersamaan", ["pertengkaran", "kesombongan", "kemalasan"], "Beda hobi → ingin saling belajar → bersama.")
P(2, 1, "Orang yang lebih pintar sebaiknya …", "membantu temannya", ["mengejek temannya", "sombong", "diam saja"], "Kecerdasan dipakai untuk membantu teman.")
P(2, 1, "Watak orang berbeda-beda. Contoh watak adalah …", "pemberani, pemalu, periang, pendiam", ["tinggi, pendek, gemuk", "Jawa, Bali, Batak", "pagi, siang, malam"], "Watak: pemberani, pemalu, periang, pendiam.")
P(2, 1, "Perbedaan suku atau ras dapat … budaya.", "memperkaya", ["menghancurkan", "menghilangkan", "mengurangi"], "Suku yang beragam memperkaya budaya Indonesia.")
P(2, 1, "Ada orang yang masih kanak-kanak, remaja, dan dewasa. Itu adalah perbedaan …", "umur", ["suku", "hobi", "agama"], "Kanak-kanak, remaja, dewasa = umur.")
P(3, 1, "Karakteristik individu adalah … dari Tuhan.", "anugerah / ciptaan", ["hukuman", "mainan", "hadiah teman"], "Setiap orang diciptakan Tuhan berbeda-beda.")
P(3, 1, "Membeda-bedakan teman dapat menimbulkan …", "perselisihan", ["kerukunan", "persahabatan", "kebahagiaan"], "Jangan membeda-bedakan teman.")
P(3, 1, "Sikap toleransi membuat hidup …", "damai", ["ribut", "kacau", "sedih"], "Toleransi → damai.")
P(3, 1, "Jika tidak ada toleransi, maka akan terjadi …", "konflik", ["persatuan", "kedamaian", "kerukunan"], "Tanpa toleransi → konflik.")
P(3, 1, "Pentingnya sikap toleransi di Indonesia adalah …", "supaya tetap menjaga keutuhan NKRI", ["supaya bertengkar", "supaya berbeda", "supaya sendiri"], "Toleransi menjaga keutuhan NKRI.", "🇮🇩")
P(3, 1, "Keragaman suku dan ras di Indonesia menjadi alat … bangsa.", "pemersatu", ["pemecah", "penghancur", "pengganggu"], "Keragaman menjadi alat pemersatu bangsa.")
P(3, 1, "Nasionalisme tumbuh dari rasa cinta …", "tanah air", ["mainan", "jajan", "diri sendiri"], "Nasionalisme = cinta tanah air.")
P(3, 1, "Konflik dapat terjadi saat ada perbedaan … yang tidak dihargai.", "pendapat", ["sepatu", "makanan", "warna baju"], "Saling menghargai pendapat.")
# suku-suku dalam LKS
SUKU = [("Gayo", "Aceh", "kopi Gayo"), ("Minahasa", "Sulawesi Utara", "kelapa dan cengkeh"), ("Betawi", "Jakarta", "ondel-ondel"), ("Osing", "Banyuwangi, Jawa Timur", "tari dan gamelan"), ("Loloan", "Jembrana, Bali", "baju kurung")]
for i, (s, asal, ciri) in enumerate(SUKU):
    others = [x[1] for x in SUKU if x[1] != asal]
    P(2 + (i % 2), 1, f"Suku {s} berasal dari …", asal, others[:3], f"Suku {s} dari {asal}.")
P(2, 1, "Ondel-ondel, gambang kromong, dan kerak telor berasal dari suku …", "Betawi", ["Gayo", "Minahasa", "Osing"], "Budaya Betawi dari Jakarta.")
P(3, 1, "Suku Gayo terkenal dengan produksi …", "kopi", ["cengkeh", "batik", "garam"], "Kopi Gayo dari Aceh.", "☕")
P(3, 1, "Suku Loloan adalah komunitas muslim di …", "Jembrana, Bali", ["Jakarta", "Aceh", "Manado"], "Suku Loloan di Jembrana, Bali.")
# C. Aturan main bersama teman + permainan tradisional
P(1, 1, "Bermain bersama adalah contoh hidup …", "rukun", ["bertengkar", "sendiri", "malas"], "Bermain bersama = hidup rukun.", "🤸")
P(1, 1, "Aturan bermain biasanya disampaikan secara …", "lisan", ["tertulis", "surat", "gambar"], "Aturan main hanya disampaikan secara lisan.")
P(1, 1, "Sebelum bermain kita harus meminta izin kepada …", "orang tua", ["teman", "tetangga", "kucing"], "Minta izin orang tua supaya mereka tidak khawatir.")
P(1, 1, "Setelah selesai bermain, mainan harus …", "dirapikan", ["dibuang", "dibiarkan", "dirusak"], "Rapikan mainan supaya awet.", "🧸")
P(2, 1, "Saat bermain, kita tidak boleh …", "curang", ["adil", "bergiliran", "berbagi"], "Bermain harus adil, tidak curang.")
P(2, 1, "Berbagi mainan dengan teman menunjukkan sikap …", "bersatu", ["sombong", "curang", "pelit"], "Berbagi mainan = sikap bersatu.")
P(2, 1, "Mela menunggu giliran bermain. Apa dampak jika tidak mau menunggu giliran?", "terjadi pertengkaran", ["permainan lebih seru", "semua senang", "cepat menang"], "Melanggar giliran bisa membuat bertengkar.")
P(2, 1, "Saat bermain di rumah teman dan butuh sesuatu, sebaiknya kita …", "meminta bantuan / izin", ["mengambil sendiri", "pulang diam-diam", "marah"], "Jangan mengambil sendiri; itu kesopanan.")
P(2, 1, "Sportivitas saat bermain harus …", "dijunjung tinggi", ["dilupakan", "dilanggar", "disembunyikan"], "Bermain dengan sportif.")
P(2, 1, "Egrang adalah permainan tradisional dari …", "Jawa Barat", ["Bali", "Aceh", "Papua"], "Egrang dari Jawa Barat, memakai sepasang bambu.")
P(2, 1, "Saat bermain egrang, kita harus menjaga …", "keseimbangan", ["kebersihan", "suara", "makanan"], "Egrang butuh keseimbangan.")
P(2, 1, "Bola bekel dimainkan dengan satu bola bekel dan … biji bekel.", "enam", ["dua", "sepuluh", "tiga"], "1 bola bekel dan 6 biji bekel.")
P(3, 1, "Papan congklak memiliki … lubang.", "16", ["10", "6", "20"], "2 lubang besar dan 14 lubang kecil = 16.")
P(3, 1, "Pemenang permainan congklak adalah yang memiliki …", "biji terbanyak", ["biji paling sedikit", "lubang terbanyak", "papan terbesar"], "Biji terbanyak menang.")
P(3, 1, "Dalam permainan petak umpet, penjaga bertugas …", "mencari teman yang bersembunyi", ["bersembunyi", "melempar bola", "menyentil kelereng"], "Penjaga mencari teman yang bersembunyi.")
P(3, 1, "Bentengan dimainkan dengan membagi pemain menjadi … kelompok.", "dua", ["tiga", "empat", "satu"], "Bentengan: dua kelompok mempertahankan benteng.")
P(3, 1, "Kelereng (gundu) dimainkan dengan cara …", "menyentil kelereng", ["melempar bola", "melompat tali", "berlari"], "Sentil kelereng sampai mengenai kelereng teman.")
P(3, 1, "Jangan bermain sampai petang, supaya …", "tidak mengganggu orang lain", ["dimarahi", "bisa lebih lama", "menang"], "Perhatikan waktu bermain.")
# Tata tertib sekolah
P(1, 1, "Aturan di sekolah dibuat oleh …", "guru", ["orang tua", "teman", "pedagang"], "Tata tertib sekolah dibuat oleh guru.")
P(1, 1, "Kegiatan belajar mengajar dimulai pukul …", "07.00", ["10.00", "12.00", "05.00"], "Sekolah mulai pukul 07.00, jangan terlambat.", "⏰")
P(1, 1, "Siswa berhak menggunakan fasilitas sekolah. Siswa juga berkewajiban … fasilitas sekolah.", "menjaga", ["merusak", "mencoret", "membawa pulang"], "Fasilitas sekolah harus dijaga.")
P(1, 1, "Meja dan kursi di kelas tidak boleh …", "dicoret-coret", ["dibersihkan", "dirapikan", "diduduki"], "Jangan mencoret meja dan kursi.")
P(2, 1, "Siswa yang terlambat harus melapor kepada …", "guru piket", ["kepala desa", "teman", "penjual kantin"], "Terlambat → lapor guru piket.")
P(2, 1, "Siswa yang berhalangan hadir harus membuat …", "surat izin", ["gambar", "PR", "jajan"], "Tidak masuk → surat izin.", "✉️")
P(2, 1, "Tugas piket kelas dibagi secara …", "adil", ["curang", "acak sendiri", "untuk satu orang"], "Piket dibagi adil supaya kelas bersih.", "🧹")
P(3, 1, "Mengikuti upacara bendera merupakan bentuk sikap …", "nasionalisme", ["malas", "sombong", "curang"], "Upacara = cinta tanah air (nasionalisme).", "🇮🇩")
P(3, 1, "Adanya tata tertib diharapkan siswa dapat …", "disiplin", ["malas", "terlambat", "nakal"], "Tata tertib membuat siswa disiplin.")
P(3, 1, "Pernyataan benar: (1) Guru membuat aturan untuk anak di rumah. (2) Aturan di rumah dibuat orang tua. (3) Aturan hanya ada di sekolah. (4) Anak yang tidak taat aturan mendapat sanksi.", "(2) dan (4)", ["(1) dan (3)", "(2) dan (3)", "(1) dan (4)"], "Aturan rumah dibuat orang tua; pelanggar mendapat sanksi.")
I(1, "pancasila", 1, 1, "Memberitahukan identitas diri disebut …", "perkenalan", "Perkenalan.")
I(1, "pancasila", 2, 1, "Papan congklak memiliki … lubang.", "16;enam belas", "2 besar + 14 kecil = 16.")
U(1, "pancasila", 1, "Sebutkan macam-macam watak teman!", "Pemberani, pemalu, periang, pendiam.", ["pemberani", "pemalu", "periang", "pendiam"])
U(1, "pancasila", 1, "Sebutkan cara menyikapi perbedaan!", "Saling menghargai, toleransi, menerima keberagaman, tidak membeda-bedakan teman.", ["menghargai", "toleransi", "menerima", "membeda"])
U(1, "pancasila", 1, "Sebutkan tiga permainan tradisional!", "Egrang, bola bekel, congklak, petak umpet, bentengan, kelereng, lompat tali, boi-boian.", ["egrang", "bekel", "congklak", "petak umpet", "bentengan", "kelereng", "lompat tali", "boi"])

# Bab 2 Aku Patuh pada Aturan — A. Aturan dalam keluargaku
P(1, 2, "Aturan adalah ketentuan yang dibuat untuk …", "mengatur", ["bermain", "dilanggar", "hadiah"], "Aturan = ketentuan yang dibuat untuk mengatur.")
P(1, 2, "Orang yang melanggar aturan akan mendapatkan …", "sanksi (hukuman)", ["hadiah", "pujian", "uang"], "Pelanggar aturan mendapat sanksi, BUKAN hadiah.")
P(1, 2, "Keluarga inti terdiri atas …", "orang tua dan anak", ["kakek dan nenek saja", "guru dan murid", "teman-teman"], "Keluarga inti = ayah, ibu, dan anak.", "👨‍👩‍👧")
P(1, 2, "Di rumah, sepatu sebaiknya diletakkan di …", "rak sepatu", ["kasur", "meja makan", "dapur"], "Supaya rapi dan sepatu tidak rusak.", "👟")
P(2, 2, "Tujuan aturan adalah menciptakan kehidupan yang …", "tertib", ["kacau", "berantakan", "ribut"], "Aturan membuat hidup tertib.")
P(2, 2, "Pada hari Minggu, Dito membantu ayah membersihkan ruang tamu. Dito adalah anak yang …", "rajin", ["malas", "nakal", "sombong"], "Membantu orang tua = rajin.", "🧹")
P(2, 2, "Aturan di rumah biasanya …", "tidak tertulis", ["ditulis di papan", "dibuat oleh guru", "dibuat oleh tetangga"], "Aturan di rumah tidak tertulis, tetapi harus dipatuhi.")
P(2, 2, "Aturan berisi hak dan …", "kewajiban", ["hadiah", "permainan", "jajan"], "Aturan berisi hak dan kewajiban.")
# Aturan pagi, siang, sore, malam
WAKTU = [("pagi", ["Bangun tidur sebelum matahari terbit", "Merapikan tempat tidur", "Sarapan bersama keluarga", "Berpamitan sebelum pergi ke sekolah"], "🌅"),
         ("siang", ["Pulang sekolah tepat waktu", "Meletakkan alas kaki di rak", "Menaruh perlengkapan sekolah pada tempatnya", "Ganti pakaian rumah"], "☀️"),
         ("sore", ["Bermain secukupnya", "Mandi setelah bermain", "Membantu orang tua", "Mengerjakan pekerjaan rumah"], "🌇"),
         ("malam", ["Menyiapkan keperluan sekolah", "Mengerjakan tugas sekolah", "Menggosok gigi sebelum tidur", "Tidur tidak sampai larut malam"], "🌙")]
NAMES = [w[0] for w in WAKTU]
for i, (wk, acts, em) in enumerate(WAKTU):
    for j, a in enumerate(acts):
        P(1 + (j % 3), 2, f"\"{a}\" adalah aturan di rumah saat … hari.", wk, [n for n in NAMES if n != wk], f"{a} = aturan {wk} hari.", em)
P(1, 2, "🪥 Anak menggosok gigi sebelum tidur. Aturan tersebut merupakan aturan di rumah saat … hari.", "malam", ["pagi", "siang", "sore"], "Menggosok gigi sebelum tidur = malam hari.")
P(2, 2, "👟 Anak meletakkan sepatu di rak sepulang sekolah. Itu aturan di rumah saat … hari.", "siang", ["pagi", "sore", "malam"], "Pulang sekolah, sepatu di rak = siang hari.")
P(2, 2, "Anak belajar di meja dengan lampu menyala. Kegiatan itu dilakukan pada … hari.", "malam", ["pagi", "siang", "sore"], "Mengerjakan tugas sekolah = malam hari.", "📚💡")
P(2, 2, "⏰ Anak bangun tidur dan menguap. Aturan yang dilaksanakan anak tersebut adalah …", "bangun pagi", ["tidur tepat waktu", "merapikan kamar", "makan siang"], "Bangun tidur sebelum matahari terbit.")
P(2, 2, "Pukul 06.00 Mario sudah selesai mandi. Mario bangun pagi supaya …", "tidak terburu-buru", ["terlambat", "bisa tidur lagi", "dimarahi"], "Bangun pagi supaya tidak terburu-buru.", "⏰")
P(3, 2, "Sebelum keluar rumah kita harus berpamitan dan menyebutkan tujuan, supaya …", "orang tua tidak khawatir", ["orang tua marah", "cepat sampai", "dapat uang jajan"], "Berpamitan supaya orang tua tidak khawatir.", "👋")
P(3, 2, "Sopan dalam bertutur kata artinya …", "tidak berbicara kasar", ["berbicara dengan nada tinggi", "berteriak", "membentak"], "Bicara sopan: tidak kasar dan tidak bernada tinggi.")
P(3, 2, "Ibu memasak menggunakan kompor dengan hati-hati supaya …", "tidak terjadi kebakaran", ["masakan cepat dingin", "kompor rusak", "dapur kotor"], "Hati-hati memakai kompor agar tidak kebakaran.", "🍳🔥")
P(3, 2, "Ruang TV kosong tetapi TV dan lampu tetap menyala. Aturan yang dilanggar adalah …", "mematikan peralatan elektronik", ["membersihkan kamar tidur", "menyapu halaman", "makan bersama"], "Matikan alat elektronik jika tidak dipakai.", "📺")
P(3, 2, "Sikap tertib di rumah membuat orang tua menjadi …", "senang", ["marah", "sebal", "sedih"], "Anak tertib → orang tua senang.", "😊")
# B. Manfaat aturan
P(1, 2, "Manfaat menaati aturan di rumah adalah keluarga lebih …", "tenteram dan harmonis", ["ribut", "bertengkar", "berantakan"], "Manfaat aturan: tenteram, harmonis, rukun, saling menyayangi.")
P(2, 2, "Jika semua anggota keluarga menaati aturan, maka …", "tidak terjadi pertengkaran", ["sering bertengkar", "rumah berantakan", "semua sedih"], "Taat aturan → rukun, tidak bertengkar.")
P(2, 2, "Kamu dan kakakmu memiliki tugas berbeda. Walaupun berbeda, kalian harus saling …", "membantu", ["mengejek", "mencela", "memukul"], "Saudara saling membantu.")
P(2, 2, "Tugasmu sudah selesai, tetapi tugas temanmu belum. Sikapmu sebaiknya …", "membantu", ["mengejek", "mencela", "pulang saja"], "Membantu teman = sikap baik.")
P(3, 2, "Edo membuat layang-layang di teras, lalu langsung bermain dan lupa membersihkan sampahnya. Sikap Edo mencerminkan …", "melanggar aturan", ["taat aturan", "rajin", "peduli lingkungan"], "Tidak membersihkan sampah = melanggar aturan.", "🪁")
P(3, 2, "Tugas yang diberikan orang tua harus dilakukan dengan …", "ikhlas dan tanggung jawab", ["marah", "malas", "terpaksa"], "Kerjakan tugas dengan ikhlas dan bertanggung jawab.")
P(3, 2, "Siapa yang bertugas merapikan kamar tidurmu?", "diri sendiri", ["tetangga", "guru", "teman"], "Kamar sendiri dirapikan sendiri.", "🛏️")
P(3, 2, "Nenek sedang menyapu halaman. Apa yang sebaiknya kamu lakukan?", "membantu nenek", ["diam saja", "menertawakan", "bermain di halaman"], "Bantu orang tua dan nenek.", "👵🧹")
P(3, 2, "Ibu sedang menyiapkan makan. Sikapmu sebaiknya …", "membantu ibu menata meja", ["bermain HP", "menunggu sambil marah", "pergi bermain"], "Bantu ibu menyiapkan makan.", "🍽️")
P(1, 2, "Saat makan di rumah sebaiknya di …", "ruang makan", ["kamar tidur", "kamar mandi", "teras"], "Makan di ruang makan.", "🍽️")
P(2, 2, "Setelah selesai belajar, buku-buku harus …", "dirapikan / disimpan di tempatnya", ["dibiarkan di lantai", "dibuang", "dicoret-coret"], "Rapikan buku setelah belajar.", "📚")
P(3, 2, "Bagaimana supaya kita bisa beristirahat di kamar dengan nyaman?", "kamar bersih dan rapi", ["kamar berantakan", "banyak sampah", "lampu menyala terang"], "Kamar bersih dan rapi → nyaman.", "🛏️")
# C. Aku peduli dengan tempat tinggalku
P(1, 2, "Membuang sampah ke selokan dapat menimbulkan …", "banjir", ["udara segar", "lingkungan indah", "taman"], "Selokan tersumbat sampah → banjir.", "🌊")
P(1, 2, "Alat untuk membersihkan debu adalah …", "kemoceng", ["pel", "pengki", "ember"], "Kemoceng untuk membersihkan debu.")
P(1, 2, "Alat untuk menyapu lantai adalah …", "sapu", ["kemoceng", "ember", "lap"], "Menyapu memakai sapu.", "🧹")
P(1, 2, "Pel dan ember gunanya untuk …", "membersihkan lantai", ["membersihkan atap", "membersihkan halaman", "menyiram tanaman"], "Mengepel lantai memakai pel dan ember.", "🪣")
P(1, 2, "Alat untuk membersihkan kaca jendela adalah …", "kain lap", ["sapu lidi", "pengki", "cangkul"], "Kaca dibersihkan dengan kain lap.", "🪟")
P(2, 2, "Setelah menyapu, sampah dikumpulkan dengan …", "pengki", ["kemoceng", "ember", "lap"], "Pengki untuk mengumpulkan sampah hasil menyapu.")
P(2, 2, "Perabotan seperti meja, lemari, dan kursi dibersihkan dengan …", "kemoceng", ["pel", "cangkul", "sapu lidi"], "Debu di perabot dibersihkan dengan kemoceng.")
P(2, 2, "Urutan mengepel yang benar: (1) masukkan kain pel ke air sabun, (2) usapkan kain pel ke lantai, (3) sapu lantai dahulu. Urutannya …", "(3) – (1) – (2)", ["(2) – (1) – (3)", "(1) – (3) – (2)", "(1) – (2) – (3)"], "Sapu dulu, lalu basahi pel, lalu pel lantai.")
P(2, 2, "Lantai rumah harus bersih dari …", "debu", ["minyak wangi", "daun hiasan", "karpet"], "Lantai harus bersih dari debu.")
P(2, 2, "Saluran air (selokan) di lingkungan sekitar sebaiknya dibersihkan setiap …", "minggu", ["bulan", "tahun", "hari raya"], "Selokan rutin dibersihkan setiap minggu.")
P(2, 2, "Selokan harus rutin dibersihkan supaya …", "tidak tersumbat kotoran", ["airnya hilang", "banyak sampah", "bau"], "Supaya tidak tersumbat daun atau sampah.")
P(2, 2, "Kasur yang lembap dapat menjadi tempat …", "jamur", ["nyamuk", "lalat", "semut"], "Kasur lembap → tumbuh jamur. Jemur kasur!")
P(2, 2, "Akibat sampah berserakan yaitu …", "menimbulkan bau", ["rumah menjadi indah", "lalat menjauh", "udara segar"], "Sampah berserakan → bau dan banyak lalat.")
P(2, 2, "Jenis sampah ada dua, yaitu …", "organik dan anorganik", ["besar dan kecil", "basah dan panas", "merah dan biru"], "Sampah organik (daun, sisa makanan) dan anorganik (plastik, kaleng).", "♻️")
P(3, 2, "Mengapa sampah tidak boleh dibakar?", "menimbulkan polusi udara dan penyakit", ["agar cepat habis", "supaya hangat", "supaya wangi"], "Asap pembakaran beracun, bisa menyebabkan infeksi paru-paru.", "🔥")
P(3, 2, "Orang yang wajib menjaga kebersihan rumah adalah …", "semua anggota keluarga", ["orang tua saja", "ibu saja", "tetangga"], "Semua anggota keluarga wajib menjaga kebersihan.")
P(3, 2, "Lingkungan yang bersih dan sehat adalah … kita bersama.", "tanggung jawab", ["hak", "hadiah", "mainan"], "Menjaga lingkungan = tanggung jawab bersama.")
P(3, 2, "Membuang sampah di tempat sampah merupakan sikap …", "terpuji", ["tercela", "malas", "sombong"], "Membuang sampah pada tempatnya = terpuji.", "🗑️")
P(3, 2, "Lingkungan yang bersih memiliki udara yang …", "bebas polusi", ["berbau", "penuh asap", "kotor"], "Lingkungan bersih → udara bersih.")
P(3, 2, "Supaya jauh dari penyakit, kita harus tinggal di lingkungan …", "sehat", ["kotor", "banyak lalat", "penuh sampah"], "Lingkungan sehat menjauhkan penyakit.")
P(3, 2, "🏭 Lingkungan dengan banyak asap pabrik tidak nyaman ditinggali karena …", "banyak sampah dan polusi", ["udara bersih", "banyak pepohonan", "sejuk"], "Asap pabrik → polusi udara.")
P(3, 2, "Lingkungan yang damai menjadi tempat yang …", "nyaman", ["menakutkan", "berisik", "kotor"], "Lingkungan damai = nyaman.")
P(3, 2, "Ciri lingkungan rumah yang asri adalah …", "bersih, sejuk, banyak tanaman hijau", ["kotor dan panas", "banyak sampah", "berdebu"], "Asri = bersih, sejuk, dan hijau.", "🌳🏡")
P(3, 2, "Manfaat kerja bakti membersihkan lingkungan adalah …", "lingkungan bersih dan sehat", ["lingkungan kotor", "warga bertengkar", "banyak sampah"], "Kerja bakti → lingkungan bersih, warga rukun.")
P(3, 2, "Apa manfaat jika lingkungan rumah bersih?", "kita sehat dan nyaman", ["banyak nyamuk", "mudah sakit", "bau"], "Rumah bersih → sehat dan nyaman.")
P(1, 2, "Kapan kita harus mencuci pakaian?", "saat pakaian kotor", ["saat pakaian baru", "setahun sekali", "tidak perlu"], "Pakaian kotor dicuci supaya bersih.", "👕")
P(2, 2, "Anak memakai masker dan sarung tangan sambil menyikat kloset. Apa yang dilakukannya?", "membersihkan toilet", ["mencuci piring", "menyapu halaman", "mengepel teras"], "Ia sedang membersihkan toilet.", "🚽")
# Cerita Boni dan lalat
P(2, 2, "Lalat suka menghinggapi makanan yang …", "tidak ditutup", ["ditutup rapat", "di kulkas", "masih panas"], "Tutup makanan supaya tidak dihinggapi lalat.", "🪰")
P(2, 2, "Boni memakan makanan yang sudah dihinggapi lalat. Akibatnya Boni …", "sakit perut / diare", ["lebih sehat", "tidak apa-apa", "lebih kuat"], "Makanan dihinggapi lalat bisa menyebabkan diare.", "🪰🤢")
P(3, 2, "Apabila tidak taat aturan, maka kita akan …", "merasakan dampaknya", ["mendapat hadiah", "lebih sehat", "dipuji"], "Melanggar aturan ada akibatnya.")
I(1, "pancasila", 1, 2, "Alat untuk membersihkan debu adalah …", "kemoceng", "Kemoceng untuk debu.")
I(1, "pancasila", 2, 2, "Sampah yang dibakar menimbulkan polusi …", "udara", "Membakar sampah → polusi udara.")
I(1, "pancasila", 2, 2, "Kasur yang lembap menjadi tempat tumbuhnya …", "jamur", "Kasur lembap → jamur.")
I(1, "pancasila", 3, 2, "Jenis sampah ada dua, yaitu organik dan …", "anorganik", "Organik dan anorganik.")
I(1, "pancasila", 3, 2, "Aturan di rumah dibuat oleh orang …", "tua", "Aturan di rumah dibuat oleh orang tua.")
U(1, "pancasila", 2, "Sebutkan nama-nama alat kebersihan!", "Sapu, pel, ember, kemoceng, pengki, kain lap, sikat.", ["sapu", "pel", "ember", "kemoceng", "pengki", "lap", "sikat"])
U(1, "pancasila", 2, "Sebutkan aturan di rumah saat malam hari!", "Makan malam, menyiapkan keperluan sekolah, mengerjakan tugas, cuci tangan dan kaki, menggosok gigi, tidur tidak larut malam.", ["makan", "menyiapkan", "tugas", "cuci", "gosok gigi", "menggosok", "tidur"])
U(1, "pancasila", 2, "Tuliskan cara merawat lingkungan rumah!", "Membuang sampah pada tempatnya, tidak membakar sampah, rutin membersihkan selokan, menyapu, menanam pohon.", ["sampah", "membakar", "selokan", "menyapu", "menanam", "membersihkan"])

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
