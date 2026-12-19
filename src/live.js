(function () {
  // Real channels from the mp3quran v4 catalogue (api.mp3quran.net/v4/tv and /v4/radios).
  var CHANNELS = {
    makkah: {
      name: 'قناة القرآن الكريم',
      sub: 'بث مباشر من مكة المكرمة',
      kind: 'قناة',
      tile: 'مكة',
      stream: 'https://win.holol.com/live/quran/playlist.m3u8'
    },
    madinah: {
      name: 'قناة السنة النبوية',
      sub: 'بث مباشر من المدينة المنورة',
      kind: 'قناة',
      tile: 'المدينة',
      stream: 'https://win.holol.com/live/sunnah/playlist.m3u8'
    },
    radio: {
      name: 'إذاعة القرآن الكريم',
      sub: 'إذاعة · السعودية',
      kind: 'إذاعة',
      tile: 'الإذاعة',
      stream: 'https://stream.radiojar.com/0tpy1h0kxtzuv'
    }
  };

  function setup(root) {
    var play = root.querySelector('.live-play');
    var name = root.querySelector('[data-live-name]');
    var sub = root.querySelector('[data-live-sub]');
    var kind = root.querySelector('[data-live-kind]');
    var tile = root.querySelector('[data-live-tile]');
    var chips = Array.prototype.slice.call(root.querySelectorAll('.live-chip'));
    if (!play || !name) return;

    function stop() {
      play.classList.remove('is-playing');
      play.setAttribute('aria-pressed', 'false');
      play.setAttribute('aria-label', 'تشغيل البث');
    }

    play.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      var on = play.classList.toggle('is-playing');
      play.setAttribute('aria-pressed', on ? 'true' : 'false');
      play.setAttribute('aria-label', on ? 'إيقاف البث' : 'تشغيل البث');
    });

    chips.forEach(function (chip) {
      chip.addEventListener('click', function (e) {
        e.preventDefault();
        e.stopPropagation();
        var data = CHANNELS[chip.getAttribute('data-ch')];
        if (!data) return;
        chips.forEach(function (c) {
          var on = c === chip;
          c.classList.toggle('is-on', on);
          c.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        name.textContent = data.name;
        sub.textContent = data.sub;
        if (kind) kind.textContent = data.kind;
        if (tile) tile.textContent = data.tile;
        root.setAttribute('data-stream', data.stream);
        stop();
      });
    });

    root.setAttribute('data-stream', CHANNELS.makkah.stream);
  }

  function boot() {
    Array.prototype.forEach.call(document.querySelectorAll('[data-live]'), setup);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
