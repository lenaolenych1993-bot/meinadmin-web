"""Export legal texts from the MeinAdmin app repo into data/*.json (one source of truth)."""
import json, re, subprocess, sys, os
APP = sys.argv[1] if len(sys.argv) > 1 else '../meinadmin-app'
out = os.path.join(os.path.dirname(__file__), '..', 'data')
# privacy (plain object literal)
src = open(f'{APP}/constants/privacyPolicy.ts', encoding='utf8').read()
src = re.sub(r'^export const privacyPolicy\s*=\s*', 'module.exports=', src.strip()).rstrip(';')
open('/tmp/_pp.js', 'w', encoding='utf8').write(src)
pp = json.loads(subprocess.check_output(['node', '-e', 'process.stdout.write(JSON.stringify(require("/tmp/_pp.js")))']))
json.dump(pp, open(f'{out}/privacy.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
# terms (translations.ts, de/en blocks)
tr = open(f'{APP}/constants/translations.ts', encoding='utf8').read()
def block(lang):
    m = re.search(r'\n  %s: \{(.*?)\n  \},' % lang, tr, re.S); return m.group(1)
def val(b, key):
    m = re.search(r"'%s':\s*(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')" % re.escape(key), b)
    s = m.group(1)[1:-1]
    return s.encode().decode('unicode_escape').encode('latin-1').decode('utf8') if '\\' in s else s
keys = ['acceptance','eligibility','account','license','aiAccuracy','noLegalAdvice','prohibited','fees','data','liability','changes','contact']
terms = {l: [{'title': val(block(l), f'terms.section.{k}.title'), 'body': val(block(l), f'terms.section.{k}.body')} for k in keys] for l in ('de','en')}
json.dump(terms, open(f'{out}/terms.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
# faq
fq = open(f'{APP}/constants/localizedFaq.ts', encoding='utf8').read()
faq = {}
for l in ('de','en'):
    m = re.search(r'\n  %s: \[(.*?)\n  \],' % l, fq, re.S)
    items = re.findall(r"question:\s*'((?:[^'\\]|\\.)*)',\s*answer:\s*'((?:[^'\\]|\\.)*)'", m.group(1))
    faq[l] = [{'q': q.replace("\\'", "'"), 'a': a.replace("\\'", "'")} for q, a in items]
json.dump(faq, open(f'{out}/faq.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print({k: len(v['de']) if isinstance(v, dict) else 0 for k, v in [('privacy', pp), ('terms', terms), ('faq', faq)]})
