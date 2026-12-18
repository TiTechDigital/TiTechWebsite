/* Contact form with Resend API integration
   Handles form submission via serverless function instead of mailto */
(() => {
  'use strict';

  // Cloudflare Turnstile: the site key is not written in this file. The page asks /api/turnstile, which answers with the key only when both
  // TURNSTILE_SITE_KEY and TURNSTILE_SECRET_KEY are set on Vercel. No key = the captcha is off and the form works as before.
  let TURNSTILE_SITE_KEY = '';
  const configReady = fetch('/api/turnstile', { cache: 'no-store' })
    .then((r) => (r.ok ? r.json() : {}))
    .then((j) => { TURNSTILE_SITE_KEY = typeof j.siteKey === 'string' ? j.siteKey : ''; })
    .catch(() => { TURNSTILE_SITE_KEY = ''; });

  // Loads the Turnstile script once, only if a key is set.
  let turnstileReady = null;
  const loadTurnstile = () => {
    if (!TURNSTILE_SITE_KEY) return Promise.resolve(false);
    if (window.turnstile) return Promise.resolve(true);
    if (!turnstileReady) {
      turnstileReady = new Promise((resolve) => {
        const script = document.createElement('script');
        script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
        script.async = true;
        script.onload = () => resolve(true);
        script.onerror = () => resolve(false);
        document.head.appendChild(script);
      });
    }
    return turnstileReady;
  };

  // Select all contact forms (homepage and dedicated contact pages)
  const forms = document.querySelectorAll('.contact__form, form[data-mailto-form]');

  forms.forEach(form => {
    const statusElement = form.querySelector('.contact__status, .form__status');
    const submitButton = form.querySelector('button[type="submit"]');
    const language = document.documentElement.lang === 'en' ? 'en' : 'it';

    // Messages
    const messages = {
      it: {
        captcha: 'Il controllo di sicurezza non è ancora pronto. Attendi un istante e riprova, oppure scrivi a info@titechdigital.it.',
        sending: 'Invio in corso...',
        success: 'Richiesta ricevuta.',
        error: 'Scrivi a info@titechdigital.it per inviare la richiesta.',
        incomplete: 'Inserisci il nome, un indirizzo email valido e una descrizione del progetto.',
        invalidEmail: 'Inserisci un indirizzo email valido.'
      },
      en: {
        captcha: 'The security check is not ready yet. Wait a moment and try again, or email info@titechdigital.it.',
        sending: 'Sending...',
        success: 'Enquiry received.',
        error: 'Email info@titechdigital.it to send your enquiry.',
        incomplete: 'Please fill in your name, email and message: those are the three fields we need in order to reply.',
        invalidEmail: 'Please enter a valid email address.'
      }
    };

    // A form can carry its own wording (data-msg-*), so the Italian and English
    // contact pages keep their own sentences without a branch in this file.
    const msg = Object.assign({}, messages[language]);
    if (form.dataset.msgIncomplete) msg.incomplete = form.dataset.msgIncomplete;
    if (form.dataset.msgInvalid) msg.invalidEmail = form.dataset.msgInvalid;
    if (form.dataset.msgSuccess) msg.success = form.dataset.msgSuccess;
    if (form.dataset.msgError) msg.error = form.dataset.msgError;

    // Links from the product sites preselect the product and the request: /contatti/?per=hr&cosa=demo
    try {
      const q = new URLSearchParams(window.location.search);
      [['prodotto', q.get('per')], ['richiesta', q.get('cosa')]].forEach(([n, v]) => {
        if (!v) return;
        const r = form.querySelector('input[name="' + n + '"][value="' + String(v).replace(/[^a-z-]/g, '') + '"]');
        if (r) r.checked = true;
      });
    } catch (e) { /* old browsers: nothing preselected */ }

    // Bot traps: a hidden field a person never sees, and the time the form has been open.
    const openedAt = Date.now();
    const trap = document.createElement('input');
    trap.type = 'text'; trap.name = 'website'; trap.tabIndex = -1; trap.autocomplete = 'off';
    trap.setAttribute('aria-hidden', 'true');
    trap.style.cssText = 'position:absolute;left:-9999px;width:1px;height:1px;opacity:0;';
    form.appendChild(trap);

    // Captcha (only when a site key is set): an invisible check that gives one token per submission.
    let captchaToken = '';
    let captchaId = null;
    configReady.then(() => {
      if (!TURNSTILE_SITE_KEY) return;
      const holder = document.createElement('div');
      holder.className = 'contact__captcha';
      if (submitButton && submitButton.parentNode) submitButton.parentNode.insertBefore(holder, submitButton);
      else form.appendChild(holder);
      loadTurnstile().then((ok) => {
        if (!ok || !window.turnstile) return;
        captchaId = window.turnstile.render(holder, {
          sitekey: TURNSTILE_SITE_KEY, action: 'contact', appearance: 'interaction-only', language: language,
          callback: (token) => { captchaToken = token; },
          'expired-callback': () => { captchaToken = ''; },
          'error-callback': () => { captchaToken = ''; }
        });
      });
    });

    // Update status message
    const updateStatus = (message, state = '') => {
      if (!statusElement) return;
      statusElement.textContent = message;
      statusElement.dataset.state = state;
      
      // Also update aria-live for accessibility
      if (state === 'error') {
        statusElement.setAttribute('role', 'alert');
      } else {
        statusElement.setAttribute('role', 'status');
      }
    };

    // Validate email
    const isValidEmail = (email) => {
      const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      return regex.test(email);
    };

    // Handle form submission
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      await configReady; // the captcha setting is known before we decide anything

      // Get form data
      const formData = new FormData(form);
      // Home pages use name/message/company, the contact pages nome/messaggio/azienda.
      const pick = (...keys) => {
        for (const key of keys) {
          const value = formData.get(key);
          if (value && String(value).trim()) return String(value).trim();
        }
        return '';
      };
      const name = pick('name', 'nome');
      const email = pick('email');
      const message = pick('message', 'messaggio');
      const phone = pick('phone', 'telefono');
      const company = pick('company', 'azienda');
      // Product and kind of request chosen with the chips (contact pages): sent as one line, e.g. "TiTech HR · Una demo".
      const chosen = ['prodotto', 'richiesta'].map((n) => {
        const r = form.querySelector('input[name="' + n + '"]:checked');
        return r ? (r.dataset.label || r.value) : '';
      }).filter(Boolean).join(' · ');
      const service = chosen || pick('topic', 'service');

      // Validate required fields
      if (!name || !email || !message) {
        updateStatus(msg.incomplete, 'error');
        return;
      }

      // Validate email format
      if (!isValidEmail(email)) {
        updateStatus(msg.invalidEmail, 'error');
        return;
      }

      // The contact pages carry a privacy consent box: it has to be ticked.
      const consent = form.querySelector('input[name="consenso"]');
      if (consent && !consent.checked) {
        updateStatus(msg.invalidEmail, 'error');
        return;
      }

      // The captcha is on but no token yet (still loading, blocked, or failed): say so instead of sending a request that will be refused.
      if (TURNSTILE_SITE_KEY && !captchaToken) {
        updateStatus(msg.captcha, 'error');
        return;
      }

      // Disable submit button and show sending state
      if (submitButton) {
        submitButton.disabled = true;
        submitButton.setAttribute('aria-busy', 'true');
      }
      updateStatus(msg.sending, 'sending');

      // Collect attribution data if available
      const attr = window.titechAttribution || {};
      const attribution = {
        source: attr.source,
        medium: attr.medium,
        campaign: attr.campaign,
        landing: attr.landing,
        referrer: attr.referrer
      };

      // Prepare payload
      const payload = {
        name,
        email,
        message,
        phone,
        company,
        service,
        language,
        attribution,
        website: trap.value,
        elapsed: Date.now() - openedAt,
        turnstileToken: captchaToken
      };

      try {
        // Send to API
        const response = await fetch('/api/send-email', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (response.ok) {
          // Success
          updateStatus(msg.success, 'ok');
          
          // Reset form after successful submission
          form.reset();

          // Track conversion for any active A/B test
          if (window.titechExperimentConvert) {
            Object.keys((window.titechExperiments || {}).assignments || {}).forEach(name => {
              window.titechExperimentConvert(name);
            });
          }

          // Dispatch custom event for analytics
          document.dispatchEvent(new CustomEvent('titech:contact-submit', { 
            detail: { 
              form: form.classList.contains('contact__form') ? 'contact_homepage' : 'contact_page',
              method: 'api'
            } 
          }));

        } else {
          // Server returned an error
          updateStatus(data.error || msg.error, 'error');
        }

      } catch (error) {
        // Network or other error
        console.error('Form submission error:', error);
        updateStatus(msg.error, 'error');

      } finally {
        // A captcha token works once: ask for a new one for the next submission
        if (captchaId !== null && window.turnstile) { captchaToken = ''; window.turnstile.reset(captchaId); }
        // Re-enable submit button
        if (submitButton) {
          submitButton.disabled = false;
          submitButton.removeAttribute('aria-busy');
        }
      }
    });
  });
})();
