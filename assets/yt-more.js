/* Dec 22 2026: the deeper numbers for one YouTube video, shared by the phone screen (/stats) and the Data Center (/data).
   Reads what mth-yt-stats sends: v.src [[day, source, views]], v.near [{id,title,by,views}], v.subs, v.a_views, v.curve, and his spoken words (v.cues). */
window.MTHMore = (() => {
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const n0 = (n) => Math.round(n).toLocaleString("en-US"), day = (d) => new Date(d + "T12:00:00Z").toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "UTC" });
  const mmss = (s) => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");
  const COL = { h: "#3EA6FF", s: "#C58AF9", o: "#8A8A8A" }, WORD = { h: "Home page", s: "Suggested next to other videos", o: "Everything else" };
  const css = document.createElement("style");
  css.textContent = `.mm{margin-top:28px}.mm h4{font-size:1.12em;font-weight:600;letter-spacing:-.01em}.mm p{color:#C8C8C8;margin-top:6px;line-height:1.45}.mm p b{color:var(--ink);font-weight:600}.mm .q{color:var(--dim);font-size:.88em}
  .mm .leg{display:grid;gap:9px;margin-top:14px}.mm .leg div{display:flex;align-items:center;gap:9px}.mm .leg i{width:12px;height:12px;border-radius:3px;flex:none}.mm .leg b{margin-left:auto;font-weight:600}.mm svg{display:block;margin-top:16px}
  .mm .li{display:flex;gap:12px;align-items:center;padding:11px 0;border-top:1px solid var(--line);width:100%;text-align:left}.mm .li:first-of-type{margin-top:12px}.mm .li>span{min-width:0;flex:1;line-height:1.35}.mm .li small{display:block;color:var(--dim);font-size:.86em}.mm .li b{font-weight:600;white-space:nowrap}
  .mm .said{background:rgba(0,0,0,.24);border-radius:10px;padding:12px 14px;margin-top:12px;min-height:5.6em;color:var(--ink);line-height:1.45}.mm .said small{display:block;color:var(--dim);font-size:.84em;margin-bottom:3px}
  .mm details{margin-top:12px;border-top:1px solid var(--line)}.mm summary{padding:13px 0;color:var(--accent);font-weight:600;cursor:pointer;min-height:46px}.mm .full{line-height:1.6;color:#C8C8C8}.mm .full small{display:block;color:var(--dim);margin-top:12px}`;
  document.head.append(css);

  function days(v) { const m = new Map(); for (const [d, t, n] of v.src || []) { const o = m.get(d) || { d, h: 0, s: 0, o: 0 }; o[t === "SUBSCRIBER" ? "h" : t === "RELATED_VIDEO" ? "s" : "o"] += n; m.set(d, o); } return [...m.values()].sort((a, b) => a.d < b.d ? -1 : 1); }
  const tot = (D) => D.reduce((a, x) => ({ h: a.h + x.h, s: a.s + x.s, o: a.o + x.o }), { h: 0, s: 0, o: 0 });
  /* in plain words: who found the video first, and whether the home page took over */
  function story(v) {
    const D = days(v), T = tot(D), all = T.h + T.s + T.o; if (!all) return "";
    if (all < 300) return "Too few views so far to read much into this.";
    const start = D.find((x) => x.h + x.s + x.o >= 20), i = D.findIndex((x, k) => x.h > x.s && x.h + x.s >= 50 && D.slice(k).every((y) => y.h >= y.s || y.h + y.s < 50)), first = start && start.s > start.h;
    if (T.h > T.s) { if (i > 0 && first) { const L = D.slice(i), a = tot(L); return `It started out next to other videos. The <b>home page took over on ${day(D[i].d)}</b> and has brought ${n0(a.h)} of its ${n0(a.h + a.s + a.o)} views since.`; } return "Most of its views come from the <b>home page</b>."; }
    return `YouTube mostly shows this one <b>next to other videos</b>. The home page hasn't really picked it up${v.views >= 1000 ? "" : " yet"}.`;
  }
  function bars(D, W) {
    D = D.slice(-28); const H = 170, base = H - 24, mx = Math.max(1, ...D.map((x) => x.h + x.s + x.o)), w = W / D.length, y = (n) => n / mx * (base - 18);
    let s = `<svg width="100%" viewBox="0 0 ${W} ${H}" role="img" aria-label="Views each day, split by home page, suggested and everything else"><text x="0" y="11" fill="#AAA" font-size="12">${n0(mx)} on the best day</text><line x1="0" x2="${W}" y1="${base}" y2="${base}" stroke="#4A4A4A"/>`;
    D.forEach((x, i) => { let at = base; for (const k of ["h", "s", "o"]) { const h = y(x[k]); if (h < .5) continue; at -= h; s += `<rect x="${(i * w + w * .12).toFixed(1)}" y="${at.toFixed(1)}" width="${Math.min(w * .76, 40).toFixed(1)}" height="${Math.max(.8, h - 1).toFixed(1)}" fill="${COL[k]}"/>`; } });
    return s + `<text x="0" y="${H - 5}" fill="#AAA" font-size="12">${day(D[0].d)}</text>${D.length > 1 ? `<text x="${W}" y="${H - 5}" text-anchor="end" fill="#AAA" font-size="12">${day(D[D.length - 1].d)}</text>` : ""}</svg>`;
  }
  function sources(v, W = 340) {
    const D = days(v); if (!D.length) return `<div class="mm"><h4>Where the views came from</h4><p class="q">YouTube hasn't released this yet. It runs about 2 days behind.</p></div>`;
    const T = tot(D), all = T.h + T.s + T.o || 1, pc = (n) => n && n / all < .01 ? "under 1%" : Math.round(n / all * 100) + "%";
    return `<div class="mm"><h4>Where the views came from</h4><p>${story(v)}</p><div class="leg">${["h", "s", "o"].map((k) => `<div><i style="background:${COL[k]}"></i>${WORD[k]}<b>${pc(T[k])}</b></div>`).join("")}</div>${bars(D, W)}<p class="q">Home page means YouTube picked it for someone who wasn't looking for it. Suggested means it sat beside a video they were already watching. Counted up to ${day(D[D.length - 1].d)}.</p></div>`;
  }
  const near = (v) => !v.near?.length ? "" : `<div class="mm"><h4>Videos it showed up next to</h4>${v.near.map((x) => `<a class="li" href="https://www.youtube.com/watch?v=${encodeURIComponent(x.id)}" target="_blank" rel="noopener"><span>${esc(x.title)}<small>${/^mark talks/i.test(x.by) ? "Your own video" : esc(x.by)}</small></span><b>${n0(x.views)} views</b></a>`).join("")}</div>`;
  /* new subscribers for every 1,000 views, both from YouTube's own (2 days behind) numbers */
  const subRate = (v) => v.subs == null || !(v.a_views >= 100) ? null : v.subs / v.a_views * 1000;
  function subs(v, vids) {
    const r = subRate(v); if (r == null) return ""; const R = vids.map(subRate).filter((x) => x != null).sort((a, b) => b - a), at = R.indexOf(r) + 1;
    return `<div class="mm"><h4>Subscribers it made</h4><p><b>${n0(v.subs)}</b> new subscribers from ${n0(v.a_views)} views. That's about <b>${r.toFixed(1)} for every 1,000 views</b>${R.length > 2 ? `, number ${at} of your ${R.length} videos` : ""}.</p></div>`;
  }
  const react = (v) => v.views < 100 ? "" : `<div class="mm"><h4>Likes, comments and shares</h4><p><b>${n0(v.likes)}</b> likes, <b>${n0(v.comments)}</b> comments${v.shares != null ? ` and <b>${n0(v.shares)}</b> shares` : ""}. For every 1,000 views, that's about ${(v.likes / v.views * 1000).toFixed(0)} likes and ${(v.comments / v.views * 1000).toFixed(1)} comments.</p></div>`;
  const say = (v, t, a = 7, b = 4) => (v.cues || []).filter((q) => q[0] >= t - a && q[0] <= t + b).map((q) => q[1]).join(" ");
  function leaks(v) {
    if (!v.curve || !v.cues) return []; const c = v.curve, step = v.dur / 100, d = []; for (let i = Math.max(1, Math.ceil(35 / step)); i < 97; i++) d.push([i, c[i - 1] - c[i]]);
    const out = []; for (const [i, x] of d.sort((a, b) => b[1] - a[1])) { if (out.length >= 4 || x < .8) break; if (out.every((o) => Math.abs(o.i - i) > 2)) out.push({ i, x, t: i * step }); } return out.map((o) => ({ ...o, say: say(v, o.t) }));
  }
  return { esc, n0, mmss, sources, near, subs, subRate, react, say, leaks, story };
})();
