// Počty srdíček na Explore. Ukládá jen id díla a číslo, nic o lidech. Databáze D1 explore-hearts, vazba HEARTS (nastavená v projektu dp-explore).
const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });

export async function onRequestGet({ env }) {
  if (!env.HEARTS) return J({}, 404);
  const { results } = await env.HEARTS.prepare("SELECT id, n FROM hearts WHERE n > 0").all();
  return J(Object.fromEntries(results.map((r) => [r.id, r.n])));
}

export async function onRequestPost({ request, env, waitUntil }) {
  if (!env.HEARTS) return J({ ok: false }, 404);
  const u = new URL(request.url);
  if (request.headers.get("origin") !== u.origin) return J({ ok: false }, 403);
  let p;
  try { p = await request.json(); } catch { return J({ ok: false }, 400); }
  if (!p || typeof p !== "object") return J({ ok: false }, 400);
  const id = String(p.id || ""), d = p.d === 1 ? 1 : p.d === -1 ? -1 : 0;
  if (!d || !/^[a-z0-9-]{1,60}$/.test(id)) return J({ ok: false }, 400);

  // Jen díla, která v katalogu opravdu jsou.
  const known = await env.HEARTS.prepare("SELECT 1 FROM hearts WHERE id = ?").bind(id).first();
  if (!known) {
    const w = await (await env.ASSETS.fetch(new URL("/works.js", u))).text();
    if (!w.includes("{id:'" + id + "'")) return J({ ok: false }, 404);
  }

  // Proti hromadnému klikání: nejvýš pět přidání za hodinu na dílo z jedné adresy. Adresa se neukládá do databáze.
  if (d === 1) {
    const o = await crypto.subtle.digest("SHA-256", new TextEncoder().encode((request.headers.get("cf-connecting-ip") || "") + id));
    const key = new Request(u.origin + "/api/hearts-limit/" + [...new Uint8Array(o)].map((b) => b.toString(16).padStart(2, "0")).join(""));
    const c = await caches.default.match(key), count = c ? Number(await c.text()) : 0;
    if (count >= 5) return J({ ok: false }, 429);
    waitUntil(caches.default.put(key, new Response(String(count + 1), { headers: { "cache-control": "max-age=3600" } })));
  }

  const r = await env.HEARTS.prepare("INSERT INTO hearts (id, n) VALUES (?1, MAX(0, ?2)) ON CONFLICT(id) DO UPDATE SET n = MAX(0, n + ?2) RETURNING n").bind(id, d).first();
  return J({ ok: true, n: r.n });
}
