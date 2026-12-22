/* Dec 22 2026: Huge hits (was Breakouts). Videos blowing up anywhere on YouTube, any size of channel, found by the mth-scout search every morning (12 topics, last 2 weeks).
   Each one is compared with what its own channel normally gets. Loads its data the first time the tab is opened. Uses data.html's helpers. */
window.MTHScout = (() => {
  let D = null, ERR = false, BUSY = false, T = "", S = "views", MSG = "", ADD = "";
  const css = document.createElement("style");
  css.textContent = `.so .im{position:relative}.so .v .x{display:inline-block;margin-top:8px;color:var(--accent);font-weight:500;font-size:15.5px;min-height:32px}.so .v .x:disabled{color:var(--dim)}.so .same{display:grid;gap:0;margin-top:8px}.so .same button{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;padding:14px 0;border-top:1px solid var(--line);font-size:18px}.so .same b{font-weight:600}.so .same button:hover{color:var(--accent)}`;
  document.head.append(css);
  const load = async (ask, draw) => { if (BUSY) return; BUSY = true; ERR = false; try { D = await ask("mth-scout", "feed"); D.rows.forEach((r) => { r.views = +r.views; r.usual = +r.usual; r.times = +r.times; }); } catch (e) { ERR = true; } BUSY = false; draw(); };
  const xs = (t) => t >= 100 ? "over 100" : t >= 10 ? Math.round(t) : t.toFixed(1);
  let ASK = null, DRAW = null;
  function view(ask, draw) {
    ASK = ask; DRAW = draw;
    if (!D) { if (!ERR) load(ask, draw); return `<h2>Huge hits from anyone</h2><p class="sub" style="margin-top:20px">${ERR ? `Couldn't load this. <button data-so="retry" style="color:var(--accent);font-weight:500">Try again</button>` : "Loading…"}</p>`; }
    const tops = [...new Set(D.rows.map((r) => r.topic))].map((t) => [t, D.rows.filter((r) => r.topic === t).length]).sort((a, b) => b[1] - a[1]); if (T && !tops.some(([t]) => t === T)) T = "";
    const L = D.rows.filter((r) => !T || r.topic === T).sort((a, b) => S === "views" ? b.views - a.views : S === "new" ? Date.parse(b.posted_at) - Date.parse(a.posted_at) : b.times - a.times);
    return `<div class="so"><h2>Huge hits from anyone</h2><p class="sub">Videos on your topics taking off on channels you don't follow, big or small. Searched every morning, last 60 days.${D.run ? ` Last search ${day(D.run.at)}.` : ""}</p>
    <div class="tools"><button class="chip" data-so="t" data-v="" aria-pressed="${!T}">Everything</button>${tops.map(([t, n]) => `<button class="chip" data-so="t" data-v="${esc(t)}" aria-pressed="${t === T}">${esc(t)} ${n}</button>`).join("")}</div>
    <div class="tools" style="margin-top:12px">${[["views", "Most views"], ["times", "Biggest jump"], ["new", "Newest"]].map(([k, t]) => `<button class="chip" data-so="s" data-v="${k}" aria-pressed="${k === S}">${t}</button>`).join("")}</div>${MSG ? `<p role="status" style="margin-top:14px" class="l">${esc(MSG)}</p>` : ""}
    <div class="grid">${L.map((r) => { const has = C.creators.some((c) => c.id === r.channel_id); return `<div class="v"><a href="${yt(r.id)}" target="_blank" rel="noopener"><div class="im"><img src="${pic(r.id)}" alt="" loading="lazy"><i class="d" style="font-style:normal">${mmss(r.dur)}</i></div><b>${esc(r.title)}</b></a><span><em class="g">${sh(r.views)} views</em> · ${xs(r.times)}x usual<br>${esc(r.channel.trim())}${r.subs ? ` · ${sh(r.subs)} subscribers` : ""}<br>Usually gets ${sh(r.usual)} · ${day(r.posted_at)}</span><br>${has ? `<span>You follow this channel</span>` : +r.subs < 25e4 ? "" : `<button class="x" data-so="add" data-v="${esc(r.channel_id)}" ${ADD ? "disabled" : ""}>${ADD === r.channel_id ? "Reading…" : "Follow this channel"}</button>`}</div>`; }).join("") || `<p class="sub">Nothing yet.</p>`}</div>
    <p class="note">A tiny channel can also jump because it paid for ads, so trust a topic more when several channels break out with it.</p></div>`;
  }
  document.addEventListener("click", async (e) => {
    const el = e.target.closest("[data-so]"); if (!el) return; const a = el.dataset.so, v = el.dataset.v, y = scrollY, again = () => { DRAW(); scrollTo(0, y); };
    if (a === "retry") { ERR = false; DRAW(); } else if (a === "t") { T = v; again(); } else if (a === "s") { S = v; again(); }
    else if (a === "add" && !ADD) { ADD = v; MSG = ""; again(); try { const r = await ASK("mth-lab", "scan", { q: v }); if (r.error) MSG = r.error; else { await ASK("mth-scout", "count", { id: v }); try { await caches.delete("mth-data"); } catch (x) {} big(await ASK("mth-lab", "feed_creators")); } } catch (x) { MSG = "That didn't work. Try again in a minute."; } ADD = ""; again(); }
  });
  return { view };
})();
