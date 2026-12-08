// LM Propel : les deux moments faits à la main (bandeau défilant avec pause, phrase qui se colore)
// et le simulateur de la page Tarifs. Le reste (menu, formulaire, survols, entrée) : system.js et motion.js.
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Bandeau défilant : un bouton pause, obligatoire pour tout ce qui bouge plus de 5 s
  document.querySelectorAll('.marquee').forEach(function (m) {
    var b = m.querySelector('.marquee__pause');
    if (!b) return;
    b.addEventListener('click', function () {
      var p = m.toggleAttribute('data-paused');
      b.setAttribute('aria-pressed', p);
      b.setAttribute('aria-label', p ? 'Relancer le défilement' : 'Mettre en pause le défilement');
      b.innerHTML = p
        ? '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 3l5 3-5 3z" fill="currentColor"/></svg>'
        : '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 3v6M8 3v6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>';
    });
  });

  // Phrase qui se colore mot à mot, liée au défilement de sa seule section
  var st = document.querySelector('.statement');
  if (st && !reduce) {
    var words = st.textContent.trim().split(/\s+/);
    st.setAttribute('aria-label', st.textContent.trim());
    st.innerHTML = words.map(function (w) { return '<span class="w" aria-hidden="true">' + w + '</span>'; }).join(' ');
    var spans = st.querySelectorAll('.w'), sec = st.closest('section');
    var tick = function () {
      var r = sec.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh * 0.9)));
      var n = Math.round(p * spans.length);
      spans.forEach(function (s, i) { s.classList.toggle('on', i < n); });
    };
    window.addEventListener('scroll', tick, { passive: true }); tick();
  }

  // Simulateur (page Tarifs)
  var sim = document.getElementById('sim');
  if (sim) {
    var eur = function (n) { return n.toLocaleString('fr-FR', { maximumFractionDigits: 2 }) + ' €'; };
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
      var off = document.getElementById('launch').checked ? Math.round(site / 2) : 0;
      if (off) lines.push(['Offre de lancement', -off]);
      if (+sub.value) lines.push(['1er mois ' + sub.dataset.name, +sub.value]);
      var total = site - off + opts + +sub.value;
      document.getElementById('sum').textContent = eur(total);
      lines.push(['Acompte à la signature (30 %)', Math.round(total * 30) / 100]);
      document.getElementById('lines').innerHTML = lines.map(function (l) {
        return '<dt>' + l[0] + '</dt><dd>' + (l[1] < 0 ? '−' + eur(-l[1]) : eur(l[1])) + '</dd>';
      }).join('');
    }
    calc();
  }
})();
