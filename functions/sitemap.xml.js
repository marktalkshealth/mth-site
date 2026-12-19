/* Cloudflare Pages Function: /sitemap.xml, the site's public pages plus every live blog article.
   If the database is slow, the last good sitemap is served (never a hang, never a sitemap with the articles missing). */
import { SITE, fetchPosts, withBackup } from "../assets/blog-render.mjs";

const PAGES = [["/", "1.0"], ["/blog/", "0.8"], ["/protocols", "0.8"], ["/total", "0.9"], ["/gut", "0.9"], ["/diabetes", "0.8"], ["/glp1", "0.8"],
  ["/start", "0.7"], ["/start-diabetes", "0.7"], ["/start-glp1", "0.7"], ["/assessment", "0.7"],
  ["/healing", "0.7"], ["/free", "0.8"],
  // Dec 18 2026: the free guides and the cookbooks (they were missing, so search engines and AI search could not find them)
  ["/guide/gut", "0.8"], ["/guide/heart", "0.8"], ["/guide/diabetes", "0.8"], ["/guide/weight-loss", "0.8"], ["/guide/cancer", "0.8"], ["/guide/kidney", "0.8"],
  ["/cookbooks/", "0.8"], ["/cookbooks/anti-cancer-diet", "0.8"], ["/cookbooks/heart-disease-diet", "0.8"], ["/cookbooks/diabetes-diet", "0.8"],
  ["/cookbooks/gut-healing-diet", "0.8"], ["/cookbooks/glp1-high-protein-diet", "0.8"],
  ["/picks", "0.5"], ["/partners", "0.4"], ["/privacy", "0.2"], ["/terms", "0.2"], ["/refunds", "0.2"]];

const u = (loc, pri, mod) => "<url><loc>" + SITE + loc + "</loc>" + (mod ? "<lastmod>" + String(mod).slice(0, 10) + "</lastmod>" : "") + (pri ? "<priority>" + pri + "</priority>" : "") + "</url>";
const xml = (posts) => '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
  PAGES.map(p => u(p[0], p[1])).join("") + posts.map(p => u("/blog/" + p.slug + "/", "0.7", p.updated_at)).join("") + "</urlset>";
const res = (body) => new Response(body, { headers: { "content-type": "application/xml; charset=utf-8", "cache-control": "public, max-age=0, s-maxage=300" } });

export async function onRequestGet({ request }) {
  try {
    return await withBackup(request, async () => res(xml(await fetchPosts(fetch, "select=slug,updated_at&status=eq.published"))));
  } catch (e) {
    return res(xml([]));   // no saved copy yet: at least list the main pages
  }
}
