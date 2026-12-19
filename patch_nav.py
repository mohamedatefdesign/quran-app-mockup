import io, re

src = io.open('build-mobile.py', encoding='utf-8').read()
head = src.split('# ---------------- times')[0]
ns = {}
exec(head, ns)
tabs = ns['tabs']

for f, active in [('home.html', 0), ('sheet.html', 2)]:
    s = io.open(f, encoding='utf-8').read()
    new = tabs(active)
    s2 = re.sub(r'<nav class="mock-tabs">.*?</nav>', new, s, count=1, flags=re.S)
    io.open(f, 'w', encoding='utf-8').write(s2)
    print(f, 'active tabs:', s2.count('mock-tab is-active'), '| more.html' in s2 or 'more.html' in s2)
