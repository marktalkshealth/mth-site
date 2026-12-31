/* Data Center: Thumbnails. Dec 30 2026. Which thumbnail style gets the clicks, on Mark's own videos only.
   Every thumbnail a video has worn is counted by itself, so a swap never mixes two pictures together. Labels are made by the mth-thumb-styles function;
   Mark can correct one here when he's signed in. Uses data.html's helpers (esc, n0, sh, pic, day, mid). */
window.MTHThumbs = (() => {
  let D = null, ERR = false, BUSY = false, CH = "all", MSG = "";
  const FEW_SHOWN = 1000, FEW_VIDEOS = 3;
  const css = document.createElement("style");
  css.textContent = `.tb .rk{display:grid;grid-template-columns:minmax(180px,250px) minmax(120px,1fr) 110px 130px 140px 170px;gap:8px 22px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}.tb .rk:first-of-type{border-top:0}.tb .rk>b{font-size:18px;font-weight:600;line-height:1.25}.tb .rk>b small{display:block;font-weight:400;font-size:14px;color:var(--low);margin-top:2px}.tb .trk{height:20px;background:#1F1F1F;border-radius:4px;overflow:hidden}.tb .trk i{display:block;height:100%;background:var(--accent)}.tb .few .trk i{background:#777}
  .tb .num b{display:block;font-size:21px;font-weight:600;font-variant-numeric:tabular-nums}.tb .num span{font-size:13.5px;color:var(--dim)}.tb .grp{margin-top:30px}.tb .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:22px 18px;margin-top:14px}
  .tb .c img,.tb .c .gone{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:var(--fill);display:flex;align-items:center;justify-content:center;text-align:center;color:var(--dim);font-size:15px;padding:0}.tb .c .gone{padding:16px}.tb .c b.t{display:block;font-weight:500;font-size:16.5px;line-height:1.3;margin-top:9px}.tb .c p{font-size:14.5px;color:var(--dim);margin-top:4px;line-height:1.4}.tb .c p b{color:var(--ink);font-size:18px;font-weight:600}.tb .c select{margin-top:8px;min-height:40px;padding:6px 10px;font-size:15px;width:100%;min-width:0}
  @media(max-width:1000px){.tb .rk{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px 10px}.tb .rk>b,.tb .rk .trk{grid-column:1/-1}.tb .rk .trk{height:12px}.tb .num b{font-size:18px}.tb .num span{font-size:12px}.tb .cards{grid-template-columns:minmax(0,1fr)}}`;
  document.head.append(css);
  const load = async (ask, render) => { if (D || BUSY) return; BUSY = true; ERR = false; try { D = await ask("mth-thumb-styles", "feed"); } catch (e) { ERR = true; } BUSY = false; render(); };
  const pct = (c, n) => n ? (c / n * 100).toFixed(1) + "%" : "–", sum = (a, k) => a.reduce((s, x) => s + Number(x[k] || 0), 0);
  function groups(rows) {
    const m = new Map(); for (const r of rows) if (r.style) m.set(r.style, [...(m.get(r.style) || []), r]);
    return [...m].map(([name, R]) => { const imp = sum(R, "imp"), clk = sum(R, "clk"), vids = new Set(R.filter((r) => r.imp > 0).map((r) => r.video)).size; return { name, R: R.sort((a, b) => b.imp - a.imp), imp, clk, rate: imp ? clk / imp * 100 : null, imp2: sum(R, "imp2"), clk2: sum(R, "clk2"), d1: mid(R.map((r) => r.d1)), n1: R.filter((r) => r.d1 != null).length, n2: R.filter((r) => r.imp2 > 0).length, vids, few: imp < FEW_SHOWN || vids < FEW_VIDEOS }; })
      .sort((a, b) => a.few - b.few || (b.rate ?? -1) - (a.rate ?? -1));
  }
  const dates = (r) => day(r.from).replace(/, \d{4}$/, "") + (r.to ? " to " + day(r.to).replace(/, \d{4}$/, "") : " to now");
  function card(r) {
    return `<div class="c">${r.to ? `<div class="gone">Old thumbnail, since swapped${r.words ? `<br>“${esc(r.words)}”` : ""}</div>` : `<button data-open="${esc(r.video)}" style="display:block;width:100%" aria-label="Open ${esc(r.title)}"><img src="${pic(r.video)}" alt="" loading="lazy"></button>`}<b class="t">${esc(r.title)}</b><p><b>${pct(r.clk, r.imp)}</b> clicked, shown ${sh(r.imp)} times${r.d1 != null ? `<br>${n0(r.d1)} views on day one` : ""}<br>${dates(r)}${r.mood && r.mood !== "no face" ? ` · looks ${esc(r.mood)}` : ""}</p>${D.can_fix ? `<select data-fixthumb="${r.id}" aria-label="Style of this thumbnail">${r.style ? "" : `<option value="" selected>Pick a style</option>`}${D.styles.map((s) => `<option${s === r.style ? " selected" : ""}>${esc(s)}</option>`).join("")}</select>` : ""}</div>`;
  }
  function view(ask, render) {
    if (!D) { load(ask, render); return `<div class="tb"><h2>Thumbnails</h2><p class="sub" style="margin-top:20px">${ERR ? `Couldn't load this. <button data-tb="retry" style="color:var(--accent);font-weight:500">Try again</button>` : "Loading…"}</p></div>`; }
    const slugs = [...new Set(D.rows.map((r) => r.slug))], rows = D.rows.filter((r) => CH === "all" || r.slug === CH), G = groups(rows), top = Math.max(1, ...G.map((g) => g.rate || 0)), none = rows.filter((r) => !r.style && (r.imp > 0 || !r.to)), thru = D.rows.map((r) => r.through).filter(Boolean).sort().pop();
    return `<div class="tb"><h2>Thumbnails</h2><p class="sub">Which style gets the clicks. New and swapped thumbnails are sorted by themselves within the hour.</p>${MSG ? `<p class="sub l" role="alert">${esc(MSG)}</p>` : ""}
    ${slugs.length > 1 ? `<div class="tools">${[["all", "All channels"], ...slugs.map((s) => [s, NAME[s] || s])].map(([k, t]) => `<button class="chip" data-tb="ch" data-ch="${esc(k)}" aria-pressed="${k === CH}">${esc(t)}</button>`).join("")}</div>` : ""}
    <div class="card" style="margin-top:22px">${G.map((g) => `<div class="rk${g.few ? " few" : ""}"><b>${esc(g.name)}${g.few ? `<small>Too early to judge</small>` : ""}</b><span class="trk"><i style="width:${(g.rate || 0) / top * 100}%"></i></span><div class="num"><b>${pct(g.clk, g.imp)}</b><span>click rate</span></div><div class="num"><b>${pct(g.clk2, g.imp2)}</b><span>first 2 days${g.n2 ? `, ${g.n2} video${g.n2 === 1 ? "" : "s"}` : ""}</span></div><div class="num"><b>${g.d1 == null ? "–" : sh(g.d1)}</b><span>day one views${g.n1 ? `, ${g.n1} video${g.n1 === 1 ? "" : "s"}` : ""}</span></div><div class="num"><b>${g.vids}</b><span>video${g.vids === 1 ? "" : "s"}, shown ${sh(g.imp)}</span></div></div>`).join("") || `<p class="sub">Nothing sorted yet.</p>`}</div>
    <p class="note">Click rate runs a day or two behind${thru ? ` and is counted through ${day(thru + "T12:00:00Z")}` : ""}. It counts from Dec 22, when swaps started being logged. A style needs ${FEW_VIDEOS} videos and ${n0(FEW_SHOWN)} showings before it means much. A video YouTube shows to a huge crowd usually gets a lower rate, so “first 2 days” is the fairer race once there are enough videos. Day one views is the middle video.</p>
    ${G.map((g) => `<div class="grp"><h3>${esc(g.name)}</h3><div class="cards">${g.R.map(card).join("")}</div></div>`).join("")}
    ${none.length ? `<div class="grp"><h3>Not sorted</h3><p class="sub">Swapped or taken down before the picture could be read.</p><div class="cards">${none.map(card).join("")}</div></div>` : ""}</div>`;
  }
  function click(d, render) { MSG = ""; if (d.tb === "retry") ERR = false; else if (d.tb === "ch") CH = d.ch; render(); }
  async function fix(el, ask, render) {
    const r = D.rows.find((x) => String(x.id) === el.dataset.fixthumb), was = r?.style, now = el.value; if (!r || !now || now === was) return; r.style = now; MSG = ""; render();
    try { await ask("mth-thumb-styles", "fix", { id: r.id, style: now }); const v = M.find((m) => m.id === r.video); if (v && !r.to) v.thumb_type = now; } catch (e) { r.style = was; MSG = "That change didn't save. Try it again."; render(); }
  }
  return { view, click, fix };
})();
