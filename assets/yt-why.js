/* Dec 22 2026: Mark's "how it all fits together" analysis, shared by the Data Center (/data) and the phone sheet (/stats).
   It follows a video through the steps YouTube puts it through: shown > clicked > opener > kept watching > subscribed, and says which step is the weak one.
   The big rule it works by: home page viewers leave far sooner than suggested viewers on every video, so two videos are only compared like for like.
   Needs yt-more.js. Reads v.src, v.curve, v.at30, v.subs, v.a_views (mth-yt-stats) and by_source, reach (mth-lab feed_mine). */
window.MTHWhy = (() => {
  const X = window.MTHMore, { esc, n0, mmss } = X, sum = (a) => a.reduce((x, y) => x + y, 0), DAY = 864e5;
  const mid = (a) => { a = a.filter((x) => x != null).sort((x, y) => x - y); const h = a.length >> 1; return !a.length ? null : a.length % 2 ? a[h] : (a[h - 1] + a[h]) / 2; };
  const sh = (n) => n >= 1e6 ? (n / 1e6).toFixed(1) + "M" : n >= 1e4 ? Math.round(n / 1e3) + "K" : n0(n), mins = (m) => mmss(Math.round(m * 60));
  const HOME = "#3EA6FF", SUG = "#C58AF9", OTH = "#8A8A8A", LINES = ["#3EA6FF", "#F2A65A", "#4CC38A", "#C58AF9", "#F27A9B", "#8FD3E8"];
  const css = document.createElement("style");
  css.textContent = `.why .steps{display:grid;gap:0;margin-top:12px}.why .st{display:grid;grid-template-columns:22px 1fr auto;gap:12px;padding:12px 0;border-top:1px solid var(--line);align-items:start}.why .st>i{width:14px;height:14px;border-radius:50%;margin-top:5px;background:#777}.why .st.up>i{background:var(--good)}.why .st.dn>i{background:var(--low)}.why .st b{font-weight:600}.why .st small{display:block;color:var(--dim);font-size:.88em;line-height:1.4;margin-top:2px}.why .st>b{white-space:nowrap;font-size:1.1em}
  .why .verdict{background:rgba(0,0,0,.24);border-radius:12px;padding:14px 16px;margin-top:14px;line-height:1.45}
  .why .sb{padding:14px 0;border-top:1px solid var(--line)}.why .sb:first-child{border-top:0}.why .sb .bar{display:flex;gap:2px;height:20px;margin:9px 0 8px}.why .sb .bar i{border-radius:3px;min-width:2px}.why .sb .nums{display:flex;gap:8px 26px;flex-wrap:wrap;font-size:.94em;color:#C8C8C8}.why .sb .nums b{color:var(--ink);font-weight:600}.why .sb .nums i{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:7px}
  .why .step3{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:18px}.why .step3 div{border-left:3px solid var(--line);padding-left:16px}.why .step3 b{display:block;font-size:1.1em;font-weight:600}.why .step3 span{display:block;color:#C8C8C8;margin-top:4px;line-height:1.42}@media(max-width:1000px){.why .step3{grid-template-columns:minmax(0,1fr)}}`;
  document.head.append(css);

  const cut = (t, n) => { t = String(t).trim(); return esc(t.length > n ? t.slice(0, n).replace(/\W*\w*$/, "") + "…" : t); }, pac = (t) => new Date(t).toLocaleDateString("en-CA", { timeZone: "America/Los_Angeles" });   // YouTube's days run on Pacific time

  /* ---- pulling one video's pieces together ---- */
  function prep(M, reach) {
    const R = new Map(); for (const [id, d, n, c] of reach || []) { if (!R.has(id)) R.set(id, []); R.get(id).push([d, n, c]); }
    for (const v of M) {
      const r = v.rd = (R.get(v.id) || []).sort((a, b) => a[0] < b[0] ? -1 : 1), rate = (a) => { const n = sum(a.map((x) => x[1])); return n ? sum(a.map((x) => x[1] * x[2])) / n * 100 : null; };
      v.shown = sum(r.map((x) => x[1])); let left = 5000; const first = []; for (const [d, n, c] of r) { if (left <= 0) break; first.push([d, Math.min(n, left), c]); left -= n; }
      v.early = v.shown >= 1000 ? rate(first) : null; v.now3 = v.shown >= 20000 ? rate(r.slice(-3)) : null; v.lastShown = r.length ? r[r.length - 1][1] : null;
      const S = v.by_source || [], g = (k) => { const x = S.find((y) => y[0] === k); return x ? { v: x[1], m: x[1] ? x[2] / x[1] : null } : { v: 0, m: null }; }, all = sum(S.map((x) => x[1]));
      v.home = g("SUBSCRIBER"); v.sug = g("RELATED_VIDEO"); v.srcAll = all; v.homeShare = all >= 100 ? v.home.v / all : null;
      const by = new Map(); for (const [d, , n] of v.src || []) { const q = Math.round((Date.parse(d) - Date.parse(pac(v.at))) / DAY); by.set(Math.max(0, q), (by.get(Math.max(0, q)) || 0) + n); }
      let c = 0; const last = Math.max(-1, ...by.keys()); v.age = []; for (let q = 0; q <= last; q++) { c += by.get(q) || 0; v.age.push(c); }
    }
    // the 30-second number, adjusted for how many came from the home page (a straight line through his own videos)
    // taken from the graph itself, so it covers the same days as the view sources
    for (const v of M) { if (!v.curve || v.dur < 60) { v.a30 = null; continue; } const x = Math.min(98, 30 / v.dur * 100), i = Math.floor(x); v.a30 = v.curve[i] * (1 - x + i) + v.curve[i + 1] * (x - i); }
    const P = M.filter((v) => v.a30 != null && v.homeShare != null);
    if (P.length >= 5) { const mx = sum(P.map((v) => v.homeShare)) / P.length, my = sum(P.map((v) => v.a30)) / P.length, b = Math.min(0, sum(P.map((v) => (v.homeShare - mx) * (v.a30 - my))) / (sum(P.map((v) => (v.homeShare - mx) ** 2)) || 1)); for (const v of P) v.exp30 = my + b * (v.homeShare - mx); }
    return M;
  }
  const grade = (x, u, hi = 1.08, lo = .92) => x == null || u == null ? "" : x / u >= hi ? "up" : x / u <= lo ? "dn" : "ok";
  function steps(v, M) {
    const big = M.filter((x) => x.id !== v.id), u = (k, ok) => mid(big.filter(ok).map(k)), sm = (x) => x.sug.v >= 100 ? x.sug.m : null, hm = (x) => x.home.v >= 100 ? x.home.m : null;
    const S = []; const add = (k, name, val, note, g) => S.push({ k, name, val, note, g });
    if (v.shown >= 200) { const us = u((x) => x.shown, (x) => x.shown >= 200); add("shown", "Shown", sh(v.shown), "Times YouTube put it in front of someone.", us && v.shown > us * 3 ? "up" : us && v.shown < us / 3 ? "dn" : "ok"); }
    if (v.early != null) { const us = u((x) => x.early, (x) => x.early != null); add("click", "Thumbnail and title", v.early.toFixed(1) + "%", `Click rate the first 5,000 times it was shown. Your usual is ${us.toFixed(1)}%.${v.now3 != null && v.early - v.now3 >= .4 ? ` It's ${v.now3.toFixed(1)}% now, which is normal as the crowd gets wider.` : ""}`, grade(v.early, us)); }
    if (v.a30 != null) add("open", "Opener", Math.round(v.a30) + "%", v.exp30 != null ? `Still there at 30 seconds. With ${Math.round(v.homeShare * 100)}% coming from the home page, about ${Math.round(v.exp30)}% is normal for you.${v.at30 != null && Math.abs(v.at30 - v.a30) >= 2 ? ` It's ${Math.round(v.at30)}% with the newest days counted.` : ""}` : "Still there at 30 seconds.", v.exp30 != null ? grade(v.a30, v.exp30, 1.06, .94) : "");
    const s = sm(v), h = hm(v);
    if (s != null) { const us = u(sm, (x) => sm(x) != null); add("keep", "The rest of the video", mins(s), `How long suggested viewers stay.${us ? ` Your usual is ${mins(us)}.` : ""}${h != null ? ` Home page viewers stay ${mins(h)}.` : ""}`, grade(s, us, 1.1, .9)); }
    const rate = X.subRate(v); if (rate != null) add("sub", "Subscribers", rate.toFixed(1), `For every 1,000 views.${v.homeShare != null && v.homeShare > .5 ? " Home page crowds subscribe less, so don't compare this one with your small videos." : ""}`, "");
    return S;
  }
  function verdict(v, M) {
    const S = steps(v, M), g = (k) => S.find((x) => x.k === k), days = (Date.now() - Date.parse(v.at)) / DAY; let t;
    if (v.shown < 1000 && days < 4) return "Too new to judge. YouTube's detailed numbers run about 2 days behind.";
    if (v.shown < 1000) return "YouTube has barely shown this one, so there's nothing to read into the numbers yet.";
    const weak = [["click", "the thumbnail and title. People see it and scroll past"], ["open", "the opener. More people leave in the first 30 seconds than is normal for this crowd"], ["keep", "the middle of the video. People get past the opener, then leave sooner than usual"]].filter(([k]) => g(k)?.g === "dn"), strong = [["click", "the thumbnail and title"], ["open", "the opener"], ["keep", "how long people stay"]].filter(([k]) => g(k)?.g === "up").map((x) => x[1]);
    const and = (a) => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1];
    if (v.homeShare > .5) t = `The <b>home page picked this one up</b>, and that's where the views come from.${strong.length ? ` It's strong on ${and(strong)}.` : ""}${weak.length ? ` It got there even with a weaker spot: ${weak[0][1].split(". ")[0]}.` : ""}`;
    else if (weak.length) t = `Weakest step: <b>${weak[0][1].replace(". ", "</b>. ")}${weak[0][1].includes(". ") ? "" : "</b>"}.${weak.length > 1 ? ` Also ${weak.slice(1).map((x) => x[1].split(". ")[0]).join(" and ")}.` : ""}`;
    else t = `<b>Nothing in the video itself looks weak.</b> ${strong.length ? `It's strong on ${and(strong)}. ` : ""}YouTube just hasn't put it on many home pages yet.`;
    const lead = M.filter((x) => x.id !== v.id && x.age.length > v.age.length && x.views > v.views).sort((a, b) => b.views - a.views)[0];
    if (lead && v.age.length >= 4) { const i = v.age.length - 1, a = v.age[i], b = lead.age[i]; t += ` At ${i} days old it had ${n0(a)} views. “${cut(lead.title, 44)}” had ${n0(b)} at the same age.`; }
    return t;
  }
  function video(v, M) {
    const S = steps(v, M); if (!S.length) return `<div class="mm why"><h4>How it's doing, step by step</h4><p class="q">${verdict(v, M)}</p></div>`;
    return `<div class="mm why"><h4>How it's doing, step by step</h4><p class="verdict">${verdict(v, M)}</p><div class="steps">${S.map((s) => `<div class="st ${s.g}"><i role="img" aria-label="${s.g === "up" ? "better than usual" : s.g === "dn" ? "weaker than usual" : "about usual, or not compared"}"></i><span><b>${s.name}</b><small>${s.note}</small></span><b>${s.val}</b></div>`).join("")}</div><p class="q">Green is better than your usual, orange is weaker, grey is about the same or not compared.</p></div>`;
  }

  /* ---- the whole picture ---- */
  function split(M) {   // how much of the gap between big and small videos is "shown more" and how much is "clicked more"
    const P = M.filter((v) => v.shown >= 1000 && v.rd.length).map((v) => { const c = sum(v.rd.map((x) => x[1] * x[2])) / v.shown; return [Math.log(v.shown), Math.log(Math.max(1e-4, c))]; }); if (P.length < 4) return null;
    const V = P.map(([a, b]) => a + b), mv = sum(V) / V.length, ma = sum(P.map((p) => p[0])) / P.length, tot = sum(V.map((x) => (x - mv) ** 2)); return tot ? { shown: sum(P.map((p, i) => (p[0] - ma) * (V[i] - mv))) / tot, n: P.length } : null;
  }
  function facts(M) {
    const out = [], sp = split(M), H = M.filter((v) => v.home.v >= 100 && v.sug.v >= 100), top = [...M].sort((a, b) => b.views - a.views);
    if (sp) out.push(`<b>Being shown is almost everything.</b> About ${Math.round(sp.shown * 100)}% of the gap between your big and small videos is how many times YouTube showed them. Click rate explains the other ${100 - Math.round(sp.shown * 100)}%.`);
    const big = M.filter((v) => v.homeShare > .5), small = M.filter((v) => v.homeShare != null && v.homeShare <= .5);
    if (big.length && small.length) out.push(`<b>The home page is the switch.</b> Only ${big.length} of your videos get most of their views there, and they're your ${big.length === 1 ? "biggest one" : "biggest " + big.length}. The rest live next to other videos.`);
    if (H.length >= 3) { const hm = H.map((v) => v.home.m), sm = H.map((v) => v.sug.m), r = (a) => { const lo = mins(Math.min(...a)), hi = mins(Math.max(...a)); return lo === hi ? lo : `${lo} to ${hi}`; }; out.push(`<b>Home page viewers barely stay, on every video.</b> They watch ${r(hm)}. Suggested viewers watch ${r(sm)}. So when the home page takes over, your average always drops. That's the crowd, not a worse script.`); }
    const W = M.filter((v) => v.now3 != null && v.early != null && v.early - v.now3 >= .2); if (W.length) out.push(`<b>Click rate slides as the crowd gets wider.</b> ${W.slice(0, 2).map((v) => `“${cut(v.title, 32)}” went from ${v.early.toFixed(1)}% to ${v.now3.toFixed(1)}%`).join(", and ")}. A falling click rate with rising views is fine.`);
    const slow = top.find((v) => v.age.length >= 12 && v.views >= 10000 && v.age[7] < v.views * .05); if (slow) out.push(`<b>Hits can start slow.</b> “${cut(slow.title, 40)}” had only ${n0(slow.age[7])} views after a week. It has ${sh(slow.views)} now.`);
    return out;
  }
  function race(M, W) {
    const L = [...M].filter((v) => v.age.length >= 3 && v.views >= 1000).sort((a, b) => b.views - a.views).slice(0, 6); if (L.length < 2) return "";
    const H = W > 600 ? 420 : 330, x1 = Math.max(...L.map((v) => v.age.length - 1)), top = Math.max(...L.map((v) => v.age[v.age.length - 1])), l0 = 1, l1 = Math.ceil(Math.log10(top) * 2) / 2, Xp = (i) => 48 + i / x1 * (W - 62), Yp = (n) => H - 34 - (Math.log10(Math.max(10, n)) - l0) / (l1 - l0) * (H - 52);
    let s = `<svg viewBox="0 0 ${W} ${H}" width="100%" style="margin-top:14px" role="img" aria-label="Views by days since posting for your biggest videos">`;
    for (let e = 1; e <= l1; e++) s += `<line x1="48" x2="${W - 14}" y1="${Yp(10 ** e)}" y2="${Yp(10 ** e)}" stroke="#3A3A3A"/><text x="42" y="${Yp(10 ** e) + 5}" text-anchor="end">${e >= 3 ? 10 ** (e - 3) + "K" : 10 ** e}</text>`;
    for (let d = 0; d <= x1; d += x1 > 14 ? 7 : 2) s += `<text x="${Xp(d)}" y="${H - 10}" text-anchor="${!d ? "start" : d > x1 * .95 ? "end" : "middle"}">${d ? "day " + d : "posted"}</text>`;
    L.forEach((v, i) => { const c = LINES[i]; s += `<path d="M${v.age.map((n, d) => Xp(d).toFixed(1) + " " + Yp(n).toFixed(1)).join("L")}" fill="none" stroke="${c}" stroke-width="3" stroke-linejoin="round"><title>${esc(v.title)}</title></path><circle cx="${Xp(v.age.length - 1)}" cy="${Yp(v.age[v.age.length - 1])}" r="5" fill="${c}"/>`; });
    return s + `</svg><div class="mm" style="margin-top:4px"><div class="leg">${L.map((v, i) => `<div><i style="background:${LINES[i]}"></i>${esc(v.title)}<b>${sh(v.age[v.age.length - 1])}</b></div>`).join("")}</div></div>`;
  }
  function sourceRows(M) {
    return [...M].filter((v) => v.srcAll >= 100).sort((a, b) => b.views - a.views).map((v) => { const o = v.srcAll - v.home.v - v.sug.v, p = (n) => n / v.srcAll * 100, t = (x) => x.m != null && x.v >= 20 ? `, stay <b>${mins(x.m)}</b>` : "";
      return `<div class="sb"><button data-open="${esc(v.id)}"><b style="font-weight:500">${esc(v.title)}</b></button><div class="bar" aria-hidden="true"><i style="width:${p(v.home.v)}%;background:${HOME}"></i><i style="width:${p(v.sug.v)}%;background:${SUG}"></i><i style="width:${p(o)}%;background:${OTH}"></i></div><div class="nums"><span><i style="background:${HOME}"></i>Home <b>${Math.round(p(v.home.v))}%</b>${t(v.home)}</span><span><i style="background:${SUG}"></i>Suggested <b>${Math.round(p(v.sug.v))}%</b>${t(v.sug)}</span></div></div>`; }).join("");
  }
  function page(M, W) {
    const J = M.filter((v) => v.shown >= 1000).sort((a, b) => b.views - a.views);
    return `<div class="why"><h2>What drives views</h2><p class="sub">Your thumbnail, script and view source, read together.</p>
    <div class="card" style="margin-top:22px"><h3>What your own numbers say</h3><ul class="say">${facts(M).map((t) => `<li>${t}</li>`).join("")}</ul></div>
    <div class="card" style="margin-top:22px"><h3>What each piece does</h3><div class="step3"><div><b>Topic</b><span>Decides how many people YouTube could show it to.</span></div><div><b>Thumbnail and title</b><span>Decide who clicks. Read it as click rate over the first 5,000 showings, so every video gets the same test.</span></div><div><b>Script</b><span>Decides who stays. Read the opener and the rest separately, and compare suggested viewers with suggested viewers.</span></div><div><b>View source</b><span>The result of the other three. Suggested usually comes first. The home page is where a video gets big.</span></div></div></div>
    <div class="cols two"><div class="card"><h3>Same age, side by side</h3><p class="sub">Views by days since posting. Each line up is 10 times more.</p>${race(M, W)}</div><div class="card"><h3>Where viewers came from, and how long they stayed</h3><p class="sub">Tap a title for its full detail.</p><div style="margin-top:10px">${sourceRows(M)}</div><p class="note">Some home page views are probably people who let it play for a moment while scrolling.</p></div></div>
    <div class="card" style="margin-top:22px"><h3>The weak step in each video</h3><div style="margin-top:6px">${J.map((v) => `<div class="sb"><button data-open="${esc(v.id)}"><b style="font-weight:600">${esc(v.title)}</b></button><p style="color:#C8C8C8;margin-top:5px">${verdict(v, M)}</p></div>`).join("")}</div></div>
    <p class="note">You have ${M.length} videos. The home page and suggested pattern shows up in every one of them, so it's solid. Reads on a single opener or thumbnail are hints until there are about 20.</p></div>`;
  }
  return { prep, steps, verdict, video, page, mid, sh, mins };
})();
