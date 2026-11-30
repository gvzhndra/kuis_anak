// Ikon mapel bergambar (SVG) untuk mapel yang tidak punya emoji yang pas.
// Pakai di file mapel: "iconArt": "bali" | "pura" | "garuda" (field "icon" emoji tetap dipakai sebagai cadangan).
(function () {
  const svg = (body, vb = "0 0 100 100") => `<svg class="subjart" viewBox="${vb}" aria-hidden="true">${body}</svg>`;
  window.SUBJ_ART = {
    // Pulau Bali: barat sempit, timur melebar, semenanjung Bukit di selatan, Nusa Penida di tenggara
    bali: svg(`
      <rect x="2" y="12" width="96" height="76" rx="18" fill="#BDE7F7"/>
      <path d="M8 38 C14 33 22 33 30 34 C40 35 48 30 58 31 C68 32 76 30 84 36 C90 40 92 47 88 52
               C84 57 76 58 70 60 C66 61 63 64 60 66 C58 68 59 72 56 74 C52 76 48 73 50 69
               C51 66 54 64 52 62 C46 58 38 55 30 51 C22 47 13 45 8 42 Z"
            fill="#4CAF50" stroke="#1B5E20" stroke-width="2.5" stroke-linejoin="round"/>
      <path d="M60 40 L64 32 L68 40 Z" fill="#6D4C41"/><path d="M62.4 35 L64 32 L65.6 35 Z" fill="#fff"/>
      <ellipse cx="78" cy="70" rx="7" ry="4.5" fill="#4CAF50" stroke="#1B5E20" stroke-width="2"/>`),
    // Meru: bangunan pura beratap ijuk bertumpuk (seperti Pura Ulun Danu Beratan), berdiri di atas air
    pura: svg(`
      <rect x="0" y="86" width="100" height="14" rx="3" fill="#90CAF9"/>
      <path d="M8 92 q6 -3 12 0 M40 95 q6 -3 12 0 M74 92 q6 -3 12 0" stroke="#fff" stroke-width="1.6" fill="none"/>
      <rect x="26" y="78" width="48" height="10" fill="#9E9E9E" stroke="#424242" stroke-width="1.6"/>
      <rect x="32" y="70" width="36" height="9" fill="#A1887F" stroke="#4E342E" stroke-width="1.6"/>
      <rect x="44" y="72" width="12" height="7" fill="#5D4037"/>
      ${[0, 1, 2, 3, 4, 5, 6].map(k => {
        const y = 70 - k * 8.6, w = 42 - k * 4.6, top = w * 0.62;
        return `<path d="M${50 - w} ${y} L${50 - top} ${y - 6} L${50 + top} ${y - 6} L${50 + w} ${y} Z" fill="#2B2B2B" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/>
                <rect x="${50 - top * 0.8}" y="${y - 8.6}" width="${top * 1.6}" height="2.6" fill="#8D6E63"/>`;
      }).join("")}
      <path d="M50 4 L53 10 L47 10 Z" fill="#C9A227" stroke="#7A5A00" stroke-width="1"/>`),
    // Perisai Garuda Pancasila: empat bidang merah-putih dengan perisai hitam berbintang di tengah
    garuda: svg(`
      <clipPath id="perisai"><path d="M41 46 H59 V62 C59 70 54 74 50 76 C46 74 41 70 41 62 Z"/></clipPath>
      <g clip-path="url(#perisai)"><rect x="41" y="46" width="9" height="12" fill="#C62828"/><rect x="50" y="46" width="9" height="12" fill="#fff"/>
        <rect x="41" y="58" width="9" height="18" fill="#fff"/><rect x="50" y="58" width="9" height="18" fill="#C62828"/></g>
      <path d="M41 46 H59 V62 C59 70 54 74 50 76 C46 74 41 70 41 62 Z" fill="none" stroke="#4A0000" stroke-width="1.2"/>
      <path d="M45 54 H55 V60 C55 63 52 65 50 66 C48 65 45 63 45 60 Z" fill="#222"/>
      <path d="M50 55.5 L51.1 58.3 L54 58.4 L51.7 60.1 L52.5 62.9 L50 61.3 L47.5 62.9 L48.3 60.1 L46 58.4 L48.9 58.3 Z" fill="#FFD54F"/>`, "36 44.5 28 32.5")
  };
})();
