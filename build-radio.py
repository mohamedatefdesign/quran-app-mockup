# -*- coding: utf-8 -*-
"""Build radio.html: desktop shell from times.html + mobile frame from home.html."""
import io
import re

PLAY = ('<svg class="i-play" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.2v13.6L19 12z"/></svg>'
        '<svg class="i-pause" viewBox="0 0 24 24" fill="currentColor"><rect x="7" y="5.4" width="3.6" height="13.2" rx="1.4"/><rect x="13.4" y="5.4" width="3.6" height="13.2" rx="1.4"/></svg>')

TV = [
    ('مكة', 'قناة القرآن الكريم', 'بث مباشر من مكة المكرمة', 'https://win.holol.com/live/quran/playlist.m3u8'),
    ('المدينة', 'قناة السنة النبوية', 'بث مباشر من المدينة المنورة', 'https://win.holol.com/live/sunnah/playlist.m3u8'),
]

RADIOS = [
    ('الإذاعة', 'إذاعة القرآن الكريم - السعودية', 'إذاعة · السعودية', 'https://stream.radiojar.com/0tpy1h0kxtzuv'),
    ('تفسير', 'المختصر في تفسير القرآن الكريم', 'إذاعة · تفسير', 'https://backup.qurango.net/radio/mukhtasartafsir'),
    ('الصباح', 'أذكار الصباح', 'إذاعة · أذكار', 'https://backup.qurango.net/radio/athkar_sabah'),
    ('المساء', 'أذكار المساء', 'إذاعة · أذكار', 'https://backup.qurango.net/radio/athkar_masa'),
    ('السكينة', 'آيات السكينة', 'إذاعة · رقية شرعية', 'https://backup.qurango.net/radio/sakeenah'),
    ('السيرة', 'المختصر في السيرة النبوية', 'إذاعة · سيرة', 'https://backup.qurango.net/radio/almukhtasar_fi_alsiyra'),
    ('الفتاوى', 'الفتاوى العامة', 'إذاعة · فتاوى', 'https://backup.qurango.net/radio/fatwa'),
    ('الشمائل', 'الشمائل المحمدية', 'إذاعة · حديث', 'https://backup.qurango.net/radio/shmaeel'),
    ('الرقية', 'الرقية الشرعية', 'إذاعة · رقية', 'https://backup.qurango.net/radio/roqiah'),
    ('تراتيل', 'تراتيل قصيرة متميزة', 'إذاعة · تلاوات', 'https://backup.qurango.net/radio/tarateel'),
]


def slice_block(s, start):
    tag = re.match(r'<([a-zA-Z0-9]+)', s[start:]).group(1)
    depth = 0
    for m in re.finditer(r'<(/?)%s\b[^>]*>' % tag, s[start:]):
        if m.group(1):
            depth -= 1
        elif not m.group(0).rstrip('>').endswith('/'):
            depth += 1
        if depth == 0:
            return start, start + m.end()
    raise RuntimeError('unbalanced ' + tag)


def row(tile, name, sub, stream, extra=''):
    return """        <div class="radio-row{extra}" data-stream="{stream}">
          <span class="radio-row-tile" aria-hidden="true">{tile}</span>
          <span class="radio-row-text"><b>{name}</b><span>{sub}</span></span>
          <button class="radio-row-play" type="button" aria-label="تشغيل {name}"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.2v13.6L19 12z"/></svg></button>
        </div>""".format(extra=extra, stream=stream, tile=tile, name=name, sub=sub)


DESK_MAIN = """<main class="desk-b-main">
    <header class="desk-b-head">
      <div class="desk-b-head-text">
        <h1>الراديو والقنوات</h1>
        <p>بث مباشر · بدون تسجيل · الصوت يكمّل وانت بتتنقل</p>
      </div>
      <div class="desk-b-head-actions">
        <div class="desk-seg"><span class="desk-seg-opt is-on">الكل</span><span class="desk-seg-opt">قنوات</span><span class="desk-seg-opt">إذاعات</span></div>
      </div>
    </header>

    <section class="desk-card is-gold radio-hero" data-live>
      <div class="radio-hero-top">
        <span class="live-badge"><i class="live-dot" aria-hidden="true"></i>بث مباشر</span>
        <span class="live-kind">قناة</span>
      </div>
      <div class="radio-hero-main">
        <span class="radio-tile" aria-hidden="true">مكة</span>
        <div class="radio-hero-text">
          <h2>قناة القرآن الكريم</h2>
          <p>بث مباشر من مكة المكرمة</p>
        </div>
        <button class="live-play radio-play is-playing" type="button" aria-pressed="true" aria-label="إيقاف البث">%s</button>
      </div>
      <div class="radio-wave" aria-hidden="true">%s</div>
      <div class="radio-hero-foot">
        <span>بيانات القنوات من مكتبة mp3quran</span>
        <span class="radio-hero-live"><bdi class="mock-num">00:00</bdi> · بث حي</span>
      </div>
    </section>

    <div class="radio-chans">
%s
    </div>

    <section class="desk-card radio-list radio-radios">
      <div class="radio-list-head"><h2>إذاعات مختارة</h2><span><bdi class="mock-num">10</bdi> إذاعة</span></div>
      <div class="radio-rows">
%s
      </div>
    </section>
  </main>""" % (PLAY,
               ''.join('<span></span>' for _ in range(64)),
               '\n'.join(row(*t, extra=' radio-chan') for t in TV),
               '\n'.join(row(*r) for r in RADIOS))

MOB_BODY = """<header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mock-greet">الراديو</h1>
          <p class="mock-hijri">بث مباشر · بدون تسجيل</p>
        </div>
        <span class="mock-icon-btn" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="11" cy="11" r="6.6"/><path d="M16 16l3.4 3.4"/></svg></span>
      </header>

      <section class="radio-hero mock-radio-hero" data-live>
        <div class="radio-hero-top">
          <span class="live-badge"><i class="live-dot" aria-hidden="true"></i>بث مباشر</span>
          <span class="live-kind">قناة</span>
        </div>
        <div class="radio-hero-main">
          <span class="radio-tile" aria-hidden="true">مكة</span>
          <div class="radio-hero-text">
            <h2>قناة القرآن الكريم</h2>
            <p>بث مباشر من مكة المكرمة</p>
          </div>
          <button class="live-play radio-play is-playing" type="button" aria-pressed="true" aria-label="إيقاف البث">%s</button>
        </div>
        <div class="radio-wave" aria-hidden="true">%s</div>
      </section>

      <div class="mob-sect"><span>قنوات مباشرة</span></div>
      <div class="radio-mob-list">
%s
      </div>
      <div class="mob-sect"><span>إذاعات مختارة</span></div>
      <div class="radio-mob-list">
%s
      </div>""" % (PLAY,
             ''.join('<span></span>' for _ in range(20)),
             '\n'.join(row(*t) for t in TV),
             '\n'.join(row(*r) for r in RADIOS))

# ---------- desktop ----------
s = io.open('times.html', encoding='utf-8').read()
st = s.index('<main class="desk-b-main">')
a, b = slice_block(s, st)
s = s[:a] + DESK_MAIN + s[b:]

# nav: الراديو active
s = s.replace('<span class="desk-nav-item is-active">', '<span class="desk-nav-item">')
i = s.index('الراديو</span>')
j = s.rfind('<span class="desk-nav-item">', 0, i)
s = s[:j] + '<span class="desk-nav-item is-active">' + s[j + len('<span class="desk-nav-item">'):]

# ---------- mobile ----------
frame_src = io.open('home.html', encoding='utf-8').read()
f0 = frame_src.index('<div class="mock-frame">')
fa, fb = slice_block(frame_src, f0)
frame = frame_src[fa:fb]

b0 = frame.index('<div class="mock-body">')
ba, bb = slice_block(frame, b0)
frame = frame[:ba] + '<div class="mock-body">\n      ' + MOB_BODY + '\n    </div>' + frame[bb:]

frame = frame.replace('class="mock-tab is-active"', 'class="mock-tab"')
m = re.search(r'<a class="mock-tab" href="[^"]*">(?:(?!</a>)[\s\S])*?المزيد(?:(?!</a>)[\s\S])*?</a>', frame)
assert m, 'more tab not found'
frame = frame[:m.start()] + m.group(0).replace('class="mock-tab"', 'class="mock-tab is-active"', 1) + frame[m.end():]

s = re.sub(r'<div class="m-only" id="m-app">[\s\S]*?\n</div>\n', '', s, count=1)
block = '<div class="m-only" id="m-app">\n%s\n</div>\n' % frame
if 'live.js' not in s:
    s = s.replace('</body>', '<script src="./src/ticker.js"></script>\n<script src="./src/live.js"></script>\n</body>', 1)
s = s.replace('</body>', block + '</body>', 1)
s = s.replace('<title>', '<title>', 1)
io.open('radio.html', 'w', encoding='utf-8').write(s)
print('radio.html', len(s), 'live-cards', s.count('data-live>'), 'mob', 'id="m-app"' in s)
