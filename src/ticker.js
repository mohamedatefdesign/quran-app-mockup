(function () {
  var HOLD = 7500;   // how long each hadith stays on screen
  var SLIDE = 900;   // how long the move itself takes

  function setup(root) {
    var track = root.querySelector('.ticker-track');
    if (!track) return;
    var items = Array.prototype.slice.call(track.children);
    if (!items.length) return;

    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduced || items.length < 2) {
      items.forEach(function (el, n) { if (n > 0) el.style.display = 'none'; });
      root.classList.add('is-static');
      return;
    }

    var clone = items[0].cloneNode(true);
    clone.setAttribute('aria-hidden', 'true');
    track.appendChild(clone);

    var index = 0;
    var paused = false;
    var timer = null;

    function paint(animate) {
      track.style.transition = animate ? 'transform ' + SLIDE + 'ms cubic-bezier(0.4, 0, 0.2, 1)' : 'none';
      track.style.transform = 'translateY(-' + (index * 100) + '%)';
    }

    function schedule() {
      clearTimeout(timer);
      if (paused) return;
      timer = setTimeout(step, HOLD);
    }

    function step() {
      index += 1;
      paint(true);
      if (index === items.length) {
        // the clone has landed: hop back to the real first one with no transition, so there is no seam
        setTimeout(function () { index = 0; paint(false); schedule(); }, SLIDE + 40);
      } else {
        schedule();
      }
    }

    function pause() { paused = true; clearTimeout(timer); root.classList.add('is-paused'); }
    function resume() { if (!paused) return; paused = false; root.classList.remove('is-paused'); schedule(); }

    root.addEventListener('pointerenter', pause);
    root.addEventListener('pointerleave', resume);
    root.addEventListener('focusin', pause);
    root.addEventListener('focusout', resume);
    root.addEventListener('click', function (e) {
      e.preventDefault();
      if (paused) { resume(); } else { pause(); }
    });

    paint(false);
    schedule();
  }

  function boot() {
    Array.prototype.forEach.call(document.querySelectorAll('[data-ticker]'), setup);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
