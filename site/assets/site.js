/* Qyzen AI website: theme toggle, mobile menu and the beta sign-up form. No dependencies. */
(function () {
  'use strict';
  var root = document.querySelector('[data-qz3-root]');
  var html = document.documentElement;
  if (!root) return;

  /* ---- theme: the page picks its first theme in a tiny inline script; this handles the toggle and remembers the choice */
  function applyTheme(t) {
    root.setAttribute('data-theme', t);
    html.classList.toggle('qz-light', t === 'light');
    try { localStorage.setItem('qz-theme', t); } catch (e) { /* private mode: the choice just is not remembered */ }
  }
  /* ---- mobile menu */
  var menu = document.getElementById('mobile-menu');
  var menuBtn = document.querySelector('[data-action="menu"]');
  function setMenu(open) {
    if (!menu) return;
    menu.hidden = !open;
    if (menuBtn) menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('[data-action]');
    if (!el) return;
    var action = el.getAttribute('data-action');
    if (action === 'theme') {
      applyTheme(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
    } else if (action === 'menu') {
      setMenu(menu ? menu.hidden : false);
    } else if (action === 'close-menu') {
      setMenu(false);
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  window.addEventListener('resize', function () { if (window.innerWidth > 900) setMenu(false); });

  /* ---- beta sign-up form (a Netlify form: the submission appears under Forms in the Netlify dashboard) */
  var form = document.querySelector('[data-beta-form]');
  if (!form) return;
  var idle = document.querySelector('[data-if="form-idle"]');
  var done = document.querySelector('[data-if="form-done"]');
  var errBox = form.querySelector('[data-if="form-error"]');
  var serverBox = form.querySelector('[data-if="form-server"]');
  var submitBtn = form.querySelector('[data-submit]');
  var emailInput = form.querySelector('input[name="email"]');
  var shown = form.querySelector('[data-submitted-email]');
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function show(el, on) { if (el) el.hidden = !on; }
  function setError(on) {
    show(errBox, on);
    if (on) { form.setAttribute('data-state', 'error'); emailInput.setAttribute('aria-invalid', 'true'); }
    else { form.removeAttribute('data-state'); emailInput.removeAttribute('aria-invalid'); }
  }
  emailInput.addEventListener('input', function () { if (errBox && !errBox.hidden) setError(false); });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var email = emailInput.value.trim();
    show(serverBox, false);
    if (!EMAIL_RE.test(email)) { setError(true); emailInput.focus(); return; }
    setError(false);
    function finish() {
      if (shown) shown.textContent = email;
      show(idle, false);
      show(done, true);
    }
    var data = new URLSearchParams(new FormData(form));
    if (data.get('bot-field')) { finish(); return; } /* a bot filled the hidden field: pretend it worked, send nothing */
    submitBtn.disabled = true;
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data.toString() })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        finish();
      })
      .catch(function () {
        submitBtn.disabled = false;
        show(serverBox, true);
      });
  });
})();
