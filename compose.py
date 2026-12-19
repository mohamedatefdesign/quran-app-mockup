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
    ('desk-b.html',  mob_from_page('home.html')),
    ('wird.html',    mob_from_page('sheet.html')),
    ('times.html',   mob_from_src('src/mob-times.html')),
    ('quran.html',   mob_from_src('src/mob-quran.html')),
    ('friday.html',  mob_from_src('src/mob-friday.html')),
    ('ramadan.html', mob_from_src('src/mob-ramadan.html')),
]

for target, frag in pairs:
    s = io.open(target, encoding='utf-8').read()
    # remove a previous mobile block
    s = re.sub(r'\n?<div class="m-only" id="m-app">.*?</div>\s*(?=</body>)', '', s, flags=re.S)
    # desktop root gets the d-only class
    s = s.replace('<div class="desk-frame', '<div class="d-only desk-frame', 1)
    s = s.replace('<div class="d-only d-only', '<div class="d-only')
    # responsive stylesheet
    if 'responsive.css' not in s:
        s = s.replace('<link rel="stylesheet" href="./src/style.css">',
                      '<link rel="stylesheet" href="./src/style.css">\n<link rel="stylesheet" href="./src/responsive.css">', 1)
    block = '\n<div class="m-only" id="m-app">\n%s\n</div>\n' % frag
    s = s.replace('</body>', block + '</body>', 1)
    io.open(target, 'w', encoding='utf-8').write(s)
    print(target, 'ok', len(s))
