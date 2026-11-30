/* 📖 Belajar Dulu — mini materi + permainan + mini kuis (untuk anak yang belum lancar membaca)
 * Isi materi: data/kelasN/<subject.lessons>.json  ·  Dipanggil dari app.js lewat window.KUIS_BELAJAR(K)
 * Alur tiap topik: ① Kartu materi → ② Cocokkan (ketuk gambar lalu kata, muncul garis) → ③ Dengar & pilih → ④ Mini kuis 5 soal
 */
(function () {
  "use strict";

  // ---------------------------------------------------------------- gambar (emoji / bentuk / warna / svg)
  const SHAPES = {
    circle: '<circle cx="50" cy="50" r="40"/>',
    triangle: '<polygon points="50,9 93,87 7,87"/>',
    square: '<rect x="14" y="14" width="72" height="72" rx="3"/>',
    rectangle: '<rect x="3" y="28" width="94" height="44" rx="3"/>'
  };
  const SVGS = {
    // rautan pensil: badan logam dengan lubang pensil dan pisau kecil
    sharpener: '<rect x="4" y="42" width="44" height="16" fill="#FFD166" stroke="#2B2D42" stroke-width="3"/><path d="M4 50 h44" stroke="#E9B949" stroke-width="2"/>' +
      '<path d="M48 42 L62 50 L48 58 Z" fill="#F4C49B" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/>' +
      '<rect x="56" y="30" width="38" height="40" rx="6" fill="#4CC9F0" stroke="#2B2D42" stroke-width="3"/><path d="M62 38 L88 38" stroke="#B0BEC5" stroke-width="5"/>' +
      '<path d="M70 74 q4 8 -2 14 M78 74 q6 6 2 14" stroke="#B5733F" stroke-width="3" fill="none" stroke-linecap="round"/>',
    // lem: botol lem putih bertutup oranye dengan tetesan
    glue: '<path d="M44 8 L56 8 L58 24 L42 24 Z" fill="#FF8A3D" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/><rect x="30" y="24" width="40" height="66" rx="9" fill="#fff" stroke="#2B2D42" stroke-width="3"/>' +
      '<rect x="34" y="44" width="32" height="22" rx="3" fill="#4CC9F0"/><text x="50" y="60" text-anchor="middle" font-size="13" font-weight="bold" font-family="Arial" fill="#fff">LEM</text>' +
      '<path d="M78 30 q4 8 0 12 q-4 -4 0 -12 Z" fill="#E3F2FD" stroke="#2B2D42" stroke-width="2"/>',
    // CPU: kotak tegak dengan tombol power
    cpu: '<rect x="30" y="6" width="40" height="88" rx="5" fill="#455A64" stroke="#2B2D42" stroke-width="3"/><rect x="37" y="15" width="26" height="6" rx="2" fill="#90A4AE"/><rect x="37" y="26" width="26" height="6" rx="2" fill="#90A4AE"/>' +
      '<circle cx="50" cy="70" r="8" fill="none" stroke="#7BD389" stroke-width="3"/><path d="M50 60 v9" stroke="#7BD389" stroke-width="3" stroke-linecap="round"/>',
    // canting batik: gagang bambu + wadah tembaga bercucuk
    canting: '<rect x="4" y="44" width="56" height="10" rx="5" fill="#C9A227" stroke="#2B2D42" stroke-width="3" transform="rotate(-20 32 49)"/>' +
      '<path d="M56 30 Q58 54 72 56 Q86 54 86 30 Z" fill="#D2691E" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/><path d="M80 52 L94 70" stroke="#2B2D42" stroke-width="4" stroke-linecap="round"/>' +
      '<circle cx="95" cy="74" r="3" fill="#5D4037"/>',
    // pepaya dibelah: daging oranye dengan biji hitam
    papaya: '<path d="M50 8 C76 8 88 40 84 66 C80 88 64 96 50 96 C36 96 20 88 16 66 C12 40 24 8 50 8 Z" fill="#7CB342" stroke="#2B2D42" stroke-width="3"/>' +
      '<path d="M50 16 C70 16 80 42 77 64 C74 82 62 88 50 88 C38 88 26 82 23 64 C20 42 30 16 50 16 Z" fill="#FF8A3D"/>' +
      [[46, 44], [54, 46], [48, 54], [56, 56], [50, 64], [44, 62], [54, 68], [48, 72]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="3" ry="3.6" fill="#2B2D42"/>`).join(""),
    eraser: '<g transform="rotate(-18 50 50)"><rect x="12" y="34" width="76" height="32" rx="7" fill="#F78FB3"/><path d="M52 34h29a7 7 0 0 1 7 7v18a7 7 0 0 1-7 7H52z" fill="#4CC9F0"/><rect x="12" y="34" width="76" height="32" rx="7" fill="none" stroke="#2B2D42" stroke-width="3"/></g>',
    table: '<rect x="6" y="30" width="88" height="11" rx="3" fill="#B5733F" stroke="#2B2D42" stroke-width="3"/><rect x="14" y="41" width="8" height="46" fill="#8B5A2B" stroke="#2B2D42" stroke-width="3"/><rect x="78" y="41" width="8" height="46" fill="#8B5A2B" stroke="#2B2D42" stroke-width="3"/>',
    duster: '<g transform="rotate(-28 50 50)"><rect x="46" y="48" width="8" height="48" rx="4" fill="#B5733F" stroke="#2B2D42" stroke-width="3"/>' +
      [[-42, "#5D4037"], [-26, "#212121"], [-10, "#C62828"], [6, "#6D4C41"], [22, "#F9A825"], [38, "#212121"], [-34, "#8D6E63"], [30, "#795548"], [0, "#3E2723"]]
        .map(([a, c]) => `<ellipse cx="50" cy="24" rx="8" ry="22" fill="${c}" stroke="#2B2D42" stroke-width="1.5" transform="rotate(${a} 50 50)"/>`).join("") +
      '<rect x="43" y="44" width="14" height="8" rx="3" fill="#2B2D42"/></g>',
    dustpan: '<rect x="45" y="8" width="10" height="52" rx="4" fill="#F78FB3" stroke="#2B2D42" stroke-width="3"/><path d="M12 88 L88 88 L78 56 L22 56 Z" fill="#4CC9F0" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/><path d="M22 56 L78 56" stroke="#2B2D42" stroke-width="5"/><circle cx="34" cy="78" r="3" fill="#8D6E63"/><circle cx="50" cy="74" r="2.5" fill="#8D6E63"/><circle cx="64" cy="80" r="3" fill="#8D6E63"/>',
    mop: '<path d="M60 58 L94 58 L89 95 L65 95 Z" fill="#4CC9F0" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/><path d="M58 58 L96 58" stroke="#2B2D42" stroke-width="5" stroke-linecap="round"/><path d="M62 58 Q77 40 92 58" fill="none" stroke="#2B2D42" stroke-width="2.5"/>' +
      '<path d="M14 6 L38 74" stroke="#B5733F" stroke-width="6" stroke-linecap="round"/><path d="M14 6 L38 74" stroke="#2B2D42" stroke-width="1"/><rect x="28" y="70" width="20" height="8" rx="3" fill="#2B2D42" transform="rotate(-20 38 74)"/>' +
      [22, 27, 32, 37, 42, 47, 52].map((x, k) => `<path d="M38 77 Q${x} ${88 + (k % 2) * 3} ${x - 2} 97" fill="none" stroke="#ECEFF1" stroke-width="5" stroke-linecap="round"/><path d="M38 77 Q${x} ${88 + (k % 2) * 3} ${x - 2} 97" fill="none" stroke="#90A4AE" stroke-width="1"/>`).join(""),
    rag: '<path d="M10 34 Q30 26 50 34 T90 34 L90 80 Q70 88 50 80 T10 80 Z" fill="#FFB74D" stroke="#2B2D42" stroke-width="3" stroke-linejoin="round"/>' +
      '<path d="M10 46 Q30 38 50 46 T90 46 M10 68 Q30 60 50 68 T90 68" fill="none" stroke="#E53935" stroke-width="4"/><path d="M50 34 L50 80" stroke="#2B2D42" stroke-width="1.5" stroke-dasharray="4 3"/>' +
      '<path d="M90 80 L94 88 M84 84 L86 92 M16 80 L14 88" stroke="#2B2D42" stroke-width="2" stroke-linecap="round"/>',
    egrang: '<g stroke="#2B2D42" stroke-width="2.5" stroke-linejoin="round"><rect x="22" y="4" width="10" height="92" rx="4" fill="#C9A227" transform="rotate(-4 27 50)"/><rect x="68" y="4" width="10" height="92" rx="4" fill="#C9A227" transform="rotate(4 73 50)"/>' +
      '<path d="M22 30h10M22 56h10M68 30h10M68 56h10" stroke-width="2"/><path d="M34 62 L46 62 L46 69 L34 69 Z" fill="#8B5A2B"/><path d="M66 62 L54 62 L54 69 L66 69 Z" fill="#8B5A2B"/><path d="M36 61 q4 -6 9 0 M55 61 q4 -6 9 0" fill="#E76F51" stroke-width="1.5"/></g>',
    bekel: '<circle cx="66" cy="26" r="14" fill="#E53935" stroke="#2B2D42" stroke-width="3"/><path d="M58 18 Q64 14 70 18" stroke="#fff" stroke-width="3" fill="none"/>' +
      [[22, 70], [38, 82], [52, 66], [70, 80], [30, 54], [84, 64]].map(([x, y]) => `<g transform="translate(${x} ${y})" stroke="#2B2D42" stroke-width="2"><path d="M-7 0h14M0 -7v14M-5 -5l10 10M5 -5l-10 10" stroke="#9E9E9E" stroke-width="3"/><circle r="2.5" fill="#616161"/></g>`).join(""),
    congklak: '<rect x="4" y="30" width="92" height="40" rx="20" fill="#A1683A" stroke="#2B2D42" stroke-width="3"/><ellipse cx="17" cy="50" rx="8" ry="12" fill="#5D3A1A"/><ellipse cx="83" cy="50" rx="8" ry="12" fill="#5D3A1A"/>' +
      [0, 1, 2, 3, 4, 5, 6].map(k => `<circle cx="${30 + k * 6.6}" cy="42" r="2.8" fill="#5D3A1A"/><circle cx="${30 + k * 6.6}" cy="58" r="2.8" fill="#5D3A1A"/>`).join("") +
      '<circle cx="15" cy="47" r="2" fill="#FFF3E0"/><circle cx="19" cy="53" r="2" fill="#FFF3E0"/><circle cx="85" cy="48" r="2" fill="#FFF3E0"/>',
    kelereng: [[30, 40, "#4CC9F0"], [62, 34, "#7BD389"], [46, 66, "#F78FB3"], [76, 68, "#FFD166"]].map(([x, y, c]) =>
      `<circle cx="${x}" cy="${y}" r="14" fill="${c}" stroke="#2B2D42" stroke-width="2.5"/><path d="M${x - 9} ${y + 2} Q${x} ${y - 10} ${x + 9} ${y + 3}" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/><circle cx="${x - 5}" cy="${y - 6}" r="3" fill="#fff" opacity=".9"/>`).join("") +
      '<ellipse cx="50" cy="94" rx="40" ry="3" fill="#2B2D42" opacity=".15"/>',
    boi: '<g stroke="#2B2D42" stroke-width="2.5">' + [0, 1, 2, 3, 4].map(k => `<rect x="${30 + (k % 2) * 3}" y="${82 - k * 11}" width="${40 - k * 3}" height="9" rx="2" fill="${["#C1440E", "#D2691E", "#B5501E", "#E07B39", "#A0522D"][k]}" transform="rotate(${k % 2 ? 4 : -3} 50 ${86 - k * 11})"/>`).join("") +
      '</g><circle cx="82" cy="28" r="12" fill="#4CC9F0" stroke="#2B2D42" stroke-width="2.5"/><path d="M72 24 Q82 32 92 24" stroke="#fff" stroke-width="2.5" fill="none"/>',
    lompattali: '<path d="M14 30 Q50 100 86 30" fill="none" stroke="#E53935" stroke-width="4"/><path d="M14 30 Q50 100 86 30" fill="none" stroke="#FFD166" stroke-width="2" stroke-dasharray="4 5"/>' +
      '<rect x="8" y="14" width="10" height="20" rx="4" fill="#4CC9F0" stroke="#2B2D42" stroke-width="2.5"/><rect x="82" y="14" width="10" height="20" rx="4" fill="#4CC9F0" stroke="#2B2D42" stroke-width="2.5"/>' +
      '<path d="M44 42 l-6 -8 M56 42 l6 -8 M50 28 v14 M50 42 l-5 10 M50 42 l5 10" stroke="#2B2D42" stroke-width="3" stroke-linecap="round"/><circle cx="50" cy="22" r="6" fill="#F4C49B" stroke="#2B2D42" stroke-width="2"/>',
    board: '<rect x="5" y="12" width="90" height="62" rx="4" fill="#8B5A2B" stroke="#2B2D42" stroke-width="3"/><rect x="11" y="18" width="78" height="50" fill="#2E7D4F"/><path d="M20 32h32M20 44h48M20 56h22" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/><path d="M30 74l-6 16M70 74l6 16" stroke="#2B2D42" stroke-width="4" stroke-linecap="round"/>'
  };
  function vis(o) {
    if (!o) return "";
    if (o.shape) return `<svg class="vis" viewBox="0 0 100 100" aria-hidden="true"><g fill="#4CC9F0" stroke="#2B2D42" stroke-width="4" stroke-linejoin="round">${SHAPES[o.shape] || ""}</g></svg>`;
    if (o.svg) return `<svg class="vis" viewBox="0 0 100 100" aria-hidden="true">${SVGS[o.svg] || ""}</svg>`;
    if (o.color) return `<span class="vis swatch" style="background:${o.color}"></span>`;
    if (o.body && window.BODY_SVG) return `<span class="vis bodyvis">${window.BODY_SVG(o.body)}</span>`; // gambar tubuh + panah (js/tubuh.js)
    if (o.pic || o.img) {
      const e = o.pic || o.img, n = (e.match(/\p{Extended_Pictographic}/gu) || []).length;
      const em = `<span class="vis emo${n > 1 ? " multi" : ""}${n > 5 ? " many" : ""}">${e}</span>`; // > 5 gambar: 5 per baris
      // ukuran: gambar yang sama ditampilkan besar / kecil di kotak yang sama
      return o.size ? `<span class="vis sizebox sz-${o.size}">${em}</span>` : em;
    }
    return "";
  }
  const hasVis = o => o && (o.shape || o.svg || o.color || o.body || o.pic || o.img);
  // kalimat campuran: bagian dalam tanda kutip dibacakan dengan suara bahasa materi (mis. Inggris)
  function mixedParts(text, lang) {
    return String(text).split(/"([^"]+)"/).map((t, i) => ({ text: t, lang: i % 2 ? lang : "id" })).filter(p => p.text.trim());
  }

  window.KUIS_BELAJAR = function (K) {
    const { view, on, esc, shake, beep, confetti, topbar, S, saveProg, prog, store, ONLINE, enqueue, sendLive, speak, stopSpeak, shuffle } = K;
    let L = null, subj = null, goBack = null, onResize = null, LANG = "en"; // LANG = bahasa kata utama di kartu ("en" atau "id")
    const STEPS = [
      { id: "cards", ic: "📖", name: "Kartu materi", desc: "Ketuk kartu untuk mendengar" },
      { id: "match", ic: "🔗", name: "Cocokkan", desc: "Ketuk gambar, lalu ketuk katanya" },
      { id: "listen", ic: "👂", name: "Dengar & pilih", desc: "Dengarkan, lalu ketuk gambarnya" },
      { id: "order", ic: "🔢", name: "Urutkan langkah", desc: "Seret kartu sampai urutannya benar" },
      { id: "quiz", ic: "⭐", name: "Mini kuis", desc: "5 soal, kumpulkan bintang!" }
    ];
    // langkah tiap topik bisa diatur lewat "steps" di file materi; bawaan: kartu, cocokkan, dengar, kuis
    const stepsOf = t => STEPS.filter(s => (t.steps || ["cards", "match", "listen", "quiz"]).includes(s.id)
      && !((s.id === "match" || s.id === "listen") && words(t).length < 4)); // tanpa kata bergambar → langkah ini disembunyikan
    const RUN = () => ({ cards, match, listen, quiz, order });
    const pkey = t => `${subj.key}#learn-${t.id}`;
    const words = t => t.cards.filter(c => c.type !== "rule" && c.en);
    const starsOf = pct => pct >= 90 ? 3 : pct >= 70 ? 2 : pct >= 40 ? 1 : 0;
    const stepKey = t => S.user.username + "|" + subj.key + "|" + t.id;
    const doneSteps = t => (store.get("learnSteps", {})[stepKey(t)] || []);
    function markDone(t, step) {
      const all = store.get("learnSteps", {}), k = stepKey(t), l = all[k] || [];
      if (!l.includes(step)) l.push(step);
      all[k] = l; store.set("learnSteps", all);
    }
    function clean() { stopSpeak(); if (onResize) { window.removeEventListener("resize", onResize); onResize = null; } }
    const sayWord = c => speak([{ text: c.en, lang: LANG }]);
    const sayCard = c => speak(LANG === "en" ? [{ text: c.en, lang: "en" }, { text: c.id, lang: "id" }] : [{ text: c.en, lang: "id" }, { text: c.id, lang: "id" }]);

    async function open(d, back) {
      subj = d; goBack = back;
      const want = `data/kelas${S.user.grade}/${d.lessons}.json`;
      if (!L || L._src !== want) {
        view(`${topbar("📖 Belajar Dulu")}<p class="note">Memuat materi…</p>`, "wide"); on("#back", goBack);
        try {
          const r = await fetch(want, { cache: "no-cache" });
          if (!r.ok) throw new Error(want);
          L = await r.json(); L._src = want;
        } catch (e) { view(`${topbar("📖 Belajar Dulu")}<p class="note">Materi belum tersedia (${esc(want)}).</p>`, "wide"); on("#back", goBack); return; }
      }
      LANG = L.lang || "en";
      list();
    }

    // ---------------------------------------------------------------- daftar topik
    function list() {
      clean();
      const u = S.user;
      view(`${topbar(`📖 ${esc(subj.subject)}`)}
        <h1 class="title">Belajar dulu, yuk!</h1>
        <p class="note" style="margin:-6px 0 14px;font-size:17px">${esc(L.note || "")}</p>
        <div class="ltopics">${L.topics.map((t, i) => {
          const p = prog(u, pkey(t), 1), st = p ? starsOf(p.best) : 0, steps = doneSteps(t).length;
          return `<button class="ltopic press" data-t="${i}" style="--tc:${t.color || "var(--c2)"}">
            <span class="li">${esc(t.icon)}</span>
            <span class="lt"><b>${esc(t.title)}</b><small>${esc(t.sub || "")}</small></span>
            <span class="ls"><span>${[1, 2, 3].map(n => `<i class="${n <= st ? "" : "off"}">⭐</i>`).join("")}</span><small>${steps}/${stepsOf(t).length} langkah</small></span></button>`;
        }).join("")}</div>`, "wide");
      on("#back", goBack);
      on("[data-t]", e => topic(L.topics[+e.currentTarget.dataset.t]));
    }

    // ---------------------------------------------------------------- halaman topik
    function topic(t) {
      clean();
      const u = S.user, done = doneSteps(t), p = prog(u, pkey(t), 1);
      const next = (stepsOf(t).find(s => !done.includes(s.id)) || {}).id;
      view(`${topbar(`📖 ${esc(subj.subject)}`)}
        <div class="lhead" style="--tc:${t.color || "var(--c2)"}"><span>${esc(t.icon)}</span><div><h1 class="title">${esc(t.title)}</h1><small>${esc(t.sub || "")}</small></div></div>
        <div class="lsteps">${stepsOf(t).map((s, i) => `<button class="lstep press ${s.id === next ? "sugg" : ""}" data-step="${s.id}">
          <span class="lnum">${done.includes(s.id) ? "✅" : i + 1}</span><span class="lic">${s.ic}</span>
          <span class="lt"><b>${s.name}</b><small>${s.id === "quiz" && p ? `🏆 terbaik ${p.best} · ${"⭐".repeat(starsOf(p.best)) || "coba lagi"}` : s.id === "cards" ? `${t.cards.length} kartu · ${s.desc.toLowerCase()}` : s.desc}</small></span></button>`).join("")}</div>`, "wide");
      on("#back", list);
      on("[data-step]", e => RUN()[e.currentTarget.dataset.step](t));
    }

    function doneScreen(t, step, icon, msg, sub) {
      markDone(t, step);
      const st = stepsOf(t), i = st.findIndex(s => s.id === step), nx = st[i + 1];
      view(`<div class="result">
        <div style="font-size:84px">${icon}</div><div class="big">${msg}</div>
        ${sub ? `<div class="score">${sub}</div>` : ""}
        <div class="spacer"></div>
        ${nx ? `<button class="btn green press" id="nx">${nx.ic} Lanjut: ${nx.name}</button>` : ""}
        <button class="btn blue press" id="again">🔁 Ulangi</button>
        <button class="btn white press" id="tp">← ${esc(t.title)}</button></div>`, "wide");
      confetti(); beep(true);
      if (nx) on("#nx", () => RUN()[nx.id](t));
      on("#again", () => RUN()[step](t));
      on("#tp", () => topic(t));
    }

    // ---------------------------------------------------------------- ① kartu materi
    function cards(t) {
      clean();
      let i = 0;
      const render = () => {
        const c = t.cards[i], last = i === t.cards.length - 1;
        let body;
        if (c.type === "rule") {
          body = `<div class="lcard rule"><h2>${esc(c.title)}</h2>
            <div class="lrows">${c.rows.map((r, k) => `<button class="lrow press" data-row="${k}">
              <span class="rv">${hasVis(r) ? vis(r) : ""}</span>
              <span class="ra">${esc(r.a)}</span><span class="rb">${esc(r.b)} <i>🔊</i></span>${r.c ? `<span class="rc">${esc(r.c)}</span>` : ""}</button>`).join("")}</div>
            ${c.tip ? `<div class="ltip">💡 ${esc(c.tip)}</div>` : ""}</div>`;
        } else {
          body = `<button class="lcard word press" id="card">
            ${c.group ? `<span class="lgroup">${esc(c.group)}</span>` : ""}
            <div class="lbig">${vis(c)}</div>
            <div class="len">${esc(c.en)} <i>🔊</i></div>
            <div class="lid">${esc(c.id)}</div>
            ${c.note ? `<div class="lnote">${esc(c.note)}</div>` : ""}</button>
            ${c.ex ? `<button class="lex press" id="ex">💬 ${esc(c.ex)} <i>🔊</i></button>` : ""}`;
        }
        view(`${topbar(`${esc(t.icon)} ${esc(t.title)}`)}
          <div class="ldots">${t.cards.map((_, k) => `<i class="${k === i ? "on" : k < i ? "seen" : ""}"></i>`).join("")}</div>
          ${body}
          <div class="lnav"><button class="btn white press" id="prev" ${i ? "" : "disabled"}>◀</button>
          <button class="btn ${last ? "green" : "blue"} press" id="next">${last ? "Selesai ✅" : "Lanjut ▶"}</button></div>`, "wide");
        on("#back", () => topic(t));
        on("#prev", () => { if (i) { i--; render(); } });
        on("#next", () => { if (last) return doneScreen(t, "cards", "📖", "Kartu selesai!", stepsOf(t)[1] ? `Sekarang: ${stepsOf(t)[1].ic} ${stepsOf(t)[1].name}, yuk!` : "Hebat!"); i++; render(); });
        on("#card", () => sayCard(c));
        on("#ex", () => speak([{ text: c.ex, lang: LANG }]));
        on("[data-row]", e => speak([{ text: c.rows[+e.currentTarget.dataset.row].b, lang: LANG }]));
        // bacakan otomatis setiap kartu
        if (c.type === "rule") speak(c.say || [{ text: c.title, lang: "id" }]);
        else sayCard(c);
      };
      render();
    }

    // ---------------------------------------------------------------- ② cocokkan (ketuk gambar ↔ kata, lalu muncul garis)
    const LINE_COLORS = ["#FF8A5B", "#4CC9F0", "#7BD389", "#B388EB", "#F78FB3"];
    function match(t) {
      clean();
      // kata kembar (mis. big/small) diselang-seling supaya tiap ronde berisi keduanya
      const groups = {}; shuffle(words(t)).forEach(c => (groups[c.en] = groups[c.en] || []).push(c));
      const mixed = []; const gl = Object.values(groups);
      for (let n = 0; gl.some(g => g.length); n++) { const g = gl[n % gl.length]; if (g.length) mixed.push(g.shift()); }
      const pool = mixed.slice(0, 8);
      const rounds = []; for (let k = 0; k < pool.length; k += 4) rounds.push(pool.slice(k, k + 4));
      if (rounds.length > 1 && rounds[rounds.length - 1].length < 3) { const tail = rounds.pop(); rounds[rounds.length - 1].push(...tail); }
      let r = 0, mistakes = 0;
      const play = () => {
        const items = rounds[r], right = shuffle(items.map((_, k) => k));
        const pairs = []; let sel = null;
        view(`${topbar(`🔗 Cocokkan · ${r + 1}/${rounds.length}`)}
          <p class="lhint">Ketuk <b>gambar</b>, lalu ketuk <b>katanya</b>. Ketuk kata untuk mendengar suaranya 🔊</p>
          <div class="lmatch" id="mbox"><svg class="mlines" id="mlines"></svg>
            <div class="mcol">${items.map((c, k) => `<button class="mitem mpic press" data-side="L" data-k="${k}">${vis(c)}</button>`).join("")}</div>
            <div></div>
            <div class="mcol">${right.map(k => `<button class="mitem mword press" data-side="R" data-k="${k}">${esc(items[k].en)}</button>`).join("")}</div>
          </div>`, "wide");
        on("#back", () => topic(t));
        const box = document.getElementById("mbox"), svg = document.getElementById("mlines");
        const el = (side, k) => box.querySelector(`[data-side="${side}"][data-k="${k}"]`);
        const draw = () => {
          const b = box.getBoundingClientRect();
          svg.setAttribute("viewBox", `0 0 ${b.width} ${b.height}`);
          svg.innerHTML = pairs.map((p, n) => {
            const a = el("L", p.l).getBoundingClientRect(), c = el("R", p.r).getBoundingClientRect();
            const x1 = a.right - b.left, y1 = a.top + a.height / 2 - b.top, x2 = c.left - b.left, y2 = c.top + c.height / 2 - b.top;
            const col = LINE_COLORS[n % LINE_COLORS.length];
            return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="7" stroke-linecap="round"/><circle cx="${x1}" cy="${y1}" r="8" fill="${col}"/><circle cx="${x2}" cy="${y2}" r="8" fill="${col}"/>`;
          }).join("");
        };
        onResize = draw; window.addEventListener("resize", onResize);
        box.querySelectorAll(".mitem").forEach(b => b.addEventListener("click", () => {
          const side = b.dataset.side, k = +b.dataset.k;
          if (b.classList.contains("done")) return;
          if (side === "R") sayWord(items[k]);
          if (!sel || sel.side === side) {
            box.querySelectorAll(".mitem.sel").forEach(x => x.classList.remove("sel"));
            sel = { side, k }; b.classList.add("sel"); return;
          }
          const other = el(sel.side, sel.k);
          // cocok jika katanya sama (boleh ada kata kembar, mis. "big" untuk gajah dan bola besar)
          if (items[sel.k].en === items[k].en) {
            pairs.push(side === "L" ? { l: k, r: sel.k } : { l: sel.k, r: k }); other.classList.remove("sel"); other.classList.add("done"); b.classList.add("done");
            const col = LINE_COLORS[(pairs.length - 1) % LINE_COLORS.length];
            other.style.setProperty("--mc", col); b.style.setProperty("--mc", col);
            draw(); beep(true); if (side === "L") sayWord(items[k]);
            if (pairs.length === items.length) setTimeout(() => { if (++r < rounds.length) play(); else doneScreen(t, "match", "🔗", "Semua cocok!", mistakes ? `Salah ${mistakes} kali — tidak apa-apa, terus berlatih!` : "Tanpa salah sama sekali! 🌟"); }, 1100);
          } else {
            mistakes++; beep(false); shake(b); shake(other);
            other.classList.remove("sel");
          }
          sel = null;
        }));
      };
      play();
    }

    // ---------------------------------------------------------------- ③ dengar & pilih gambar
    function listen(t) {
      clean();
      const all = words(t), order = shuffle(all).slice(0, Math.min(6, all.length));
      let i = 0, firstOk = 0;
      const play = () => {
        const target = order[i];
        const opts = shuffle([target, ...shuffle(all.filter(c => c !== target && c.en !== target.en)).slice(0, 3)]);
        let tries = 0, locked = false;
        view(`${topbar(`👂 Dengar & pilih · ${i + 1}/${order.length}`)}
          <button class="lsay press" id="say"><span>🔊</span><b>Dengarkan</b></button>
          <div class="lpick">${opts.map((c, k) => `<button class="lpo press" data-k="${k}">${vis(c)}<small></small></button>`).join("")}</div>`, "wide");
        on("#back", () => topic(t));
        const say = () => sayWord(target);
        on("#say", say); say();
        on("[data-k]", e => {
          if (locked) return;
          const b = e.currentTarget, c = opts[+b.dataset.k];
          tries++;
          if (c === target) {
            locked = true; if (tries === 1) firstOk++;
            b.classList.add("ok"); b.querySelector("small").textContent = c.en; beep(true);
            sayCard(c);
            setTimeout(() => { if (++i < order.length) play(); else doneScreen(t, "listen", "👂", "Telingamu hebat!", `${firstOk} dari ${order.length} benar pada percobaan pertama`); }, 1600);
          } else {
            b.classList.add("bad"); b.querySelector("small").textContent = c.en; beep(false); shake(b);
            setTimeout(say, 500);
          }
        });
      };
      play();
    }

    // ---------------------------------------------------------------- 🔢 urutkan langkah (algoritma)
    // t.orders = [{ title, icon, steps: [{ pic, t }] }] — langkah ditulis berurutan, ditampilkan acak.
    // Anak menggeser (seret) baris kartu naik/turun sampai urutannya benar, lalu menekan "Cek urutan".
    function order(t) {
      clean();
      const list = shuffle(t.orders || []);
      let r = 0, mistakes = 0;
      const play = () => {
        const o = list[r], n = o.steps.length;
        let idx; do { idx = shuffle(o.steps.map((_, k) => k)); } while (n > 1 && idx.every((k, i) => k === i));
        view(`${topbar(`🔢 Urutkan · ${r + 1}/${list.length}`)}
          <div class="lsay" style="cursor:default"><span>${esc(o.icon || "🔢")}</span><b>${esc(o.title)}</b></div>
          <p class="lhint">Seret kartu ke <b>atas</b> atau <b>bawah</b> sampai urutannya benar, lalu tekan <b>Cek</b>.</p>
          <div class="orows"><div class="onums">${o.steps.map((_, k) => `<b>${k + 1}</b>`).join("")}</div>
            <div class="olist">${idx.map(k => `<div class="orow" data-o="${k}"><span class="ograb">☰</span>${vis({ pic: o.steps[k].pic })}<span class="ot">${esc(o.steps[k].t)}</span></div>`).join("")}</div></div>
          <button class="btn big press" id="ocheck">✅ Cek urutan</button>`, "wide");
        on("#back", () => topic(t));
        speak([{ text: o.title, lang: "id" }]);
        const box = document.querySelector(".olist");
        const rows = () => [...box.children];
        const clearMarks = () => rows().forEach(x => x.classList.remove("ok", "bad", "shake"));
        // seret dengan jari/mouse (pointer events) — baris lain pindah otomatis
        box.querySelectorAll(".orow").forEach(el => {
          el.addEventListener("pointerdown", e => {
            if (box.classList.contains("solved")) return;
            e.preventDefault(); clearMarks();
            const grab = e.clientY - el.getBoundingClientRect().top;
            el.classList.add("drag");
            // posisi dihitung dari tata letak (offsetTop), bukan dari posisi animasi, supaya seret cepat tetap tepat
            const move = ev => {
              const y = ev.clientY - box.getBoundingClientRect().top, others = rows().filter(x => x !== el);
              const after = others.find(x => y < x.offsetTop + x.offsetHeight / 2);
              if ((after || null) !== el.nextElementSibling) {
                const before = new Map(others.map(x => [x, x.offsetTop]));
                box.insertBefore(el, after || null);
                others.forEach(x => { const d = before.get(x) - x.offsetTop; if (d) { x.style.transition = "none"; x.style.transform = `translateY(${d}px)`; requestAnimationFrame(() => requestAnimationFrame(() => { x.style.transition = ""; x.style.transform = ""; })); } });
              }
              el.style.transform = `translateY(${y - grab - el.offsetTop}px)`;
            };
            const up = () => {
              el.classList.remove("drag"); el.style.transform = "";
              window.removeEventListener("pointermove", move); window.removeEventListener("pointerup", up); window.removeEventListener("pointercancel", up);
              speak([{ text: o.steps[+el.dataset.o].t, lang: "id" }]);
            };
            // dipasang di window: kartu yang dipindah di DOM kehilangan pointer capture, jadi jangan bergantung padanya
            window.addEventListener("pointermove", move); window.addEventListener("pointerup", up); window.addEventListener("pointercancel", up);
          });
        });
        on("#ocheck", () => {
          if (box.classList.contains("solved")) return;
          let good = 0;
          rows().forEach((x, i) => { const ok = +x.dataset.o === i; x.classList.add(ok ? "ok" : "bad"); if (ok) good++; else shake(x); });
          if (good === n) {
            box.classList.add("solved"); beep(true); confetti && confetti();
            speak([{ text: "Hebat! " + o.steps.map(s => s.t).join(", "), lang: "id" }]);
            setTimeout(() => { if (++r < list.length) play(); else doneScreen(t, "order", "🔢", "Urutannya benar semua!", mistakes ? `Perlu ${mistakes} kali coba lagi — tidak apa-apa!` : "Langsung benar! Kamu paham algoritma 🌟"); }, 2200);
          } else {
            mistakes++; beep(false);
            speak([{ text: `${good} langkah sudah benar. Geser yang merah, ya.`, lang: "id" }]);
          }
        });
      };
      if (!list.length) return topic(t);
      play();
    }

    // ---------------------------------------------------------------- ④ mini kuis
    function buildQuiz(t) {
      const N = 5, hand = shuffle(t.quiz || []).slice(0, Math.min(N, t.quizMix != null ? t.quizMix : 3));
      const ws = words(t), auto = [];
      shuffle(ws).forEach((c, k) => {
        if (hand.length + auto.length >= N) return;
        const others = shuffle(ws.filter(x => x !== c && x.en !== c.en)).slice(0, 3);
        if (others.length < 3) return;
        if (k % 2 === 0) auto.push({ q: "Dengarkan, lalu pilih gambarnya!", sayEn: c.en, choices: [c, ...others], answer: 0, explain: `${c.en} = ${c.id}.` });
        else auto.push({ q: LANG === "en" ? "Bahasa Inggris dari gambar ini adalah …" : L.langName ? `Bahasa ${L.langName} dari gambar ini adalah …` : "Nama gambar ini adalah …", vis: c, choices: [c.en, ...others.map(x => x.en)], answer: 0, explain: `${c.en} = ${c.id}.` });
      });
      return shuffle(hand.concat(auto)).map(q => {
        const idx = shuffle(q.choices.map((_, k) => k));
        return Object.assign({}, q, { choices: idx.map(k => q.choices[k]), answer: idx.indexOf(q.answer) });
      });
    }
    function quiz(t) {
      clean();
      const qs = buildQuiz(t);
      S.quiz = { learn: true, levelName: `📖 ${t.title}`, qs, i: 0, answers: [], start: Date.now() };
      sendLive("bermain");
      const z = S.quiz;
      const ask = () => {
        const q = z.qs[z.i], picChoices = typeof q.choices[0] === "object";
        const qvis = q.vis ? vis(q.vis) : q.img ? vis({ pic: q.img }) : "";
        view(`${topbar(`⭐ Mini kuis · ${z.i + 1}/${z.qs.length}`)}
          <div class="bar"><i style="width:${(z.i / z.qs.length) * 100}%"></i></div>
          <div class="qcard lq"><button class="speak" id="spk" aria-label="Bacakan">🔊</button>
            <div class="lqq">${esc(q.q)}</div>${qvis ? `<div class="lqv">${qvis}</div>` : ""}</div>
          ${picChoices
            ? `<div class="lpick">${q.choices.map((c, k) => `<button class="lpo press" data-a="${k}">${vis(c)}<small></small></button>`).join("")}</div>`
            : `<div class="opts">${q.choices.map((c, k) => `<button class="opt o${k} press ${String(c).length > 14 ? "long" : ""}" data-a="${k}">${esc(c)}</button>`).join("")}</div>`}
          <div id="fb"></div>`, "wide");
        on("#back", () => topic(t));
        const readQ = () => {
          const parts = mixedParts(q.q, LANG);
          if (q.sayEn) parts.push({ text: q.sayEn, lang: LANG });
          return parts;
        };
        on("#spk", e => speak(readQ().concat(picChoices ? [] : q.choices.map(c => ({ text: c, lang: q.choiceLang || LANG }))), e.currentTarget));
        speak(readQ());
        on("[data-a]", e => {
          if (z.answers[z.i]) return;
          const k = +e.currentTarget.dataset.a, ok = k === q.answer;
          z.answers[z.i] = { ok };
          app().querySelectorAll("[data-a]").forEach(b => {
            const n = +b.dataset.a;
            if (n === q.answer) b.classList.add("ok");
            else if (n === k) b.classList.add("bad");
            else b.classList.add("dim");
            if (picChoices && (n === q.answer || n === k)) b.querySelector("small").textContent = q.choices[n].en || q.choices[n].t || q.choices[n].shape || "";
          });
          beep(ok);
          if (picChoices || ok) { const c = q.choices[q.answer]; const say = typeof c === "object" ? c.en || c.t : c; if (say) speak([{ text: say, lang: q.choiceLang || LANG }]); }
          document.getElementById("fb").innerHTML = `<div class="fb ${ok ? "good" : "bad"}"><b>${ok ? "✅ Benar!" : "❌ Belum tepat"}</b> ${esc(q.explain || "")}</div>
            <button class="btn green press" id="nx">${z.i + 1 < z.qs.length ? "Lanjut ▶" : "Lihat hasil 🏆"}</button>`;
          on("#nx", () => { z.i++; if (z.i < z.qs.length) { sendLive("bermain"); ask(); } else result(); });
          document.getElementById("nx").scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
      };
      const result = () => {
        const u = S.user, right = z.answers.filter(a => a && a.ok).length, pct = Math.round((right / z.qs.length) * 100);
        saveProg(u, pkey(t), 1, pct); markDone(t, "quiz");
        const record = { timestamp: new Date().toISOString(), username: u.username, name: u.name, grade: u.grade, subject: subj.subject, subjectKey: subj.key,
          level: z.levelName, score: right, total: z.qs.length, percent: pct, durationSec: Math.round((Date.now() - z.start) / 1000), bestCombo: 0,
          wrong: z.qs.map((q, n) => z.answers[n] && z.answers[n].ok ? null : { id: "belajar-" + t.id, bab: t.title, q: q.q }).filter(Boolean) };
        const hist = store.get("history", []); hist.push(record); store.set("history", hist.slice(-500));
        if (ONLINE) {
          enqueue({ action: "saveResult", payload: { username: u.username, hash: u.hash, data: record } });
          enqueue({ action: "saveProgress", payload: { username: u.username, hash: u.hash, progress: u.progress } });
          sendLive("selesai", { correct: right, index: z.qs.length });
        }
        const st = starsOf(pct);
        view(`<div class="result">
          <div style="font-size:72px">${esc(t.icon)}</div>
          <div class="bigstars">${[1, 2, 3].map(n => `<span class="${n <= st ? "" : "off"}">⭐</span>`).join("")}</div>
          <div class="big">${pct >= 90 ? `Pintar sekali, ${esc(u.name)}!` : pct >= 70 ? "Hebat!" : "Ayo coba lagi, pasti bisa!"}</div>
          <div class="score"><b>${right}</b> dari ${z.qs.length} benar</div>
          <div class="spacer"></div>
          <button class="btn green press" id="again">🔁 Kuis lagi</button>
          <button class="btn blue press" id="cards">📖 Lihat kartu lagi</button>
          <button class="btn white press" id="list">📚 Pilih topik lain</button></div>`, "wide");
        if (st >= 2) confetti();
        on("#again", () => quiz(t)); on("#cards", () => cards(t)); on("#list", list);
      };
      ask();
    }
    const app = () => document.getElementById("app");

    return { open, stop: clean };
  };
})();
