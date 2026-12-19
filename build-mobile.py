# -*- coding: utf-8 -*-
import io

STATUS = '''    <div class="mock-status">
      <span class="mock-clock"><bdi class="mock-num">9:41</bdi></span>
      <span class="mock-status-icons" aria-hidden="true">
        <svg viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="7.5" width="3" height="4.5" rx="1"/><rect x="4.6" y="5" width="3" height="7" rx="1"/><rect x="9.2" y="2.5" width="3" height="9.5" rx="1"/><rect x="13.8" y="0" width="3" height="12" rx="1"/></svg>
        <svg viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M1.4 4.2a9.6 9.6 0 0 1 13.2 0"/><path d="M4 7a6 6 0 0 1 8 0"/><circle cx="8" cy="10" r="1" fill="currentColor" stroke="none"/></svg>
        <svg viewBox="0 0 26 12" fill="none"><rect x="0.6" y="0.6" width="21" height="10.8" rx="3.2" stroke="currentColor" stroke-opacity="0.45" stroke-width="1.1"/><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.8" fill="currentColor"/><path d="M23.6 4.2v3.6a2.2 2.2 0 0 0 0-3.6z" fill="currentColor" fill-opacity="0.5"/></svg>
      </span>
    </div>
'''

ATMO = '''    <div class="mock-atmo" aria-hidden="true"></div>
    <div class="mock-grain" aria-hidden="true"><svg><filter id="grain-a"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3"/></filter><rect width="100%" height="100%" filter="url(#grain-a)"/></svg></div>
    <div class="mock-island" aria-hidden="true"></div>
'''

TABS = [
 ('الرئيسية', '<path d="M4 10.6 12 4l8 6.6V19a1.4 1.4 0 0 1-1.4 1.4h-3.3v-5.6H8.7v5.6H5.4A1.4 1.4 0 0 1 4 19z"/>', 'stroke', 'desk-b.html'),
 ('القرآن', '<path d="M12 6.5C10.2 5.2 7.6 4.6 4 4.8v13c3.6-.2 6.2.4 8 1.7 1.8-1.3 4.4-1.9 8-1.7v-13c-3.6-.2-6.2.4-8 1.7z"/><path d="M12 6.5v13"/>', 'stroke', 'quran.html'),
 ('الورد', '<circle cx="12" cy="12" r="8" stroke-opacity="0.4"/><path d="M12 4a8 8 0 0 1 8 8"/>', 'stroke', 'wird.html'),
 ('المواقيت', '<circle cx="12" cy="12" r="8.4"/><path d="M12 7.6V12l3 1.8"/>', 'stroke', 'times.html'),
 ('المزيد', '<circle cx="6" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="18" cy="12" r="1.6"/>', 'fill', 'more.html'),
]

def tabs(active):
    out = ['    <nav class="mock-tabs">']
    for i, (label, path, kind, href) in enumerate(TABS):
        cls = 'mock-tab is-active' if i == active else 'mock-tab'
        if kind == 'stroke':
            svg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % path
        else:
            svg = '<svg viewBox="0 0 24 24" fill="currentColor">%s</svg>' % path
        out.append('      <a class="%s" href="%s">\n        <span class="mock-tab-icon">%s</span>\n        <span class="mock-tab-label">%s</span>\n      </a>' % (cls, href, svg, label))
    out.append('    </nav>')
    return '\n'.join(out)

def page(title, body, active):
    return '''<div class="mock-frame mob-frame" dir="rtl" lang="ar">
  <div class="mock-screen">
%s%s%s
    <div class="mock-body">
%s
    </div>
%s
    <div class="mock-home-bar" aria-hidden="true"></div>
  </div>
</div>
''' % (ATMO, STATUS, '', body.strip('\n'), tabs(active))

def num(v, mer=''):
    if mer:
        return '<bdi class="mock-num">%s</bdi><span class="mock-mer">%s</span>' % (v, mer)
    return '<bdi class="mock-num">%s</bdi>' % v

def row(name, time, mer, note='', cls=''):
    return ('      <div class="mob-row %s">\n'
            '        <div><div class="mob-row-name">%s</div>%s</div>\n'
            '        <div class="mob-row-time">%s</div>\n'
            '      </div>' % (cls, name, ('<div class="mob-row-note">%s</div>' % note) if note else '', num(time, mer)))

PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>'
BOOKMARK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4.5h10a1 1 0 0 1 1 1v14l-6-3.6L6 19.5v-14a1 1 0 0 1 1-1z"/></svg>'
MOSQUE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 20v-6.2c0-2.6 3.1-3.6 3.1-6.1 0-1.2-.9-2-.9-2s3.9.6 3.9 3.4c0 1.4-1.1 2.1-1.1 3.4"/><path d="M3 20h18"/><path d="M15 20v-4.6a3 3 0 0 1 6 0V20"/></svg>'
MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg>'

# ---------------- times ----------------
times_body = '''
      <header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mob-title">المواقيت</h1>
          <p class="mob-sub">السبت %s ديسمبر · %s رجب %s · القاهرة</p>
        </div>
        <span class="mock-icon-btn" aria-hidden="true">%s</span>
      </header>

      <div class="mob-seg"><span class="mob-seg-opt is-on">النهاردة</span><span class="mob-seg-opt">الأسبوع</span></div>

      <section class="mock-hero">
        <div class="mock-hero-top">
          <span class="mock-label">الصلاة القادمة</span>
          <span class="mock-hero-dot" aria-hidden="true"></span>
        </div>
        <div class="mock-hero-main">
          <div class="mock-hero-name">
            <span class="mock-prayer">المغرب</span>
            <span class="mock-prayer-time">%s</span>
          </div>
          <div class="mock-count">
            <span class="mock-count-label">باقي</span>
            <span class="mock-count-num">%s<span class="mob-unit">دقيقة</span></span>
          </div>
        </div>
        <div class="mock-track" aria-hidden="true"><span style="width:78%%"></span></div>
      </section>

      <div class="mob-rows">
%s
      </div>

      <div class="mob-sect"><h2>الأسبوع</h2><span>%s – %s ديسمبر</span></div>
      <div class="mob-week">
        <div class="mob-wrow is-head"><span>اليوم</span><span>الفجر</span><span>الظهر</span><span>العصر</span><span>المغرب</span><span>العشاء</span></div>
%s
      </div>
      <p class="mob-note">طول النهار ثابت طول الأسبوع: <b>١٠ س ١٣ د</b> · الفجر بيتأخر <b>٣ دقايق</b> · العشاء بيتأخر <b>٣ دقايق</b>.<br>الأوقات للقاهرة · طريقة الهيئة المصرية العامة للمساحة.</p>
''' % (num('19'), num('10'), num('1448'), PIN,
       num('4:59', 'م'), num('59'),
       '\n'.join([
         row('الفجر', '5:13', 'ص', 'عدّت', 'is-past'),
         row('الشروق', '6:46', 'ص', 'مش صلاة — بيحدد آخر وقت الفجر', 'is-past'),
         row('الظهر', '11:52', 'ص', 'عدّت', 'is-past'),
         row('العصر', '2:40', 'م', 'عدّت', 'is-past'),
         row('المغرب', '4:59', 'م', 'الصلاة الجاية · باقي ٥٩ دقيقة', 'is-next'),
         row('العشاء', '6:22', 'م', ''),
       ]),
       num('19'), num('25'),
       '\n'.join([
         '        <div class="mob-wrow is-today"><span class="mob-wd">السبت <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('19'), num('5:13'), num('11:52'), num('2:40'), num('4:59'), num('6:22')),
         '        <div class="mob-wrow"><span class="mob-wd">الأحد <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('20'), num('5:13'), num('11:53'), num('2:40'), num('4:59'), num('6:22')),
         '        <div class="mob-wrow"><span class="mob-wd">الاتنين <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('21'), num('5:14'), num('11:53'), num('2:41'), num('4:59'), num('6:23')),
         '        <div class="mob-wrow"><span class="mob-wd">الثلاث <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('22'), num('5:14'), num('11:54'), num('2:41'), num('5:00'), num('6:23')),
         '        <div class="mob-wrow"><span class="mob-wd">الأربع <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('23'), num('5:15'), num('11:54'), num('2:42'), num('5:00'), num('6:24')),
         '        <div class="mob-wrow"><span class="mob-wd">الخميس <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('24'), num('5:15'), num('11:55'), num('2:42'), num('5:01'), num('6:24')),
         '        <div class="mob-wrow"><span class="mob-wd">الجمعة <b>%s</b></span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span></div>' % (num('25'), num('5:16'), num('11:55'), num('2:43'), num('5:02'), num('6:25')),
       ]))

# ---------------- quran ----------------
AYAHS = [
 ('13', 'وَأَسِرُّوا۟ قَوْلَكُمْ أَوِ ٱجْهَرُوا۟ بِهِۦٓ ۖ إِنَّهُۥ عَلِيمٌۢ بِذَاتِ ٱلصُّدُورِ'),
 ('14', 'أَلَا يَعْلَمُ مَنْ خَلَقَ وَهُوَ ٱللَّطِيفُ ٱلْخَبِيرُ'),
 ('15', 'هُوَ ٱلَّذِى جَعَلَ لَكُمُ ٱلْأَرْضَ ذَلُولًۭا فَٱمْشُوا۟ فِى مَنَاكِبِهَا وَكُلُوا۟ مِن رِّزْقِهِۦ ۖ وَإِلَيْهِ ٱلنُّشُورُ'),
 ('16', 'ءَأَمِنتُم مَّن فِى ٱلسَّمَآءِ أَن يَخْسِفَ بِكُمُ ٱلْأَرْضَ فَإِذَا هِىَ تَمُورُ'),
]
AYAHS2 = [
 ('20', 'أَمَّنْ هَٰذَا ٱلَّذِى هُوَ جُندٌۭ لَّكُمْ يَنصُرُكُم مِّن دُونِ ٱلرَّحْمَٰنِ ۚ إِنِ ٱلْكَٰفِرُونَ إِلَّا فِى غُرُورٍ'),
 ('21', 'أَمَّنْ هَٰذَا ٱلَّذِى يَرْزُقُكُمْ إِنْ أَمْسَكَ رِزْقَهُۥ ۚ بَل لَّجُّوا۟ فِى عُتُوٍّۢ وَنُفُورٍ'),
]
AR = {'0':'٠','1':'١','2':'٢','3':'٣','4':'٤','5':'٥','6':'٦','7':'٧','8':'٨','9':'٩'}
def ar(s):
    return ''.join(AR.get(c, c) for c in s)

def ayah_block(items):
    out = []
    for n, text in items:
        out.append('        <p class="mob-ayah">%s <span class="mob-ayah-num">%s</span></p>' % (text, ar(n)))
    return '\n'.join(out)

quran_body = '''
      <header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mob-title">المصحف</h1>
          <p class="mob-sub">الجزء %s من %s · سورة الملك · مكية · %s آية</p>
        </div>
        <span class="mock-icon-btn" aria-hidden="true">%s</span>
      </header>

      <div class="mob-chips">
        <span class="mob-chip is-on">الملك</span><span class="mob-chip">القلم</span><span class="mob-chip">الحاقة</span><span class="mob-chip">المعارج</span><span class="mob-chip">نوح</span><span class="mob-chip">الجن</span><span class="mob-chip">كل السور</span>
      </div>

      <section class="mob-reader">
        <div class="mob-basmala">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>
%s
        <div class="mob-cut">هنا ينتهي ورد النهاردة · %s من %s</div>
%s
      </section>

      <div class="mob-prog">
        <div class="mob-prog-top"><span>ورد النهاردة</span><span>%s من %s · خلص</span></div>
        <div class="mob-prog-bar"><span style="width:100%%"></span></div>
      </div>

      <div class="mob-cta">كمّل السورة</div>
      <p class="mob-note">النص من مصحف عثماني عبر alquran.cloud · حجم الخط بيتظبط من الإعدادات.</p>
''' % (num('29'), num('30'), num('30'), BOOKMARK, ayah_block(AYAHS), num('20'), num('20'), ayah_block(AYAHS2), num('20'), num('20'))

# ---------------- friday ----------------
def tl(time, title, badge, badge_cls, meta, due=False):
    return ('      <div class="mob-tl-row%s">\n'
            '        <div class="mob-tl-time">%s</div>\n'
            '        <div class="mob-tl-card">\n'
            '          <div class="mob-tl-title">%s%s</div>\n'
            '          <div class="mob-tl-meta">%s</div>\n'
            '        </div>\n'
            '      </div>' % (' is-due' if due else '', time, title,
                                ('<span class="mob-badge %s">%s</span>' % (badge_cls, badge)) if badge else '', meta))

friday_body = '''
      <header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mob-title">يوم الجمعة</h1>
          <p class="mob-sub">الجمعة %s ديسمبر · الخطبة والصلاة %s</p>
        </div>
        <span class="mock-icon-btn" aria-hidden="true">%s</span>
      </header>

      <section class="mock-hero">
        <div class="mock-hero-top">
          <span class="mock-label">الجمعة الجاية</span>
          <span class="mock-hero-dot" aria-hidden="true"></span>
        </div>
        <div class="mock-hero-main">
          <div class="mock-hero-name">
            <span class="mock-prayer">الخطبة</span>
            <span class="mock-prayer-time">%s</span>
          </div>
          <div class="mock-count">
            <span class="mock-count-label">باقي</span>
            <span class="mock-count-num">%s<span class="mob-unit">أيام</span></span>
          </div>
        </div>
        <div class="mock-track" aria-hidden="true"><span style="width:22%%"></span></div>
      </section>

      <div class="mob-sect"><h2>عليك النهاردة</h2><span>%s من %s</span></div>
      <div class="mob-checks">
        <div class="mob-check is-done"><span class="mob-check-dot"></span><span>الغسل والتبكير</span><span class="mob-check-time">الفجر</span></div>
        <div class="mob-check"><span class="mob-check-dot"></span><span>حضور الخطبة</span><span class="mob-check-time">%s</span></div>
        <div class="mob-check"><span class="mob-check-dot"></span><span>صلاة الجمعة</span><span class="mob-check-time">بعد الخطبة</span></div>
      </div>

      <div class="mob-sect"><h2>خطة اليوم</h2><span>%s محطات · من الفجر للعصر</span></div>
      <div class="mob-tl">
%s
      </div>
      <p class="mob-note">المحتوى الديني لسه بيتحقق — كل محطة مكتوب فيها اللي بيتحط جواها (النص والسند)، والنص بيتضاف بعد المراجعة.</p>
''' % (num('25'), num('11:55', 'ص'), MOSQUE, num('11:55', 'ص'), num('6'),
       num('1'), num('3'), num('11:55', 'ص'), num('7'),
       '\n'.join([
         tl(num('5:16', 'ص'), 'الغسل والتبكير', 'عليك', 'is-due', 'الغسل والتطيّب والبدري للمسجد — اليوم بيبدأ من هنا.', True),
         tl('بعد الفجر', 'سورة الكهف', 'مستحب', 'is-soft', '%s آيات · السورة كاملة، وبتتقرأ في أي وقت من يوم الجمعة.' % num('110')),
         tl('الضحى', 'سورة يس', 'مستحب', 'is-soft', '%s آية · قبل الخطبة أو بعدها.' % num('83')),
         tl('قبل الخطبة', 'أذكار الجمعة', 'مستحب', 'is-soft', '%s أذكار · النص والفضل لكل ذكر.' % num('8')),
         tl(num('11:55', 'ص'), 'الخطبة والصلاة', 'عليك', 'is-due', 'الوقت من جدول المواقيت — بيتغير كل جمعة.', True),
         tl('بعد الصلاة', 'أدعية الجمعة', 'مستحب', 'is-soft', '%s أدعية · النص والسند.' % num('5')),
         tl('العصر', 'أحاديث الجمعة', 'مستحب', 'is-soft', '%s أحاديث · النص والتخريج.' % num('3')),
       ]))

# ---------------- ramadan ----------------
ramadan_body = '''
      <header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mob-title">رمضان</h1>
          <p class="mob-sub">ليلة %s · السبت %s مارس · العشر الأواخر</p>
        </div>
        <span class="mock-icon-btn" aria-hidden="true">%s</span>
      </header>

      <section class="mock-hero">
        <div class="mock-hero-top">
          <span class="mock-label">الإمساك والإفطار</span>
          <span class="mock-hero-dot" aria-hidden="true"></span>
        </div>
        <div class="mock-hero-main">
          <div class="mock-hero-name">
            <span class="mock-prayer">الإمساك</span>
            <span class="mock-prayer-time">%s</span>
          </div>
          <div class="mock-count">
            <span class="mock-count-label">باقي</span>
            <span class="mock-count-num">%s</span>
          </div>
        </div>
        <div class="mock-track" aria-hidden="true"><span style="width:64%%"></span></div>
      </section>

      <div class="mob-rows">
%s
      </div>

      <div class="mob-sect"><h2>التراويح</h2><span>بعد العشاء · في المسجد</span></div>
      <div class="mob-prog">
        <div class="mob-prog-top"><span>%s من %s ركعة</span><span>الوتر بعدها بركعة</span></div>
        <div class="mob-prog-bar"><span style="width:40%%"></span></div>
      </div>

      <div class="mob-sect"><h2>الليالي الوترية</h2><span>العشر الأواخر</span></div>
      <div class="mob-nights">
        <span class="mob-night"><b>%s</b>ليلة</span>
        <span class="mob-night"><b>%s</b>ليلة</span>
        <span class="mob-night"><b>%s</b>ليلة</span>
        <span class="mob-night is-now"><b>%s</b>الليلة</span>
        <span class="mob-night"><b>%s</b>ليلة</span>
      </div>

      <p class="mob-note">الشاشة دي بتظهر لوحدها من <b>١ رمضان</b> لآخر ليلة، وبتقفل بعد العيد.<br>دعاء ليلة القدر وقيام الليلة: النص والسند بيتحطوا بعد المراجعة — المكان محجوز.</p>
''' % (num('27'), num('6'), MOON, num('4:40', 'ص'), num('6:40'),
       '\n'.join([
         row('المغرب · الإفطار', '5:57', 'م', 'أذان المغرب'),
         row('العشاء', '7:14', 'م', ''),
         row('التراويح', 'بعد العشاء', '', '٨ من ٢٠ ركعة'),
         row('السحور', 'قبل الفجر', '', 'آخر وقت للإمساك ٤:٤٠ ص'),
       ]),
       num('8'), num('20'), num('21'), num('23'), num('25'), num('27'), num('29'))

pages = {
  'src/mob-times.html': page('المواقيت', times_body, 3),
  'src/mob-quran.html': page('المصحف', quran_body, 1),
  'src/mob-friday.html': page('يوم الجمعة', friday_body, 4),
  'src/mob-ramadan.html': page('رمضان', ramadan_body, 4),
}
for path, html in pages.items():
    io.open(path, 'w', encoding='utf-8').write(html)
    print('wrote', path, len(html))

# ---------------- more (المزيد) ----------------
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 6.5 9 12l5.5 5.5"/></svg>'
BEADS = '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="4.6" r="1.5"/><circle cx="17.2" cy="6.8" r="1.5"/><circle cx="19.4" cy="12" r="1.5"/><circle cx="17.2" cy="17.2" r="1.5"/><circle cx="12" cy="19.4" r="1.5"/><circle cx="6.8" cy="17.2" r="1.5"/><circle cx="4.6" cy="12" r="1.5"/><circle cx="6.8" cy="6.8" r="1.5"/><circle cx="12" cy="12" r="1.6"/></svg>'
RADIO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="2"/><path d="M8.2 8.2a5.4 5.4 0 0 0 0 7.6M15.8 15.8a5.4 5.4 0 0 0 0-7.6"/><path d="M5.4 5.4a9.4 9.4 0 0 0 0 13.2M18.6 18.6a9.4 9.4 0 0 0 0-13.2"/></svg>'

def item(href, icon, title, note):
    return ('        <a class="mob-item" href="%s">\n'
            '          <span class="mob-item-ico">%s</span>\n'
            '          <span class="mob-item-text"><b>%s</b><i>%s</i></span>\n'
            '          <span class="mob-item-chev">%s</span>\n'
            '        </a>' % (href, icon, title, note, CHEV))

more_body = '''
      <header class="mock-head">
        <div class="mock-head-text">
          <h1 class="mob-title">المزيد</h1>
          <p class="mob-sub">المناسبات والأقسام التانية</p>
        </div>
      </header>

      <div class="mob-sect"><h2>المناسبات</h2><span>بتظهر في وقتها</span></div>
      <div class="mob-list">
%s
      </div>

      <div class="mob-sect"><h2>أقسام</h2><span></span></div>
      <div class="mob-list">
%s
      </div>

      <p class="mob-note">المناسبات زي يوم الجمعة ورمضان بتفضل هنا بدل ما تاخد تاب في البار — والبار خمس تابات بس.</p>
''' % ('\n'.join([item('friday.html', MOSQUE, 'يوم الجمعة', 'خطة الجمعة · ٧ محطات · الخطبة ١١:٥٥ ص'),
                    item('ramadan.html', MOON, 'رمضان', 'ليلة ٢٧ · الإمساك ٤:٤٠ ص · التراويح')]),
       '\n'.join([item('#', BEADS, 'الأذكار', 'الصباح والمساء · أذكار النوم · بعد الصلاة'),
                    item('#', RADIO, 'الراديو', 'قرآن مكة والمدينة · بث مباشر')]))

STANDALONE_CSS = '''
html, body { margin: 0; background: #0b0e08; }
body { display: flex; justify-content: center; align-items: flex-start; padding: 22px 0;
  font-family: 'IBM Plex Sans Arabic', system-ui, sans-serif; color: #f4f1e8; }
@media (max-width: 1024px) {
  body { padding: 0; display: block; }
  .mock-frame { width: 100vw; height: 100dvh; border-radius: 0; box-shadow: none; }
  .mock-island, .mock-home-bar { display: none; }
  .mock-status { visibility: hidden; }
  .mock-body { overflow-y: auto; }
}
'''

more_page = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>المزيد — موك أب التطبيق</title>
<link rel="stylesheet" href="./src/style.css">
<link rel="stylesheet" href="./src/responsive.css">
<style>%s</style>
</head>
<body>
%s
</body>
</html>
''' % (STANDALONE_CSS, page('المزيد', more_body, 4))

io.open('more.html', 'w', encoding='utf-8').write(more_page)
print('wrote more.html', len(more_page))
