# -*- coding: utf-8 -*-
"""Replace the reciter card with the live channel card (mp3quran v4 data)."""
import io

PLAY = ('<svg class="i-play" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.2v13.6L19 12z"/></svg>'
        '<svg class="i-pause" viewBox="0 0 24 24" fill="currentColor"><rect x="7" y="5.4" width="3.6" height="13.2" rx="1.4"/><rect x="13.4" y="5.4" width="3.6" height="13.2" rx="1.4"/></svg>')


def card(mobile=False):
    cls = 'live-card mock-live' if mobile else 'live-card'
    return """<article class="{cls}" data-live>
            <a class="live-hit" href="radio.html" aria-label="افتح الراديو والقنوات"></a>
            <div class="live-head">
              <span class="live-badge"><i class="live-dot" aria-hidden="true"></i>بث مباشر</span>
              <span class="live-kind" data-live-kind>قناة</span>
            </div>
            <div class="live-main">
              <span class="live-tile" data-live-tile aria-hidden="true">مكة</span>
              <span class="live-text">
                <b class="live-name" data-live-name>قناة القرآن الكريم</b>
                <span class="live-sub" data-live-sub>بث مباشر من مكة المكرمة</span>
              </span>
              <button class="live-play" type="button" aria-pressed="false" aria-label="تشغيل البث">{play}</button>
            </div>
            <div class="live-switch" role="group" aria-label="القنوات">
              <button class="live-chip is-on" type="button" data-ch="makkah" aria-pressed="true">مكة</button>
              <button class="live-chip" type="button" data-ch="madinah" aria-pressed="false">المدينة</button>
              <button class="live-chip" type="button" data-ch="radio" aria-pressed="false">الإذاعة</button>
            </div>
          </article>""".replace('{cls}', cls).replace('{play}', PLAY)


def swap(path, mobile=False):
    s = io.open(path, encoding='utf-8').read()
    i = s.find('desk-reciter')
    st = s.rfind('<', 0, i)
    en = s.find('</a>', i) + 4
    old = s[st:en]
    assert 'reciter-play' in old, path
    s = s[:st] + card(mobile) + s[en:]
    io.open(path, 'w', encoding='utf-8').write(s)
    print(path, 'swapped', len(old), '->', len(card(mobile)))


swap('home.html', mobile=True)
swap('desk-b.html', mobile=False)

# compose.py should also carry live.js
p = 'compose.py'
s = io.open(p, encoding='utf-8').read()
old = "SCRIPT = '<script src=\"./src/ticker.js\"></script>\\n'"
new = "SCRIPT = '<script src=\"./src/ticker.js\"></script>\\n<script src=\"./src/live.js\"></script>\\n'"
if old in s and 'live.js' not in s:
    s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('compose.py patched')
else:
    print('compose.py already ok' if 'live.js' in s else 'compose.py pattern MISS')
