/* Two Data Center screens about Mark's own videos. Dec 30 2026: other channels' comments and openings were removed (YouTube API rules).
   Openings: how long he holds the first answer back, read by hand (assets/openings.json).
   Viewers: the comments on his own videos (mth-lab feed_voice), and the lessons written down from earlier work. Uses data.html's helpers (esc, n0, pic, yt, mmss, day, M). */
window.MTHVoice = (() => {
  let D = null, ERR = false, BUSY = false;
  const css = document.createElement("style");
  css.textContent = `.vo .op{display:grid;grid-template-columns:150px 1fr auto;gap:16px;padding:14px 0;border-top:1px solid var(--line);align-items:center}.vo .op:first-child{border-top:0}.vo .op img{width:150px;aspect-ratio:16/9;object-fit:cover;border-radius:8px;background:var(--fill);display:block}.vo .op b{font-weight:500;line-height:1.3;display:block}.vo .op small{color:var(--dim);font-size:14.5px;display:block;margin-top:3px;line-height:1.4}.vo .op .at{text-align:right;white-space:nowrap}.vo .op .at b{font-size:20px;font-weight:600}
  .vo .cm{border-top:1px solid var(--line);padding:14px 0;font-size:17px;line-height:1.5;overflow-wrap:anywhere}.vo .cm:first-child{border-top:0}.vo .cm small{display:block;color:var(--dim);font-size:14px;margin-top:3px}.vo .idea{padding:14px 0;border-top:1px solid var(--line)}.vo .idea:first-child{border-top:0}.vo .idea b{display:block;font-size:19px;font-weight:600;line-height:1.3}.vo .idea span{color:#C8C8C8;display:block;margin-top:4px}
  @media(max-width:1000px){.vo .op{grid-template-columns:104px 1fr;gap:12px}.vo .op img{width:104px}.vo .op .at{grid-column:2;text-align:left}}`;
  document.head.append(css);
  const load = async (ask, render) => { if (D || BUSY) return; BUSY = true; ERR = false; try { const [v, o] = await Promise.all([ask("mth-lab", "feed_voice"), fetch("/assets/openings.json?v=own1").then((r) => r.json())]); D = { voice: v.voice || {}, notes: v.notes || {}, ...o }; } catch (e) { ERR = true; } BUSY = false; render(); };
  const wait = (t) => `<div class="vo"><h2>${t}</h2><p class="sub" style="margin-top:20px">${ERR ? `Couldn't load this. <button data-vo="retry" style="color:var(--accent);font-weight:500">Try again</button>` : "Loading…"}</p></div>`;
  const say = (a) => `<ul class="say">${(a || []).map((t) => `<li>${esc(t).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")}</li>`).join("")}</ul>`, secs = (s) => s == null ? "–" : mmss(s);
  function openings(ask, render) {
    if (!D) { load(ask, render); return wait("Your openings"); }
    const L = [...D.openings].sort((a, b) => b.answer_at - a.answer_at);
    return `<div class="vo"><h2>Your openings</h2><p class="sub">How long you make people wait for the first real answer.</p>
    <div class="cols two"><div class="card"><h3>The short version</h3>${say(D.notes.openings?.say)}</div>
    <div class="card"><h3>Your videos, timed</h3><div style="margin-top:10px">${L.map((o) => `<a class="op" href="${yt(o.video_id)}" target="_blank" rel="noopener"><img src="${pic(o.video_id)}" alt="" loading="lazy"><div><b>${esc(o.title)}</b><small>${esc(o.kind)}</small>${o.note ? `<small style="color:#C8C8C8">${esc(o.note)}</small>` : ""}</div><div class="at"><b>${secs(o.answer_at)}</b><small>first real answer</small></div></a>`).join("")}</div></div></div>
    <p class="note">Read ${day(D.read_at + "T12:00:00Z")}.</p></div>`;
  }
  function viewers(ask, render) {
    if (!D) { load(ask, render); return wait("Viewers"); }
    const N = D.notes.comments || {}, my = D.voice.mine || [];
    return `<div class="vo"><h2>Viewers</h2><p class="sub">What people write under your videos. No names are kept.</p>
    <div class="cols two"><div style="display:grid;gap:22px;align-content:start"><div class="card"><h3>The short version</h3>${say(N.say)}</div>
    ${N.ideas?.length ? `<div class="card"><h3>Title ideas</h3><p class="sub">Things viewers keep asking about.</p><div style="margin-top:8px">${N.ideas.map(([t, w]) => `<div class="idea"><b>${esc(t)}</b><span>${esc(w)}</span></div>`).join("")}</div></div>` : ""}</div>
    <div class="card"><h3>On your own videos</h3><p class="sub">Newest first. One-word guide requests are left out.</p><div style="margin-top:8px">${my.slice(0, 40).map((x) => `<div class="cm">${esc(x.t)}<small>${esc(M.find((m) => m.id === x.v)?.title || "")}${x.l ? ` · ${n0(x.l)} like${x.l === 1 ? "" : "s"}` : ""}</small></div>`).join("") || `<p class="sub">Nothing yet.</p>`}</div></div></div>
    <p class="note">Comments on your videos are read every night.</p></div>`;
  }
  function click(d, render) { if (d.vo === "retry") { ERR = false; render(); } }
  return { openings, viewers, click };
})();
