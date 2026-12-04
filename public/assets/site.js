document.querySelectorAll('.yr').forEach(el => { el.textContent = new Date().getFullYear(); });

// Phone menu toggle
const toggle = document.querySelector('.menu-toggle');
if (toggle) {
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', open);
    document.getElementById('menu-links').classList.toggle('open', open);
  });
}

// Signup forms post to the Cloudflare function, which saves them to D1
document.querySelectorAll('form[data-form]').forEach(form => {
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const status = form.querySelector('.status');
    const button = form.querySelector('button[type=submit]');
    // At least one box must be ticked in each required checkbox group
    for (const g of form.querySelectorAll('.checks[data-required]')) {
      const ok = g.querySelector('input:checked');
      g.closest('fieldset')?.classList.toggle('invalid', !ok);
      if (!ok) { status.textContent = 'Please answer: ' + g.closest('fieldset').querySelector('legend').textContent; g.scrollIntoView({ block: 'center' }); return; }
    }
    const fd = new FormData(form);
    const data = { form: form.dataset.form };
    for (const key of new Set(fd.keys())) {
      const vals = fd.getAll(key);
      data[key] = form.querySelectorAll(`input[type=checkbox][name="${key}"]`).length ? vals : vals[0];
    }
    button.disabled = true;
    status.textContent = 'Sending…';
    try {
      const res = await fetch('/api/signup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error(res.status);
      form.reset();
      status.textContent = "Thanks! We've got your submission.";
    } catch {
      status.textContent = 'Something went wrong. Please email info@balancehockeyclub.com.';
    } finally {
      button.disabled = false;
    }
  });
});
