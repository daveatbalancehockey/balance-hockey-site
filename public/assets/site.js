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
    const data = Object.fromEntries(new FormData(form));
    data.form = form.dataset.form;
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
