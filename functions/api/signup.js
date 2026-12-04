// POST /api/signup  — saves a form submission to the D1 database bound as DB
const FORMS = new Set(['mailing_list', 'coach_application']);
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export async function onRequestPost({ request, env }) {
  let body;
  try {
    body = await request.json();
  } catch {
    return json({ error: 'Invalid JSON' }, 400);
  }

  const { form, first_name, last_name, email, phone, website, ...rest } = body;
  // Hidden honeypot field: bots fill it, people don't
  if (website) return json({ ok: true });
  if (!FORMS.has(form)) return json({ error: 'Unknown form' }, 400);
  if (!email || !EMAIL.test(email)) return json({ error: 'Valid email required' }, 400);

  const clip = (v, n = 200) => (v == null ? null : String(v).slice(0, n));
  await env.DB.prepare(
    'INSERT INTO signups (form, first_name, last_name, email, phone, data) VALUES (?, ?, ?, ?, ?, ?)'
  )
    .bind(form, clip(first_name), clip(last_name), clip(email), clip(phone, 40), JSON.stringify(rest).slice(0, 10000))
    .run();

  return json({ ok: true });
}

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json' } });
