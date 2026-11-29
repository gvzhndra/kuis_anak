"""Mini materi 📖 Belajar Dulu — Pendidikan Pancasila kelas 1 → data/kelas1/belajar_pancasila.json
Isi diringkas dari LKS sekolah (Pendidikan Pancasila Kelas 1 SD/MI Semester 1, Kurikulum Merdeka).
Jalankan: python3 tools/gen_belajar_pancasila_k1.py"""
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
    d["say"] = [{"text": say or (title + ". " + ". ".join(f"{r[1]}, {r[2]}" for r in rows)), "lang": "id"}]
    return d

T = []
# ===================================================== BAB 1 Aku dan Teman-Temanku
T.append({"id": "diri", "icon": "🙋", "color": "var(--c1)", "title": "Aku & Berkenalan", "sub": "mandiri · perkenalan", "steps": ["cards", "order", "quiz"],
  "cards": [R("Aku anak mandiri", [("🚿", "Mandi sendiri", "harus bersih"), ("👟", "Pakai sepatu sendiri", "tali diikat erat")],
              "Anak kelas 1 sudah bisa melakukannya sendiri, tanpa bantuan orang tua."),
            R("Perkenalan", [("🙋", "Perkenalan", "memberitahukan identitas diri"), ("👋", "Beri salam dulu", "misalnya \"Selamat pagi\""),
                             ("📛", "Sebut nama lengkap", "dan nama panggilan"), ("🤝", "Berjabat tangan", "dengan percaya diri")],
              "Manfaat berkenalan: menambah teman. Teman bisa saling membantu."),
            R("Kenapa sebut nama panggilan?", [("🗣️", "Nama panggilan", "supaya teman mudah memanggil kita")])],
  "orders": [{"title": "Urutan berkenalan", "icon": "🤝", "steps": [{"pic": "👋", "t": "memberi salam"}, {"pic": "📛", "t": "menyebut nama lengkap"}, {"pic": "🗣️", "t": "menyebut nama panggilan"}, {"pic": "🤝", "t": "berjabat tangan"}]}],
  "quiz": [Q("Memberitahukan identitas diri disebut …", "perkenalan", ["permainan", "perpisahan", "pertengkaran"], "Perkenalan."),
           Q("Sebelum berkenalan sebaiknya memberi …", "salam", ["makanan", "nasihat", "hadiah"], "Awali dengan salam."),
           Q("Berkenalan dapat … teman.", "menambah", ["mengurangi", "menghilangkan", "memarahi"], "Berkenalan menambah teman."),
           Q("Yang merupakan penyampaian salam adalah …", "selamat pagi", ["siapa namamu?", "sampai jumpa", "terima kasih"], "Selamat pagi = salam."),
           Q("Memiliki banyak teman bisa membuat kita …", "senang", ["sedih", "marah", "sendirian"], "Banyak teman membuat senang.")], "quizMix": 5})
TUBUH = [("dahi", "gidat", "di atas mata"), ("kepala", "duur", "bagian paling atas"), ("mata", "paningalan", "untuk melihat"), ("telinga", "kuping", "untuk mendengar"),
         ("hidung", "cunguh", "untuk mencium bau"), ("pipi", "pipi", "di samping hidung"), ("mulut", "bibih", "untuk makan dan bicara"), ("dagu", "jagut", "di bawah mulut"),
         ("bahu", "pala", "di atas lengan"), ("tangan", "lima", "untuk memegang"), ("jari", "jeriji lima", "ada lima di tiap tangan"), ("kaki", "batis", "untuk berjalan")]
T.append({"id": "tubuh", "icon": "🧍", "color": "var(--c3)", "title": "Anggota Tubuh", "sub": "dahi, pipi, dagu, bahu …",
  "cards": [R("Tubuhku ciptaan Tuhan", [("🙏", "Mengenal anggota tubuh", "sebagai rasa syukur kepada Tuhan"), ("🧼", "Tubuh harus dijaga", "supaya tetap sehat")])]
           + [W(i, f, body=b) for i, b, f in TUBUH],
  "quiz": [Q("Kita mengenal anggota tubuh sebagai rasa syukur terhadap …", "ciptaan Tuhan", ["teman", "guru", "mainan"], "Tubuh ciptaan Tuhan.")], "quizMix": 1})
T.append({"id": "beragam", "icon": "🌈", "color": "var(--c6)", "title": "Teman Berbeda-beda", "sub": "fisik, hobi, watak, suku …", "steps": ["cards", "quiz"],
  "cards": [R("Karakteristik individu", [("👧", "Ciri fisik", "rambut, kulit, mata"), ("👦👧", "Jenis kelamin", "laki-laki dan perempuan"), ("🙏", "Agama", "saling menghormati"),
                                         ("⚽", "Hobi", "menumbuhkan kebersamaan"), ("🧠", "Kecerdasan", "yang pintar membantu teman"), ("👶🧑", "Umur", "kanak-kanak, remaja, dewasa")],
              "Karakteristik individu adalah anugerah (ciptaan) dari Tuhan."),
            R("Watak teman", [("🦁", "pemberani", ""), ("🙈", "pemalu", ""), ("😄", "periang", ""), ("🤐", "pendiam", "")], "Watak setiap orang berbeda-beda.",
              "Watak teman. Pemberani. Pemalu. Periang. Pendiam."),
            R("Cara menghadapi perbedaan", [("🤝", "Toleransi", "membuat hidup damai"), ("🦅", "Bhinneka Tunggal Ika", "berbeda-beda tetapi tetap satu"),
                                             ("💬", "Menghargai pendapat", "supaya tidak konflik"), ("🚫", "Jangan membeda-bedakan teman", "bisa terjadi perselisihan")]),
            R("Manfaat keragaman", [("🇮🇩", "Menumbuhkan sikap bersatu", "keragaman = alat pemersatu bangsa"), ("❤️", "Menumbuhkan nasionalisme", "cinta tanah air"),
                                     ("🕊️", "Menumbuhkan toleransi", "menjaga keutuhan NKRI"), ("🎭", "Mengenal kekayaan budaya", "budaya daerah melengkapi budaya Indonesia")])],
  "quiz": [Q("Contoh sikap positif terhadap perbedaan adalah …", "saling menghargai", ["saling mencaci", "saling mengejek", "saling memukul"], "Saling menghargai."),
           Q("Kamu pandai menggambar. Temanmu ingin belajar darimu. Sebaiknya kamu …", "mengajari", ["mengejek", "menasihati", "menolak"], "Bantu teman.", "🎨"),
           Q("Anton dari suku Jawa, Bela dari suku Batak. Keberagaman mereka adalah …", "suku", ["agama", "hobi", "umur"], "Jawa dan Batak = suku."),
           Q("Jika tidak ada toleransi, maka akan terjadi …", "konflik", ["persatuan", "kedamaian", "kerukunan"], "Tanpa toleransi → konflik."),
           Q("Manfaat menghargai keragaman fisik teman adalah …", "saling menyayangi", ["timbul konflik", "mengurangi teman", "bertengkar"], "Saling menyayangi."),
           Q("Contoh watak adalah …", "pemberani, pemalu, periang", ["tinggi, pendek, gemuk", "Jawa, Bali, Batak", "pagi, siang, malam"], "Watak = sifat.")], "quizMix": 5})
T.append({"id": "suku", "icon": "🗺️", "color": "var(--c4)", "title": "Suku di Indonesia", "sub": "Gayo, Minahasa, Betawi …", "steps": ["cards", "quiz"],
  "cards": [R("Suku dan asalnya", [("☕", "Suku Gayo", "Aceh", "terkenal kopi Gayo"), ("🥥", "Suku Minahasa", "Sulawesi Utara", "pertanian kelapa dan cengkeh"),
                                   ("🎎", "Suku Betawi", "Jakarta", "ondel-ondel, kerak telor, nasi uduk"), ("💃", "Suku Osing", "Banyuwangi, Jawa Timur", "tari dan gamelan"),
                                   ("🕌", "Suku Loloan", "Jembrana, Bali", "komunitas muslim, baju kurung")],
              "Perbedaan suku memperkaya budaya Indonesia."),
            R("Nama dan asal daerah", [("📛", "Cut", "nama dari Aceh"), ("🏝️", "Rote", "suku dari Nusa Tenggara Timur"), ("🏙️", "Betawi", "suku asli Jakarta")],
              "Berbeda suku tetap saling menghormati.")],
  "quiz": [Q("Suku Minahasa berasal dari …", "Sulawesi Utara", ["Kalimantan Selatan", "Jawa Timur", "Bali"], "Minahasa = Sulawesi Utara."),
           Q("Ondel-ondel dan kerak telor berasal dari suku …", "Betawi", ["Gayo", "Minahasa", "Osing"], "Betawi = Jakarta."),
           Q("Suku Gayo terkenal dengan …", "kopi", ["cengkeh", "batik", "garam"], "Kopi Gayo.", "☕"),
           Q("Suku Loloan ada di …", "Jembrana, Bali", ["Jakarta", "Aceh", "Manado"], "Loloan = Jembrana, Bali."),
           Q("Namaku Cut. Nama Cut biasanya berasal dari …", "Aceh", ["Sunda", "Jakarta", "Bali"], "Cut = Aceh.")], "quizMix": 5})
T.append({"id": "tradisional", "icon": "🪀", "color": "var(--c5)", "title": "Permainan Tradisional", "sub": "egrang, bekel, congklak …",
  "cards": [W("egrang", "dari Jawa Barat, sepasang bambu, harus seimbang", svg="egrang"), W("bola bekel", "1 bola bekel dan 6 biji bekel", svg="bekel"),
            W("congklak", "16 lubang: 2 besar, 14 kecil; biji terbanyak menang", svg="congklak"), W("petak umpet", "penjaga mencari teman yang bersembunyi", pic="🙈"),
            W("bentengan", "dua kelompok menjaga benteng (tiang/pohon)", pic="🏰"), W("kelereng", "disebut gundu, kelereng disentil", svg="kelereng"),
            W("lompat tali", "minimal 3 orang", svg="lompattali"), W("boi-boian", "bola dan tumpukan pecahan genting", svg="boi")],
  "quiz": [Q("Papan congklak memiliki … lubang.", "16", ["10", "6", "20"], "2 besar + 14 kecil = 16."),
           Q("Egrang berasal dari …", "Jawa Barat", ["Bali", "Aceh", "Papua"], "Egrang dari Jawa Barat."),
           Q("Bola bekel dimainkan dengan … biji bekel.", "enam", ["dua", "sepuluh", "tiga"], "6 biji bekel.")], "quizMix": 2})
T.append({"id": "aturanmain", "icon": "🤸", "color": "var(--c2)", "title": "Aturan Bermain", "sub": "izin, adil, giliran …", "steps": ["cards", "quiz"],
  "cards": [R("Bermain bersama = hidup rukun", [("🗣️", "Aturan bermain", "disampaikan secara lisan"), ("🏅", "Sportivitas", "harus dijunjung tinggi")]),
            R("Aturan saat bermain", [("👨‍👩‍👧", "Minta izin orang tua", "supaya tidak khawatir"), ("⚖️", "Tidak boleh curang", "bermain dengan adil"),
                                      ("⏳", "Menunggu giliran", "kalau tidak, bisa bertengkar"), ("🤲", "Berbagi mainan", "sikap bersatu"),
                                      ("🧸", "Merapikan mainan", "supaya awet"), ("🌇", "Perhatikan waktu", "jangan sampai petang"),
                                      ("🙏", "Meminta bantuan", "jangan mengambil sendiri (sopan)")])],
  "quiz": [Q("Bermain harus rukun, supaya …", "disukai teman", ["dibenci teman", "banyak musuh", "cepat pulang"], "Rukun → disukai teman."),
           Q("Hari sudah sore saat bermain. Sebaiknya kamu …", "segera pulang", ["melanjutkan bermain", "membeli jajan", "bersembunyi"], "Segera pulang.", "🌇"),
           Q("Saat bermain, kita tidak boleh …", "curang", ["adil", "bergiliran", "berbagi"], "Jangan curang."),
           Q("Mela tidak mau menunggu giliran. Dampaknya …", "terjadi pertengkaran", ["semua senang", "cepat menang", "lebih seru"], "Bisa bertengkar."),
           Q("Aturan bermain disampaikan secara …", "lisan", ["tertulis", "surat", "gambar"], "Lisan.")], "quizMix": 5})
T.append({"id": "tatib", "icon": "🏫", "color": "var(--c3)", "title": "Tata Tertib Sekolah", "sub": "07.00, seragam rapi, piket …", "steps": ["cards", "quiz"],
  "cards": [R("Tata tertib = aturan sekolah", [("👩‍🏫", "Dibuat oleh guru", "dipatuhi seluruh siswa"), ("✅", "Tujuannya", "siswa disiplin")]),
            R("Isi tata tertib", [("⏰", "Tidak terlambat", "masuk pukul 07.00"), ("🧑‍🏫", "Terlambat", "melapor ke guru piket"), ("👕", "Seragam", "lengkap, bersih, rapi"),
                                  ("✉️", "Tidak masuk", "membuat surat izin"), ("🙇", "Sopan santun", ""), ("🧹", "Menjaga kebersihan", "ketertiban dan keamanan")]),
            R("Di kelas", [("🚫", "Tidak mencoret meja dan kursi", ""), ("🤫", "Tidak membuat gaduh", "supaya fokus belajar"), ("🧹", "Piket kelas", "dibagi secara adil"),
                           ("🇮🇩", "Upacara hari Senin", "sikap nasionalisme"), ("🏫", "Fasilitas sekolah", "boleh dipakai, wajib dijaga")])],
  "quiz": [Q("Kegiatan belajar dimulai pukul …", "07.00", ["10.00", "12.00", "05.00"], "07.00."),
           Q("Siswa yang terlambat melapor kepada …", "guru piket", ["teman", "penjual kantin", "satpam saja"], "Guru piket."),
           Q("Aturan di sekolah disebut …", "tata tertib", ["hadiah", "permainan", "pelajaran"], "Tata tertib."),
           Q("Saat kelas gaduh, siswa tidak bisa fokus …", "belajar", ["bermain", "tidur", "makan"], "Belajar.")], "quizMix": 5})
# ===================================================== BAB 2 Aku Patuh pada Aturan
T.append({"id": "aturan", "icon": "📜", "color": "var(--c1)", "title": "Apa itu Aturan?", "sub": "aturan, sanksi, manfaat", "steps": ["cards", "quiz"],
  "cards": [R("Aturan", [("📜", "Aturan", "ketentuan yang dibuat untuk mengatur"), ("✅", "Tujuannya", "hidup tertib dan disiplin"), ("⚠️", "Pelanggar aturan", "mendapat sanksi (bukan hadiah!)")]),
            R("Aturan di rumah", [("👨‍👩‍👧", "Dibuat oleh", "orang tua"), ("👪", "Keluarga inti", "orang tua dan anak"), ("📝", "Tidak tertulis", "tetapi harus dipatuhi"),
                                  ("⚖️", "Berisi", "hak dan kewajiban")]),
            R("Sikap tertib di rumah", [("🤲", "Membantu orang tua", ""), ("👋", "Berpamitan", "supaya orang tua tidak khawatir"), ("🗣️", "Berbicara sopan", "tidak kasar, tidak bernada tinggi"),
                                        ("🍳", "Hati-hati memakai kompor", "supaya tidak kebakaran"), ("📺", "Matikan alat elektronik", "jika tidak dipakai")]),
            R("Manfaat aturan di rumah", [("🕊️", "Keluarga tenteram", "dan harmonis"), ("🚫", "Tidak terjadi", "pertengkaran"), ("🤝", "Kerukunan", "tetap terjaga"), ("❤️", "Saling menyayangi", "")],
              "Anak yang tertib membuat orang tua senang.")],
  "quiz": [Q("Orang yang melanggar aturan mendapatkan …", "sanksi", ["hadiah", "pujian", "uang"], "Sanksi, bukan hadiah."),
           Q("Aturan di rumah dibuat oleh …", "orang tua", ["guru", "teman", "tetangga"], "Orang tua."),
           Q("Sikap tertib di rumah membuat orang tua …", "senang", ["marah", "sebal", "sedih"], "Senang."),
           Q("Berpamitan sebelum pergi supaya …", "orang tua tidak khawatir", ["orang tua marah", "cepat sampai", "dapat jajan"], "Tidak khawatir."),
           Q("Keluarga inti terdiri atas …", "orang tua dan anak", ["kakek dan nenek", "guru dan murid", "teman"], "Orang tua dan anak.")], "quizMix": 5})
WAKTU = [("pagi", "🌅", ["bangun sebelum matahari terbit", "merapikan tempat tidur", "mandi dan berganti pakaian", "sarapan bersama keluarga", "berpamitan ke sekolah"]),
         ("siang", "☀️", ["pulang sekolah tepat waktu", "meletakkan sepatu di rak", "menaruh perlengkapan sekolah", "ganti pakaian rumah", "makan siang"]),
         ("sore", "🌇", ["bermain secukupnya", "mandi setelah bermain", "membantu orang tua", "mengerjakan pekerjaan rumah"]),
         ("malam", "🌙", ["makan malam", "menyiapkan keperluan sekolah", "mengerjakan tugas sekolah", "cuci tangan dan kaki", "menggosok gigi", "tidur tidak larut malam"])]
T.append({"id": "waktu", "icon": "🕐", "color": "var(--c4)", "title": "Aturan Pagi sampai Malam", "sub": "pagi · siang · sore · malam", "steps": ["cards", "order", "quiz"],
  "cards": [R(f"Aturan {w} hari {em}", [(em, a, "") for a in acts]) for w, em, acts in WAKTU],
  "orders": [{"title": f"Urutkan kegiatan {w} hari", "icon": em, "steps": [{"pic": em, "t": a} for a in acts]} for w, em, acts in WAKTU if w in ("pagi", "malam")],
  "quiz": [Q("Menggosok gigi sebelum tidur adalah aturan saat … hari.", "malam", ["pagi", "siang", "sore"], "Malam.", "🪥"),
           Q("Meletakkan sepatu di rak sepulang sekolah adalah aturan saat … hari.", "siang", ["pagi", "sore", "malam"], "Siang.", "👟"),
           Q("Merapikan tempat tidur adalah aturan saat … hari.", "pagi", ["siang", "sore", "malam"], "Pagi.", "🛏️"),
           Q("Mandi setelah bermain adalah aturan saat … hari.", "sore", ["pagi", "siang", "malam"], "Sore.", "🚿"),
           Q("Mario bangun pagi supaya …", "tidak terburu-buru", ["terlambat", "bisa tidur lagi", "dimarahi"], "Tidak terburu-buru.", "⏰"),
           Q("Mengerjakan tugas sekolah di meja belajar dilakukan pada … hari.", "malam", ["pagi", "siang", "sore"], "Malam.", "📚")], "quizMix": 5})
T.append({"id": "alat", "icon": "🧹", "color": "var(--c3)", "title": "Alat Kebersihan", "sub": "sapu, pel, kemoceng …",
  "cards": [W("sapu", "untuk menyapu lantai dan halaman", pic="🧹"), W("pel dan ember", "untuk membersihkan (mengepel) lantai", svg="mop"),
            W("kemoceng", "untuk membersihkan debu di meja, lemari, kursi", svg="duster"), W("kain lap", "untuk mengelap meja dan kaca jendela", svg="rag"),
            W("pengki", "untuk mengumpulkan sampah hasil menyapu", svg="dustpan"), W("tempat sampah", "tempat membuang sampah", pic="🗑️"),
            R("Alat lainnya", [("🚽", "sikat", "untuk membersihkan toilet"), ("👕", "mencuci pakaian", "saat pakaian kotor")])],
  "orders": [{"title": "Urutan mengepel lantai", "icon": "🪣", "steps": [{"pic": "🧹", "t": "sapu lantai terlebih dahulu"}, {"pic": "🫧", "t": "masukkan kain pel ke air sabun"}, {"pic": "🪣", "t": "usapkan kain pel ke lantai"}]}],
  "steps": ["cards", "match", "listen", "order", "quiz"],
  "quiz": [Q("Alat untuk membersihkan debu adalah …", "kemoceng", ["pel", "pengki", "ember"], "Kemoceng."),
           Q("Pel dan ember gunanya untuk …", "membersihkan lantai", ["membersihkan atap", "membersihkan halaman", "menyiram tanaman"], "Lantai.")], "quizMix": 2})
T.append({"id": "lingkungan", "icon": "🌳", "color": "var(--c6)", "title": "Merawat Lingkungan", "sub": "sampah, selokan, asri", "steps": ["cards", "quiz"],
  "cards": [R("Cara merawat lingkungan rumah", [("🗑️", "Buang sampah pada tempatnya", "jangan ke selokan → banjir"), ("🔥", "Tidak membakar sampah", "asapnya racun, polusi udara, sakit paru-paru"),
                                                ("🚰", "Rutin membersihkan selokan", "setiap minggu, supaya tidak tersumbat")]),
            R("Jenis sampah ada dua", [("🍌", "Organik", "daun, sisa makanan → bisa jadi pupuk"), ("🥤", "Anorganik", "plastik, kaleng, botol")]),
            R("Rumah bersih", [("🛏️", "Kasur lembap", "tempat tumbuh jamur"), ("🪰", "Sampah berserakan", "bau dan banyak lalat"), ("👨‍👩‍👧", "Wajib menjaga kebersihan", "semua anggota keluarga"),
                               ("🌳", "Lingkungan asri", "bersih, sejuk, banyak tanaman hijau"), ("💪", "Lingkungan bersih", "kita sehat, udara bebas polusi")]),
            R("Cerita Boni", [("🪰", "Lalat hinggap", "di makanan yang tidak ditutup"), ("🤢", "Boni memakannya", "lalu sakit perut / diare"), ("✅", "Pelajarannya", "taati aturan, tutup makanan")])],
  "quiz": [Q("Membuang sampah ke selokan dapat menimbulkan …", "banjir", ["udara segar", "taman", "lingkungan indah"], "Banjir.", "🌊"),
           Q("Kasur yang lembap menjadi tempat …", "jamur", ["nyamuk", "lalat", "semut"], "Jamur."),
           Q("Jenis sampah ada dua, yaitu …", "organik dan anorganik", ["besar dan kecil", "basah dan panas", "merah dan biru"], "Organik dan anorganik.", "♻️"),
           Q("Sampah tidak boleh dibakar karena …", "menimbulkan polusi udara", ["cepat habis", "supaya wangi", "supaya hangat"], "Polusi udara."),
           Q("Lalat suka menghinggapi makanan yang …", "tidak ditutup", ["ditutup rapat", "di kulkas", "masih panas"], "Tutup makanan.", "🪰"),
           Q("Orang yang wajib menjaga kebersihan rumah adalah …", "semua anggota keluarga", ["ibu saja", "orang tua saja", "tetangga"], "Semua anggota keluarga.")], "quizMix": 5})

OUT = {"title": "Belajar Dulu", "lang": "id", "note": "Mini materi Pendidikan Pancasila kelas 1, diringkas dari LKS sekolah. Ketuk kartu untuk mendengar.", "topics": T}
json.dump(OUT, open("data/kelas1/belajar_pancasila.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(T), "topik")
