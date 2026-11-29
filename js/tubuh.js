// Gambar anak (SVG) dengan lingkaran + panah merah yang menunjuk satu bagian tubuh (angga sarira).
// Dipakai soal/materi dengan field "body": "<nama Bali>", nama sesuai LKS Bahasa Bali kelas 1 (lihat PARTS).
// Anak digambar tanpa baju (seperti gambar di LKS) supaya tangkah (dada) dan pungsed (pusar) bisa ditunjuk.
(function () {
  // [x, y, jari-jari lingkaran penanda]
  const PARTS = {
    "duur": [110, 52, 44],        // kepala
    "bok": [110, 23, 15],         // rambut
    "gidat": [110, 39, 8],        // dahi
    "alis": [122, 45, 8],
    "paningalan": [122, 54, 8],   // mata
    "kuping": [145, 58, 11],      // telinga
    "cunguh": [110, 64, 8],       // hidung
    "pipi": [131, 69, 8],
    "bibih": [110, 77, 9],        // mulut
    "jagut": [110, 88, 7],        // dagu
    "baong": [110, 97, 8],        // leher
    "pala": [141, 110, 12],       // bahu
    "tangkah": [110, 132, 17],    // dada
    "pungsed": [110, 170, 9],     // pusar
    "siku": [171, 156, 12],
    "lima": [189, 207, 17],       // tangan
    "jeriji lima": [190, 222, 11],// jari tangan
    "entud": [130, 262, 12],      // lutut
    "batis": [133, 284, 24],      // kaki
    "jeriji batis": [139, 309, 9] // jari kaki
  };
  const SK = "#F4C49B", LINE = "#9A6440", HAIR = "#4A2C1A", PANTS = "#3F51B5", RED = "#EF476F";
  const limb = (pts, w, c) => `<polyline points="${pts}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const toes = (x) => [-8, -4, 0, 4, 8].map(d => `<circle cx="${x + d}" cy="${306}" r="2.6" fill="${SK}" stroke="${LINE}" stroke-width="0.8"/>`).join("");
  const figure = () => `
    ${limb("92,226 90,262 88,294", 18, SK)}${limb("128,226 130,262 132,294", 18, SK)}
    <ellipse cx="85" cy="300" rx="14" ry="7" fill="${SK}" stroke="${LINE}" stroke-width="1"/><ellipse cx="135" cy="300" rx="14" ry="7" fill="${SK}" stroke="${LINE}" stroke-width="1"/>
    ${toes(81)}${toes(139)}
    <path d="M86,262 Q90,258 94,262 M126,262 Q130,258 134,262" fill="none" stroke="${LINE}" stroke-width="1.5"/>
    <path d="M78,106 Q110,98 142,106 L146,194 L74,194 Z" fill="${SK}" stroke="${LINE}" stroke-width="1.5"/>
    ${limb("80,112 49,156 33,198", 16, SK)}${limb("140,112 171,156 187,198", 16, SK)}
    <circle cx="31" cy="207" r="11" fill="${SK}"/><circle cx="189" cy="207" r="11" fill="${SK}"/>
    ${[[25, 219], [31, 221], [37, 219], [183, 219], [189, 221], [195, 219]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="3.2" ry="5" fill="${SK}"/>`).join("")}
    <path d="M96,128 Q102,124 108,128 M112,128 Q118,124 124,128" fill="none" stroke="${LINE}" stroke-width="1.3"/>
    <circle cx="110" cy="170" r="2.6" fill="${LINE}"/>
    <path d="M74,188 L146,188 L149,232 L114,232 L110,214 L106,232 L71,232 Z" fill="${PANTS}"/>
    <rect x="100" y="84" width="20" height="20" rx="4" fill="${SK}"/>
    <circle cx="75" cy="58" r="8" fill="${SK}" stroke="${LINE}" stroke-width="1.5"/><circle cx="145" cy="58" r="8" fill="${SK}" stroke="${LINE}" stroke-width="1.5"/>
    <circle cx="110" cy="55" r="34" fill="${SK}" stroke="${LINE}" stroke-width="1.5"/>
    <path d="M76,52 Q76,13 110,15 Q144,13 144,52 Q138,30 110,30 Q82,30 76,52 Z" fill="${HAIR}"/>
    <path d="M91,46 Q98,41 105,46 M115,46 Q122,41 129,46" fill="none" stroke="${HAIR}" stroke-width="3" stroke-linecap="round"/>
    <circle cx="98" cy="54" r="4" fill="#2b2b2b"/><circle cx="122" cy="54" r="4" fill="#2b2b2b"/>
    <circle cx="89" cy="69" r="5" fill="#F7A1A1" opacity=".7"/><circle cx="131" cy="69" r="5" fill="#F7A1A1" opacity=".7"/>
    <path d="M110,58 Q105,68 112,68" fill="none" stroke="${LINE}" stroke-width="2" stroke-linecap="round"/>
    <path d="M101,75 Q110,83 119,75" fill="none" stroke="#C2453A" stroke-width="3" stroke-linecap="round"/>`;
  window.BODY_SVG = function (part) {
    const p = PARTS[part];
    if (!p) return "";
    const [x, y, r] = p, x0 = x + r + 4, xs = 248;
    return `<svg class="bodysvg" viewBox="-10 0 270 320" role="img" aria-label="gambar anak, satu bagian tubuh ditunjuk panah">
      ${figure()}
      <circle class="bodymark" cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${RED}" stroke-width="4"/>
      <line x1="${xs}" y1="${y}" x2="${x0 + 10}" y2="${y}" stroke="${RED}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="${x0},${y} ${x0 + 14},${y - 9} ${x0 + 14},${y + 9}" fill="${RED}"/>
    </svg>`;
  };
  window.BODY_PARTS = Object.keys(PARTS);
  window.BODY_FIGURE = figure; // gambar anak tanpa penanda (dipakai lembar cetak di buku/_sumber_soal)
})();
