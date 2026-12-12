// OPTIONAL free-LLM proxy for the New Spark Support Bot — Cloudflare Worker (free plan).
// The widget works 100% without this. Use it only if a client wants AI phrasing for
// questions the FAQ engine couldn't match confidently.
//
// Setup (no key is shipped in this repo):
//   1. Create a free Gemini API key in Google AI Studio (the CLIENT's or your own Google account).
//   2. Cloudflare dashboard → Workers → Create → paste this file.
//   3. Settings → Variables → add secret GEMINI_API_KEY, and ALLOWED_ORIGINS = "https://client-site.com,https://www.client-site.com".
//   4. In config.json: "llm": { "enabled": true, "endpoint": "https://<your-worker>.workers.dev" }
// Free tiers have rate limits and can change; check current model names/limits in Google AI Studio.

const MODEL = 'gemini-2.0-flash'; // change to whatever free-tier model is current

export default {
  async fetch(req, env) {
    const origin = req.headers.get('Origin') || '';
    const allowed = (env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim()).filter(Boolean);
    const cors = { 'Access-Control-Allow-Origin': allowed.includes(origin) ? origin : 'null', 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Vary': 'Origin' };
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors });
    if (req.method !== 'POST' || !allowed.includes(origin)) return new Response('forbidden', { status: 403, headers: cors });
    let body; try { body = await req.json(); } catch { return new Response('bad json', { status: 400, headers: cors }); }
    const q = String(body.question || '').slice(0, 300);
    const lang = body.lang === 'fa' ? 'Persian (Farsi)' : 'English';
    const ctx = (body.context || []).slice(0, 3).map((c, i) => `FAQ ${i + 1}\nQ: ${String(c.q).slice(0, 300)}\nA: ${String(c.a).slice(0, 1200)}`).join('\n\n');
    const prompt = `You are a customer-support assistant. Answer ONLY using the FAQ below, in ${lang}, in at most 3 short sentences. ` +
      `If the FAQ does not contain the answer, reply exactly NO_ANSWER.\n\n${ctx}\n\nCustomer question: ${q}`;
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent?key=${env.GEMINI_API_KEY}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }], generationConfig: { temperature: 0.2, maxOutputTokens: 300 } })
    });
    if (!r.ok) return Response.json({ answer: 'NO_ANSWER' }, { headers: cors });
    const j = await r.json();
    const answer = j?.candidates?.[0]?.content?.parts?.[0]?.text?.trim() || 'NO_ANSWER';
    return Response.json({ answer }, { headers: cors });
  }
};
