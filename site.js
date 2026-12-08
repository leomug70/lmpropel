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
    var done = document.getElementById('done');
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
      location.href = 'mailto:contact@lmpropel.fr?subject=' + encodeURIComponent('Demande de devis – ' + form.nom.value) + '&body=' + encodeURIComponent(body);
      form.hidden = true; done.classList.add('show'); done.focus();
    });
    document.getElementById('edit').addEventListener('click', function () { done.classList.remove('show'); form.hidden = false; form.nom.focus(); });
  }
})();
