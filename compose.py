# -*- coding: utf-8 -*-
import io, re


def mob_from_page(f):
    s = io.open(f, encoding='utf-8').read()
    a = s.index('<div class="mock-frame">')
    b = s.rindex('</div>', 0, s.index('</body>')) + 6
    return s[a:b]


def mob_from_src(f):
    return io.open(f, encoding='utf-8').read().strip()


pairs = [
    ('desk-b.html', mob_from_page('home.html')),
    ('wird.html', mob_from_page('sheet.html')),
    ('times.html', mob_from_src('src/mob-times.html')),
    ('quran.html', mob_from_src('src/mob-quran.html')),
    ('friday.html', mob_from_src('src/mob-friday.html')),
    ('ramadan.html', mob_from_src('src/mob-ramadan.html')),
]

SCRIPT = '<script src="./src/ticker.js"></script>\n<script src="./src/live.js"></script>\n'

for target, frag in pairs:
    s = io.open(target, encoding='utf-8').read()

    # drop a previous mobile block (it always ends with a newline + </div>)
    s = re.sub(r'\n?<div class="m-only" id="m-app">[\s\S]*?\n</div>\n', '\n', s, count=1)

    s = s.replace('<div class="desk-frame', '<div class="d-only desk-frame', 1)
    s = s.replace('<div class="d-only d-only', '<div class="d-only')

    if 'responsive.css' not in s:
        s = s.replace('<link rel="stylesheet" href="./src/style.css">',
                      '<link rel="stylesheet" href="./src/style.css">\n'
                      '<link rel="stylesheet" href="./src/responsive.css">', 1)

    block = '<div class="m-only" id="m-app">\n%s\n</div>\n' % frag

    if SCRIPT in s:
        s = s.replace(SCRIPT, block + SCRIPT, 1)
    else:
        s = s.replace('</body>', block + '</body>', 1)


    if 'live.js' not in s:
        s = s.replace('<script src="./src/ticker.js"></script>',
                      '<script src="./src/ticker.js"></script>\n<script src="./src/live.js"></script>', 1)

    io.open(target, 'w', encoding='utf-8').write(s)
    print(target, 'ok', len(s), 'ticker.js' in s)
