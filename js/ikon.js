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
    // Candi bentar (gapura terbelah) dari bata merah dengan atap bertingkat
    pura: svg(`
      <rect x="6" y="88" width="88" height="6" rx="2" fill="#8D6E63"/>
      ${[0, 1].map(s => {
        const m = s ? "scale(-1,1) translate(-100,0)" : "";
        return `<g transform="${m}">
          <path d="M10 88 L10 64 L14 64 L14 52 L18 52 L18 40 L22 40 L22 28 L26 28 L26 16 L30 10 L34 16 L34 28 L38 28
                   L38 40 L42 40 L42 52 L44 52 L44 88 Z" fill="#C0532F" stroke="#5D2A17" stroke-width="2.2" stroke-linejoin="round"/>
          <path d="M12 72 H44 M16 58 H44 M20 46 H42 M24 34 H38" stroke="#F3D8A8" stroke-width="2.4"/>
          <rect x="22" y="74" width="12" height="8" fill="#5D2A17" opacity=".35"/></g>`;
      }).join("")}
      <path d="M44 88 L50 80 L56 88" fill="none" stroke="#8D6E63" stroke-width="2"/>`),
    // Siluet Garuda Pancasila: sayap terbentang, perisai di dada, kepala menoleh ke kanan, ekor mengembang
    garuda: svg(`
      <g fill="#C9A227" stroke="#7A5A00" stroke-width="1.6" stroke-linejoin="round">
        <path d="M44 40 L6 20 L10 28 L4 30 L10 36 L4 40 L12 44 L8 49 L18 50 L16 56 L42 56 Z"/>
        <path d="M56 40 L94 20 L90 28 L96 30 L90 36 L96 40 L88 44 L92 49 L82 50 L84 56 L58 56 Z"/>
        <path d="M40 76 L32 92 L40 88 L44 95 L50 89 L56 95 L60 88 L68 92 L60 76 Z"/>
        <path d="M40 34 C40 26 46 22 52 22 C58 22 61 26 60 30 C62 30 66 31 68 33 L61 35 C61 38 60 40 58 42 L60 78 L40 78 Z"/>
        <path d="M46 22 L44 14 L49 19 L50 11 L53 18 L57 13 L56 22" />
      </g>
      <clipPath id="perisai"><path d="M41 46 H59 V62 C59 70 54 74 50 76 C46 74 41 70 41 62 Z"/></clipPath>
      <g clip-path="url(#perisai)"><rect x="41" y="46" width="9" height="12" fill="#C62828"/><rect x="50" y="46" width="9" height="12" fill="#fff"/>
        <rect x="41" y="58" width="9" height="18" fill="#fff"/><rect x="50" y="58" width="9" height="18" fill="#C62828"/></g>
      <path d="M41 46 H59 V62 C59 70 54 74 50 76 C46 74 41 70 41 62 Z" fill="none" stroke="#4A0000" stroke-width="1.6"/>
      <path d="M45 54 H55 V60 C55 63 52 65 50 66 C48 65 45 63 45 60 Z" fill="#222"/>
      <path d="M50 55.5 L51.1 58.3 L54 58.4 L51.7 60.1 L52.5 62.9 L50 61.3 L47.5 62.9 L48.3 60.1 L46 58.4 L48.9 58.3 Z" fill="#FFD54F"/>
      <circle cx="56" cy="28" r="1.8" fill="#4A0000"/>`)
  };
})();
