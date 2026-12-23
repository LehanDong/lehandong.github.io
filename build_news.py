"""Add [YYYY-MM or YYYY, category, title, body HTML] to news.json and run python3 build_news.py."""
from pathlib import Path
from html import escape
from itertools import groupby
import json, calendar
root=Path(__file__).parent
rows=sorted(json.loads((root/'news.json').read_text()),key=lambda r:r[0],reverse=True)
home=root/'index.html'
s=home.read_text()
def month(date):
    return calendar.month_abbr[int(date[5:])].upper() if '-' in date else ''
latest=''.join(f'<article><time datetime="{d}">{month(d)} {d[:4]}</time><p>{body}</p></article>' for d,_,_,body in rows[:3])
a=s.index('<section id="news">')
b=s.index('</section>',a)
s=s[:a]+f'''<section id="news"><div class="section-heading"><h2>News</h2><a class="archive-link" href="news.html">View all news <span aria-hidden="true">→</span></a></div>
<div class="news-box">{latest}</div>'''+s[b:]
home.write_text(s)
top=s.split('<main id="main">')[0].replace('· Research</title>','· News Archive</title>').replace(' aria-current="page"','').replace('<a href="index.html">Research</a>', '<a href="index.html" aria-current="page">Research</a>')
years=list(dict.fromkeys(row[0][:4] for row in rows))
links=''.join(f'<a href="#y{y}">{y}</a>' for y in years)
page=top+f'''<main id="main" class="archive">
<a href="index.html#news" class="archive-link">← Back to research</a>
<h2>News archive<span class="red">.</span></h2>
<p class="deck">A few happy moments and the people who helped me along the way.</p>
<nav aria-label="Jump to year" class="year-nav">{links}</nav>
'''
photos={
    ('2024','Education'):('undergrad','Six graduates celebrating together on campus'),
    ('2025','Education'):('jhu','Lehan holding up her graduation cap at Johns Hopkins'),
    ('2026-07','Conference'):('waic','Group photo at the Oxford booth at WAIC'),
    ('2026-06','A talk at Peking University'):('pku','Lehan attending the symposium at Peking University'),
}
for y,items in groupby(rows,key=lambda row:row[0][:4]):
    page+=f'<section class="year-block" id="y{y}"><h2>{y}</h2><div>\n'
    for date,kind,title,body in items:
        art=''
        if date=='2026-12' and kind=='Poster':
            art='<a class="poster-print" href="assets/iab-poster.png" target="_blank" rel="noopener"><img src="assets/iab-poster.png" width="1292" height="1800" alt="When Do Facts Become Evidence?"><span>View poster ↗</span></a>'
            art='<div class="sydney-pair"><a class="news-photo" href="assets/neurips.jpeg" target="_blank" rel="noopener"><img src="assets/neurips.jpeg" alt="Welcome sign at NeurIPS 2026 in Sydney"></a>'+art+'</div>'
        elif date=='2024-06' and kind=='Research':
            art='<button class="news-photo gate" type="button" aria-haspopup="dialog" aria-label="Enlarge Tsinghua University gate"><img src="assets/tsinghua.jpeg?v=2" loading="lazy" alt="Tsinghua University gate"></button>'
        elif date=='2025' and kind=='Poster':
            art='<a class="poster-print informs-thumb" href="assets/informs.pdf" target="_blank" rel="noopener"><img src="assets/informs.png" alt="Occupational Gender Segregation in China"><span>View poster (PDF) ↗</span></a>'
        else:
            photo=photos.get((date,title)) or photos.get((date,kind))
            if photo:
                key,alt=photo
                art=f'<a class="news-photo {key}" href="assets/{key}.jpeg" target="_blank" rel="noopener"><img src="assets/{key}.jpeg" loading="lazy" alt="{escape(alt)}"></a>'
        page+=f'''<article><div class="entry-copy"><div class="stamp"><time datetime="{date}">{month(date) or y}</time> · {escape(kind)}</div>
<h3>{escape(title)}</h3><p>{body}</p></div>{art}</article>\n'''
    page+='</div></section>\n'
page+='<dialog id="gate-view" aria-label="Tsinghua University"><form method="dialog"><button class="gate" aria-label="Close photo"><img src="assets/tsinghua.jpeg?v=2" loading="lazy" alt="Tsinghua University gate"><span aria-hidden="true">×</span></button></form></dialog>'
page+='<a href="#main" class="archive-link">↑ Back to top</a><footer>'+s.split('<footer>')[1]
(root/'news.html').write_text(page)
