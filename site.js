// Envoi des formulaires : validation et anti-spam côté serveur (/api/envoi), puis transmission par e-mail.
function lmSend(data) {
  return fetch('/api/envoi', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
    .then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { d.status = r.status; d.ok = r.ok && d.ok; return d; }); })
    .catch(function () { return { ok: false, status: 0 }; });
}

(function () {
  // Menu mobile
  var burger = document.querySelector('.burger'), nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); burger.setAttribute('aria-expanded', false); burger.focus(); }
    });
  }

  var eur = function (n) { return n.toLocaleString('fr-FR', { maximumFractionDigits: 2 }) + ' €'; };

  // Abonnements : au mois / à l'année
  document.querySelectorAll('.period button').forEach(function (b) {
    b.addEventListener('click', function () {
      var p = b.dataset.period;
      document.querySelectorAll('.period button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      document.querySelectorAll('[data-m]').forEach(function (el) { el.textContent = el.dataset[p]; });
    });
  });

  // Simulateur
  var sim = document.getElementById('sim');
  if (sim) {
    var pages = 0, out = document.getElementById('pages');
    sim.querySelectorAll('[data-step]').forEach(function (b) {
      b.addEventListener('click', function () { pages = Math.max(0, Math.min(20, pages + +b.dataset.step)); out.textContent = pages; calc(); });
    });
    sim.addEventListener('change', calc);
    function calc() {
      var base = sim.querySelector('[name=base]:checked'), sub = sim.querySelector('[name=sub]:checked');
      var lines = [[base.dataset.name, +base.value]];
      if (pages) lines.push([pages + (pages > 1 ? ' pages' : ' page') + ' en plus', pages * 50]);
      var site = +base.value + pages * 50, opts = 0;
      sim.querySelectorAll('[name=opt]:checked').forEach(function (o) { lines.push([o.dataset.name, +o.value]); opts += +o.value; });
      var launch = document.getElementById('launch').checked, off = launch ? Math.round(site / 2) : 0;
      if (off) lines.push(['Offre de lancement', -off]);
      if (+sub.value) lines.push(['1er mois ' + sub.dataset.name, +sub.value]);
      var total = site - off + opts + +sub.value;
      document.getElementById('sum').textContent = eur(total);
      document.getElementById('was').textContent = off ? 'au lieu de ' + eur(total + off) : '';
      var sv = document.getElementById('saved'); if (sv) sv.textContent = off ? 'Vous économisez ' + eur(off) + ' avec l\'offre de lancement' : '';
      lines.push(['Acompte à la signature (30 %)', Math.round(total * 30) / 100]);
      document.getElementById('lines').innerHTML = lines.map(function (l) {
        return '<dt>' + l[0] + '</dt><dd>' + (l[1] < 0 ? '−' + eur(-l[1]) : eur(l[1])) + '</dd>';
      }).join('');
      var f = base.value === '690' ? 'automatisation' : 'vitrine';
      var note = lines.slice(0, -1).map(function (l) { return l[0]; }).join(', ') + ' : estimation ' + eur(total);
      document.getElementById('sim-cta').href = '/contact?formule=' + (launch ? 'lancement' : f) + '&estimation=' + encodeURIComponent(note);
    }
    calc();
  }

  // Formulaire de contact : prépare un e-mail dans la messagerie du visiteur
  var form = document.getElementById('devis');
  if (form) {
    var q = new URLSearchParams(location.search);
    if (q.get('formule')) form.formule.value = q.get('formule');
    if (q.get('estimation')) form.msg.value = 'Mon estimation sur le site : ' + q.get('estimation') + '\n\n';
    var done = document.getElementById('done'), started = Date.now();
    form.addEventListener('input', function (e) { var fl = e.target.closest('.field.bad'); if (fl) { fl.classList.remove('bad'); e.target.setAttribute('aria-invalid', 'false'); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      [['nom', function (v) { return v.trim().length > 1; }], ['email', function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()); }], ['msg', function (v) { return v.trim().length > 4; }]].forEach(function (c) {
        var el = form[c[0]], good = c[1](el.value);
        el.closest('.field').classList.toggle('bad', !good);
        el.setAttribute('aria-invalid', !good);
        if (!good && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      var f = form.formule.options[form.formule.selectedIndex].text;
      var body = 'Nom : ' + form.nom.value + '\nE-mail : ' + form.email.value + '\nTéléphone : ' + (form.tel.value || 'non indiqué') +
        '\nVous êtes : ' + form.type.value + '\nCe qui m\'intéresse : ' + f + '\n\n' + form.msg.value;
      var btn = form.querySelector('[type=submit]'), label = btn.textContent, ferr = document.getElementById('form-err');
      ferr.textContent = '';
      btn.disabled = true; btn.textContent = 'Envoi en cours…';
      var mailto = 'mailto:contact@lmpropel.fr?subject=' + encodeURIComponent('Demande de devis – ' + form.nom.value) + '&body=' + encodeURIComponent(body);
      function sent(real) {
        if (real) {
          done.querySelector('h3').textContent = 'Merci, votre demande est envoyée';
          done.querySelector('p').innerHTML = 'Je vous réponds sous 24 h à <b></b>. Un souci ? Écrivez à <a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a>.';
          done.querySelector('p b').textContent = form.email.value;
        }
        form.hidden = true; done.classList.add('show'); done.focus();
      }
      lmSend({ kind: 'devis', site: form.site.value, t: Date.now() - started, nom: form.nom.value, email: form.email.value, telephone: form.tel.value, structure: form.type.value, interet: f, message: form.msg.value })
        .then(function (r) {
          if (r.ok) return sent(true);
          if (r.errors) {
            var first = null;
            Object.keys(r.errors).forEach(function (k) {
              var el = form[k]; if (!el) return;
              var fl = el.closest('.field'); fl.classList.add('bad'); fl.querySelector('.err').textContent = r.errors[k];
              el.setAttribute('aria-invalid', 'true'); if (!first) first = el;
            });
            if (first) first.focus();
            return;
          }
          if (r.status === 429) { ferr.textContent = r.error; return; }
          location.href = mailto; sent(false);
        })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
    document.getElementById('edit').addEventListener('click', function () { done.classList.remove('show'); form.hidden = false; form.nom.focus(); });
  }
})();

// Animations : apparitions, compteurs, en-tête
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var top = document.querySelector('.top');
  var onScroll = function () { top && top.classList.toggle('small', window.scrollY > 40); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  document.querySelectorAll('.steps li').forEach(function (li, i) { li.style.setProperty('--i', i); });
  var groups = ['.rows > div', '.demo', '.plan', '.opt', '.faq details', '.for > div', '.case', '.subs > div', '.stats > div', '.facts-list', '.prose p', '.ways', '#devis', '.legal > *', '.table-wrap', '.sim > div', '.anim', '.pack'];
  groups.forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) {
      var sib = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.classList.add('rv'); el.style.setProperty('--d', (Math.min(sib, 6) * 0.07) + 's');
    });
  });
  var targets = document.querySelectorAll('.rv, .head, .steps, .launch, [data-count]');
  if (reduce || !('IntersectionObserver' in window)) { targets.forEach(function (t) { t.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target; el.classList.add('in'); io.unobserve(el);
      if (el.dataset.count) count(el);
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
  targets.forEach(function (t) { io.observe(t); });

  function count(el) {
    var end = +el.dataset.count, suf = el.dataset.suffix || '', t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('fr-FR') + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
})();

// « Vous êtes » : onglets accessibles (clic, flèches du clavier)
(function () {
  var list = document.querySelector('.for-tabs');
  if (!list) return;
  var tabs = Array.prototype.slice.call(list.querySelectorAll('[role=tab]'));
  function show(t, focus) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) t.focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { show(t); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { e.preventDefault(); show(tabs[(i + d + tabs.length) % tabs.length], true); }
    });
  });
})();

// Boutique : la fiche produit s'ouvre au clic, la commande pré-remplit le formulaire de contact
(function () {
  document.querySelectorAll('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = document.getElementById(b.dataset.open);
      if (d && d.showModal) { d.showModal(); d.querySelector('.p-close').focus(); }
    });
  });
  document.querySelectorAll('.p-dialog').forEach(function (d) {
    d.querySelector('[data-close]').addEventListener('click', function () { d.close(); });
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
    var buy = d.querySelector('.p-buy');
    var upd = function () {
      var o = d.querySelector('input[type=radio]:checked');
      var what = o ? o.value : buy.dataset.product;
      var f = d.id === 'p-devis' ? 'devis' : 'logo';
      buy.href = '/contact?formule=' + f + '&produit=' + encodeURIComponent(what);
    };
    d.addEventListener('change', upd); upd();
  });
})();

// Formulaire de contact : une commande venue de la boutique est déjà écrite
(function () {
  var f = document.getElementById('devis');
  var q = new URLSearchParams(location.search).get('produit');
  if (f && q && !f.msg.value) f.msg.value = 'Je souhaite commander : ' + q + '.\n\n';
})();

// Thème sombre : un bouton dans l'en-tête, le choix est retenu sur cet appareil
(function () {
  var root = document.documentElement, btn = document.querySelector('.theme-btn');
  if (!btn) return;
  function sync() {
    var dark = root.getAttribute('data-theme') === 'dark';
    btn.setAttribute('aria-pressed', dark);
    btn.setAttribute('aria-label', dark ? 'Activer le thème clair' : 'Activer le thème sombre');
  }
  btn.addEventListener('click', function () {
    var dark = root.getAttribute('data-theme') !== 'dark';
    if (dark) root.setAttribute('data-theme', 'dark'); else root.removeAttribute('data-theme');
    try { localStorage.setItem('lm-theme', dark ? 'dark' : 'light'); } catch (e) {}
    sync();
  });
  sync();
})();


// Bandeau de l'offre de lancement : masquable, retenu pour la visite
(function () {
  var p = document.getElementById('promo');
  if (!p) return;
  try { if (sessionStorage.getItem('lm-promo') === 'off') p.hidden = true; } catch (e) {}
  if (location.pathname.indexOf('/contact') === 0) p.hidden = true;
  p.querySelector('.promo-x').addEventListener('click', function () {
    p.hidden = true; try { sessionStorage.setItem('lm-promo', 'off'); } catch (e) {}
  });
})();

// Conseils par e-mail (pied de page)
(function () {
  var f = document.getElementById('news');
  if (!f) return;
  var msg = f.querySelector('.news-msg'), started = Date.now();
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = f.email.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) { msg.textContent = 'Écrivez une adresse e-mail valide, par exemple nom@domaine.fr.'; f.email.focus(); return; }
    msg.textContent = 'Inscription en cours…';
    lmSend({ kind: 'news', site: f.site.value, t: Date.now() - started, email: v, page: location.pathname }).then(function (r) {
      if (r.ok) { msg.textContent = 'C\'est noté : vous recevrez un conseil par mois.'; f.email.value = ''; return; }
      msg.textContent = (r.errors && r.errors.email) || r.error || 'L\'inscription n\'a pas pu partir. Écrivez « conseils » à contact@lmpropel.fr.';
    });
  });
})();

// Comparateur des offres (page Offres)
(function () {
  var form = document.getElementById('cmp');
  if (!form) return;
  var out = document.getElementById('cmp-cols');
  var NEEDS = { resa: 'Réservation ou rendez-vous en ligne', insc: 'Inscriptions et paiements en ligne', sheets: 'Demandes rangées dans Google Sheets', mails: 'E-mails de confirmation automatiques' };
  var OFFERS = [
    { id: 'vitrine', name: 'Site vitrine', base: 490, launch: 245, delay: '1 à 2 semaines', plus: ['Jusqu\'à 5 pages, textes rédigés', 'Plan d\'accès, bouton d\'appel, formulaire'],
      cover: function (n) { var o = []; if (n.resa) o.push(['Réservation en ligne', 150]); if (n.insc) o.push(['Inscriptions et paiements', 150]);
        return { opts: o, missing: [n.sheets && 'sheets', n.mails && 'mails'].filter(Boolean) }; } },
    { id: 'automatisation', name: 'Site + Automatisation', base: 690, launch: 345, delay: '2 à 3 semaines', plus: ['Tout le Site vitrine', 'Une automatisation au choix, e-mails automatiques'],
      cover: function (n) { var o = []; if (n.resa && n.insc) o.push(['Deuxième automatisation', 150]); return { opts: o, missing: [] }; } },
    { id: 'club', name: 'Pack Club et association', base: 690, launch: 345, delay: '2 à 3 semaines', club: true, plus: ['Équipes, calendrier, actualités, partenaires', 'Inscriptions et cotisations en ligne, rangées dans Google Sheets'],
      cover: function (n) { var o = []; if (n.resa) o.push(['Réservation en ligne', 150]); return { opts: o, missing: [] }; } }
  ];
  var eur = function (n) { return n.toLocaleString('fr-FR') + ' €'; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function render() {
    var n = {}; form.querySelectorAll('[name=need]').forEach(function (c) { n[c.value] = c.checked; });
    var who = form.querySelector('[name=who]:checked').value;
    var sub = +form.querySelector('[name=csub]:checked').value;
    var launch = document.getElementById('cmp-launch').checked;
    var list = OFFERS.filter(function (o) { return !o.club || who === 'club'; }).map(function (o) {
      var c = o.cover(n), base = launch ? o.launch : o.base;
      var total = base + c.opts.reduce(function (s, x) { return s + x[1]; }, 0);
      return { o: o, c: c, base: base, total: total };
    });
    var full = list.filter(function (x) { return !x.c.missing.length; });
    var pool = full.length ? full : list;
    var best = pool.reduce(function (a, b) { return b.total < a.total || (b.total === a.total && b.o.club && who === 'club') ? b : a; });
    var picked = Object.keys(NEEDS).filter(function (k) { return n[k]; });
    out.className = 'cmp-cols n' + list.length;
    out.innerHTML = list.map(function (x) {
      var o = x.o, rec = x === best;
      var rows = '<li><span>' + o.name + '</span><b>' + eur(x.base) + '</b></li>' + x.c.opts.map(function (p) { return '<li><span>' + esc(p[0]) + '</span><b>+ ' + eur(p[1]) + '</b></li>'; }).join('');
      var cov = picked.length ? picked.map(function (k) { var no = x.c.missing.indexOf(k) > -1; return '<li class="' + (no ? 'no' : 'ok') + '">' + (no ? 'Pas disponible : ' : '') + NEEDS[k] + '</li>'; }).join('')
        : o.plus.map(function (t) { return '<li class="ok">' + t + '</li>'; }).join('');
      var note = 'Formule : ' + o.name + (launch ? ' (offre de lancement)' : '') + (picked.length ? ', besoins : ' + picked.map(function (k) { return NEEDS[k].toLowerCase(); }).join(', ') : '') + ', ' + eur(x.total) + ' de création' + (sub ? ', puis ' + sub + ' € par mois' : ', sans abonnement');
      return '<article class="cmp-col' + (rec ? ' rec' : '') + '">' + (rec ? '<p class="cmp-badge">' + (full.length ? 'Le plus adapté' : 'Le plus proche') + '</p>' : '') +
        '<h3>' + o.name + '</h3><p class="cmp-total">' + eur(x.total) + '<small>à payer une fois</small></p>' +
        (launch ? '<p class="cmp-was">au lieu de ' + eur(x.total - x.base + o.base) + '</p>' : '') +
        '<ul class="cmp-lines">' + rows + '</ul><ul class="cmp-cov">' + cov + '</ul>' +
        '<p class="cmp-after">Ensuite : ' + (sub ? sub + ' € par mois' : 'sans abonnement, 35 € l\'heure par modification') + '<br>En ligne en ' + o.delay + '</p>' +
        '<a class="btn ' + (rec ? 'btn-orange' : 'btn-ghost') + '" href="/contact?formule=' + (launch ? 'lancement' : o.id) + '&estimation=' + encodeURIComponent(note) + '">Demander ce devis</a></article>';
    }).join('');
  }
  form.addEventListener('change', render);
  render();
})();
