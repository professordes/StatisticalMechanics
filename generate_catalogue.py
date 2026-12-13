import json
import re
from pathlib import Path
from html import escape
from urllib.parse import quote

root = Path('dist/files')
if not root.is_dir():
    raise SystemExit('Missing dist/files: run JupyterLite build first')

def metadata(path):
    nb = json.loads(path.read_text(encoding='utf-8'))
    md = [''.join(c.get('source', '')) for c in nb.get('cells', []) if c.get('cell_type') == 'markdown']
    title = path.stem.replace('_', ' ')
    description = ''
    if md:
        lines = md[0].splitlines()
        heading = next((s for s in lines if re.match(r'^#\s+', s)), '')
        if heading:
            title = heading.lstrip('# ').strip()
        description = next((s.strip() for s in lines if s.strip() and not s.lstrip().startswith(('#', '!', '<', '['))), '')[:350]
    key = (title + ' ' + path.stem).lower()
    if any(s in key for s in ('fracton', 'x-cube', 'x_cube', 'stabilizer')): category = 'Fractons and quantum codes'
    elif any(s in key for s in ('ising', 'potts', 'tasep', 'pasep', 'abc', 'vertex', 'arctic', 'zero.range', 'zrp', 'condensation', 'domino')) or 'zero_range' in key: category = 'Statistical mechanics'
    elif 'browser' in key: category = 'Diagnostics'
    else: category = 'Mathematical physics and other topics'
    return title, description, category

cards = []
for path in sorted(root.rglob('*.ipynb')):
    if '.ipynb_checkpoints' in path.parts: continue
    title, description, category = metadata(path)
    rel = path.relative_to(root).as_posix()
    url = quote(rel, safe='/')
    cards.append(f'<article data-category="{escape(category)}"><small>{escape(category)}</small><h2>{escape(title)}</h2><p>{escape(description)}</p><p class="filename">{escape(rel)}</p><a class="run" href="lab/index.html?path={quote(rel, safe="")}" target="_blank" rel="noopener">Run notebook</a> <a href="files/{url}" download>Download</a></article>')
if not cards: raise SystemExit('No notebooks found in dist/files; check build and contents directory')
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Computational Statistical Mechanics</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef3f8;color:#18334f;font:16px/1.5 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:24px}h1{font-size:clamp(1.7rem,4vw,2.5rem)}a{color:#145c9e}input,select{font:inherit;padding:10px;border:1px solid #aabccc;border-radius:6px;max-width:100%}.controls{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}input{flex:1;min-width:180px}#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:16px}article{background:white;border:1px solid #d5e0ea;border-radius:10px;padding:20px;overflow-wrap:anywhere}article[hidden]{display:none}h2{font-size:1.2rem;margin:8px 0}small,.filename{color:#53677a;font-size:.85rem}.run{display:inline-block;background:#174b7b;color:white;padding:8px 12px;border-radius:5px;text-decoration:none;margin-right:8px}footer{margin-top:30px;font-size:.9rem}</style></head><body><main><h1>Computational Statistical Mechanics</h1><p>Interactive Python notebooks running in your browser.</p><a href="lab/index.html" target="_blank" rel="noopener">Open JupyterLab</a><div class="controls"><input id="search" type="search" placeholder="Search notebooks" aria-label="Search notebooks"><select id="category" aria-label="Subject category"><option value="">All subjects</option></select></div><p id="count" aria-live="polite"></p><section id="cards">''' + '\n'.join(cards) + '''</section><footer>Notebook catalogue generated automatically from the published JupyterLite files.</footer></main><script>
const cards=[...document.querySelectorAll('article')], search=document.querySelector('#search'), category=document.querySelector('#category');
for(const name of [...new Set(cards.map(c=>c.dataset.category))].sort()){category.add(new Option(name,name));}
function filter(){let n=0;for(const c of cards){c.hidden=!(c.textContent.toLowerCase().includes(search.value.toLowerCase())&&(!category.value||c.dataset.category===category.value));if(!c.hidden)n++;}document.querySelector('#count').textContent=n+' of '+cards.length+' notebooks';}search.addEventListener('input',filter);category.addEventListener('change',filter);filter();</script></body></html>'''
Path('dist/landing.html').write_text(page, encoding='utf-8')
print(f'Generated catalogue with {len(cards)} notebooks')
