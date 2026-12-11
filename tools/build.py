"""Build the static MeinAdmin site from data/*.json. Output: repository root (GitHub Pages)."""
import json, html, os, datetime
ROOT = os.path.join(os.path.dirname(__file__), '..')
D = lambda n: json.load(open(os.path.join(ROOT, 'data', n), encoding='utf8'))
privacy, terms, faq = D('privacy.json'), D('terms.json'), D('faq.json')
meta = D('meta.json')
CSS = """*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,sans-serif;color:#14213d;background:#f6f7fb;line-height:1.6}
a{color:#2456d9}header{background:linear-gradient(160deg,#3f78d8,#163c80);color:#fff;padding:28px 20px 34px}
.wrap{max-width:780px;margin:0 auto;padding:0 20px}header .wrap{padding:0}
.brand{display:flex;align-items:center;gap:12px;font-weight:700;font-size:20px;color:#fff;text-decoration:none}
.brand img{width:40px;height:40px;border-radius:10px}nav{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:16px;font-size:15px}
nav a{color:#dbe6fb;text-decoration:none}nav a.on{color:#fff;font-weight:700;text-decoration:underline}
h1{font-size:30px;line-height:1.2;margin:22px 0 4px}.sub{color:#dbe6fb;margin:0}
main{padding:24px 0 60px}.card{background:#fff;border-radius:16px;padding:20px 22px;margin:0 0 14px;box-shadow:0 2px 10px rgba(20,33,61,.06)}
.card h2{font-size:18px;margin:0 0 8px}.card p{margin:0 0 10px;white-space:pre-line}.card p:last-child{margin:0}
.lang{float:right;font-size:14px}footer{color:#6b7280;font-size:13px;text-align:center;padding:0 20px 40px}
.btn{display:inline-block;background:#2456d9;color:#fff;padding:10px 18px;border-radius:12px;text-decoration:none;font-weight:600;margin:4px 8px 4px 0}
details{background:#fff;border-radius:14px;padding:14px 18px;margin:0 0 10px;box-shadow:0 2px 10px rgba(20,33,61,.05)}summary{font-weight:600;cursor:pointer}"""
L = {
 'de': dict(home='Support', privacy='Datenschutz', terms='Nutzungsbedingungen', imprint='Impressum', avv='AVV', other='English', stand='Stand',
   intro='MeinAdmin erklärt Briefe von Ämtern, Behörden und Firmen in deiner Sprache – mit Betrag, Frist und nächstem Schritt.',
   contact='Kontakt & Support', contactBody='Schreib uns bei Fragen, Problemen oder Wünschen:', faq='Häufige Fragen',
   del_t='Konto und Daten löschen', del_b='In der App: Profil → Konto löschen. Dabei werden dein Konto, deine Dokumente und alle zugehörigen Daten gelöscht. Du kannst die Löschung auch per E-Mail an uns verlangen.',
   app='MeinAdmin im App Store'),
 'en': dict(home='Support', privacy='Privacy', terms='Terms of use', imprint='Imprint', avv='DPA (AVV)', other='Deutsch', stand='Last updated',
   intro='MeinAdmin explains letters from German authorities and companies in your language – with amount, deadline and next step.',
   contact='Contact & support', contactBody='Write to us with questions, problems or requests:', faq='FAQ',
   del_t='Delete account and data', del_b='In the app: Profile → Delete account. This deletes your account, your documents and all related data. You can also request deletion by email.',
   app='MeinAdmin on the App Store'),
}
PAGES = {'home': ('index.html', 'en.html'), 'privacy': ('privacy.html', 'privacy-en.html'), 'terms': ('terms.html', 'terms-en.html'), 'imprint': ('impressum.html', 'imprint.html')}
def esc(s): return html.escape(s)
def para(body): return ''.join(f'<p>{esc(p)}</p>' for p in body.split('\n\n'))
def layout(lang, key, title, sub, content):
    t = L[lang]; i = 0 if lang == 'de' else 1; other = 1 - i
    nav = ''.join(f'<a href="{PAGES[k][i]}" class="{"on" if k == key else ""}">{t[k]}</a>' for k in ('home', 'privacy', 'terms', 'imprint'))
    nav += f'<a href="avv.html" class="{"on" if key == "avv" else ""}">{t["avv"]}</a>' if lang == 'de' else ''
    nav += '' if key not in PAGES else f'<a href="{PAGES[key][other]}" lang="{"en" if lang=="de" else "de"}">{t["other"]}</a>'
    if key not in PAGES: i, other = 0, 0
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} – MeinAdmin</title><meta name="description" content="{esc(t['intro'])}"><link rel="icon" href="icon.png"><style>{CSS}</style></head>
<body><header><div class="wrap"><a class="brand" href="{PAGES['home'][i]}"><img src="icon.png" alt="">MeinAdmin</a><nav>{nav}</nav><h1>{esc(title)}</h1>{f'<p class="sub">{esc(sub)}</p>' if sub else ''}</div></header>
<main class="wrap">{content}</main><footer>© MeinAdmin · {esc(meta['owner'])} · <a href="mailto:{meta['email']}">{meta['email']}</a></footer></body></html>'''
def write(name, s): open(os.path.join(ROOT, name), 'w', encoding='utf8').write(s)
for lang in ('de', 'en'):
    t = L[lang]; i = 0 if lang == 'de' else 1
    # privacy
    body = ''.join(f'<section class="card"><h2>{esc(s["title"])}</h2>{para(s["body"])}</section>' for s in privacy[lang])
    write(PAGES['privacy'][i], layout(lang, 'privacy', t['privacy'], f'{t["stand"]}: {meta["privacyDate"][lang]}', body))
    # terms
    body = ''.join(f'<section class="card"><h2>{esc(s["title"])}</h2>{para(s["body"])}</section>' for s in terms[lang])
    write(PAGES['terms'][i], layout(lang, 'terms', t['terms'], f'{t["stand"]}: {meta["termsDate"][lang]}', body))
    # home
    faqs = ''.join(f'<details><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in faq[lang])
    body = f'''<section class="card"><p>{esc(t["intro"])}</p><p><a class="btn" href="{meta["appStore"]}">{t["app"]}</a></p></section>
<section class="card"><h2>{t["contact"]}</h2><p>{t["contactBody"]}</p><p><a class="btn" href="mailto:{meta["email"]}">{meta["email"]}</a></p></section>
<h2 style="font-size:20px;margin:22px 0 10px">{t["faq"]}</h2>{faqs}
<section class="card" style="margin-top:14px"><h2>{t["del_t"]}</h2><p>{t["del_b"]}</p></section>'''
    write(PAGES['home'][i], layout(lang, 'home', 'MeinAdmin', t['home'], body))

# AVV (German only, verbatim from data/avv.txt; version 1.1)
import re
def link(t):
    t = esc(t)
    return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', t)
lines = open(os.path.join(ROOT, 'data', 'avv.txt'), encoding='utf8').read().split('\n')
title, intro, rest = lines[0], lines[1], lines[2:]
out = []; i = 0; LIST_HEADS = {'Art und Zweck der Verarbeitung', 'Arten der personenbezogenen Daten', 'Kategorien betroffener Personen'}
card = []
def flush():
    if card: out.append('<section class="card">' + ''.join(card) + '</section>'); card.clear()
mode = None
for raw in rest:
    ln = raw.rstrip()
    if ln.startswith('[Datenschutzerkl'):
        continue
    if ln.startswith('§') or ln.startswith('Anlage') or ln == 'Vertragsparteien':
        if mode == 'list': card.append('</ul>')
        if mode == 'table': card.append('</table></div>')
        flush(); mode = None; card.append(f'<h2>{esc(ln)}</h2>'); continue
    if ln in LIST_HEADS:
        if mode == 'list': card.append('</ul>')
        mode = 'list'; card.append(f'<h3 style="font-size:16px;margin:14px 0 6px">{esc(ln)}</h3><ul>'); continue
    if '\t' in ln:
        cells = ln.split('\t')
        if mode != 'table':
            if mode == 'list': card.append('</ul>')
            mode = 'table'; card.append('<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:14px;table-layout:fixed;word-wrap:break-word;hyphens:auto" lang="de">')
            card.append('<tr>' + ''.join(f'<th style="text-align:left;border-bottom:2px solid #dbe1ec;padding:6px">{link(c)}</th>' for c in cells) + '</tr>'); continue
        card.append('<tr>' + ''.join(f'<td style="vertical-align:top;border-bottom:1px solid #e8ecf3;padding:6px">{link(c)}</td>' for c in cells) + '</tr>'); continue
    if mode == 'table' and ln and '\t' not in ln:
        card.append('</table></div>'); mode = None
    if not ln:
        continue
    if mode == 'list':
        if ln.startswith('Besondere Kategorien') or ln.startswith('§'):
            card.append('</ul>'); mode = None; card.append(f'<p>{link(ln)}</p>')
        else:
            card.append(f'<li>{link(ln)}</li>')
        continue
    card.append(f'<p>{link(ln)}</p>')
if mode == 'list': card.append('</ul>')
if mode == 'table': card.append('</table></div>')
flush()
write('avv.html', layout('de', 'avv', title, intro, ''.join(out)))


IMP = json.load(open(os.path.join(ROOT, 'data', 'imprint.json'), encoding='utf8'))
for lang in ('de', 'en'):
    i = 0 if lang == 'de' else 1
    body = ''.join(f'<section class="card"><h2>{esc(s["title"])}</h2>{para(s["body"])}</section>' for s in IMP[lang])
    write(PAGES['imprint'][i], layout(lang, 'imprint', L[lang]['imprint'], '', body))
print('built')
