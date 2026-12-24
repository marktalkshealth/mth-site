/* Dec 24 2026: Morning check. Mark: "Every morning we check our click through versus our watch time, and that tells us. And then check the browse versus suggested."
   A scheduled task reads his videos each morning and writes mth_lab_notes, key "morning". This only shows it. Uses data.html's helpers (esc, n0, sh, mmss, pic). */
window.MTHMorning = (() => {
  let D = null, ERR = false, BUSY = false;
  const css = document.createElement("style");
  css.textContent = `.mo .top{margin-top:20px}.mo .top b.h{display:block;font-size:28px;font-weight:700;line-height:1.25;letter-spacing:-.02em}.mo .do{border-left:4px solid var(--accent);padding-left:16px;margin-top:20px}.mo .vd{display:grid;grid-template-columns:200px minmax(0,1fr);gap:22px;padding:22px 0;border-top:1px solid var(--line)}.mo .vd:first-of-type{border-top:0}.mo .vd{grid-template-rows:auto 1fr;row-gap:0}.mo .vd>button{grid-row:1/3}.mo .vd>button img{width:200px;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:var(--fill);display:block}.mo .vd h4{font-size:19px;font-weight:600;line-height:1.3}.mo .ns{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:14px}.mo .ns div{color:var(--dim);font-size:15px}.mo .ns b{display:block;font-size:26px;font-weight:600;color:var(--ink);line-height:1.2}.mo .mix{display:flex;height:12px;border-radius:6px;overflow:hidden;background:var(--fill);margin-top:16px}.mo .mix i{background:var(--accent)}.mo .mix u{background:var(--low)}.mo .mx{display:flex;gap:22px;flex-wrap:wrap;font-size:15px;color:#C8C8C8;margin-top:8px}.mo .mx span::before{content:"";display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:8px;background:#6A6A6A}.mo .mx .a::before{background:var(--accent)}.mo .mx .b::before{background:var(--low)}.mo .rd{margin-top:12px;font-size:17px;line-height:1.45}
  @media(max-width:1000px){.mo .top b.h{font-size:22px}.mo .vd{grid-template-columns:112px minmax(0,1fr);gap:14px}.mo .vd>button{grid-row:1}.mo .vd>button img{width:112px}.mo .vd h4{font-size:16px}.mo .vd .bd{grid-column:1/-1}.mo .ns{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.mo .ns b{font-size:22px}.mo .rd{font-size:16px}}`;
  document.head.append(css);
  const load = async (ask, render) => { if (D || BUSY) return; BUSY = true; ERR = false; try { D = (await ask("mth-lab", "feed_voice")).notes.morning || {}; } catch (e) { ERR = true; } BUSY = false; render(); };
  document.addEventListener("click", (e) => { if (e.target.closest("[data-mo]")) { ERR = false; RE?.(); } }); let RE = null;
  const num = (v, t) => `<div><b>${v}</b>${t}</div>`, list = (a) => `<ul class="say">${(a || []).map((t) => `<li>${esc(t)}</li>`).join("")}</ul>`;
  function row(v) {
    const b = v.browse, s = v.sugg, mix = b == null || s == null ? "" : `<div class="mix"><i style="width:${+b}%"></i><u style="width:${+s}%"></u></div><div class="mx"><span class="a">Home page ${Math.round(b)}%</span><span class="b">Suggested ${Math.round(s)}%</span><span>Other ${Math.max(0, 100 - Math.round(b) - Math.round(s))}%</span></div>`;
    return `<div class="vd"><button data-open="${esc(v.id)}" aria-label="Open this video"><img src="${pic(v.id)}" alt=""></button><h4>${esc(v.title)}</h4><div class="bd" style="grid-column:${innerWidth >= 1000 ? 2 : "1/-1"}"><div class="ns">${num(v.ctr == null ? "–" : (+v.ctr).toFixed(1) + "%", "click rate")}${num(v.avg == null ? "–" : mmss(+v.avg), v.avg && v.len ? `average watch, ${Math.round(v.avg / v.len * 100)}% of it` : "average watch")}${num(v.at30 == null ? "–" : Math.round(v.at30) + "%", "still there at 0:30")}${num(sh(+v.views || 0), v.gain == null ? "views" : `views, +${n0(+v.gain)} ${esc(v.since || "since last check")}`)}</div>${mix}${v.read ? `<p class="rd">${esc(v.read)}</p>` : ""}</div></div>`;
  }
  function view(ask, render) {
    RE = () => { load(ask, render); };
    if (!D) { if (!ERR) load(ask, render); return `<h2>Morning check</h2><p class="sub" style="margin-top:20px">${ERR ? `Couldn't load this. <button data-mo="1" style="color:var(--accent);font-weight:500">Try again</button>` : "Loading…"}</p>`; }
    if (!D.videos) return `<h2>Morning check</h2><p class="sub">The first one shows up here tomorrow morning.</p>`;
    const when = new Date(D.at).toLocaleString("en-US", { weekday: "long", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
    return `<div class="mo"><h2>Morning check</h2><p class="sub">${esc(when)}</p>
    <div class="card top"><b class="h">${esc(D.headline)}</b>${list(D.findings)}${D.do?.length ? `<div class="do"><h3>What to do</h3>${list(D.do)}</div>` : ""}</div>
    <div class="card" style="margin-top:22px"><h3>Clicks, watch time and where views come from</h3><p class="sub">Click rate is the thumbnail and title doing their job. Watch time is the video doing its job.</p><div style="margin-top:6px">${D.videos.map(row).join("")}</div>${D.note ? `<p class="note">${esc(D.note)}</p>` : ""}</div></div>`;
  }
  return { view };
})();
