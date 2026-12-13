"""Build the offline edition from trusted, reviewed Markdown and SVG."""
from html import escape, unescape
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree

root = Path(__file__).resolve().parent
folder = root / 'what-the-diff-doesnt-tell-you'
md = (folder / 'article.md').read_text(encoding='utf-8')
for name, block in zip(('intent','decisions'), re.findall(r'```yaml\n(.*?)```',md,re.S), strict=True):
    if block != (root.parent / 'examples' / (name+'.yaml')).read_text():
        raise ValueError('Sync the YAML in article.md with '+name+'.yaml')
body = subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none','--no-highlight'],
                      input=md, capture_output=True, text=True, check=True).stdout
headline, subtitle, body = body.split('\n',2)
headline = re.sub('<[^>]+>', '', headline)
subtitle = re.sub('<[^>]+>', '', subtitle)
toc = []
def chapter(m):
    slug, text = m.groups()
    num = f'{len(toc)+1:02}'
    toc.append(f'<a href="#{slug}"><span>{num}</span>{text}</a>')
    return f'<h2 id="{slug}"><small>{num} / 12</small>{text}</h2>'

def figure(m):
    src, caption = m.groups()
    svg = (folder / src).read_text().strip()
    ElementTree.fromstring(svg)
    return f'<figure>{svg}<figcaption>{caption}</figcaption></figure>'

files = iter(['intent.yaml','decisions.yaml'])
def code(m):
    raw = unescape(m[1]).rstrip('\n')
    name = next(files)
    colored = re.sub(r'^( *(?:- )?)([a-z_]+:)', r'\1<span>\2</span>',escape(raw),flags=re.M)
    return f'''<div class="listing"><div>{name}<button type="button" class="copy" aria-live="polite">Copy YAML</button></div>
<pre tabindex="0"><code>{colored}</code></pre></div>'''

body = re.sub('<h2 id="([^"]+)">(.+?)</h2>',chapter,body)
if len(toc)!=12:
    raise ValueError("Review chapter numbering")
body = re.sub(r'<p><img src="(diagrams/[-a-z]+.svg)" alt="[^"]*" /></p>\s*<p><em>(Figure .+?)</em></p>',figure,body)
if body.count('<figure>') != 7:
    raise ValueError('Check diagrams and captions')
body = re.sub('<pre class="yaml"><code>(.*?)</code></pre>',code,body,flags=re.S)
body = body.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
for title in ['Feature intent','Decision log']:
    body = body.replace('<blockquote>',f'<blockquote class="definition"><small>{title}</small>',1)
page = (root/'template.html').read_text()
for key, value in [('TITLE',headline),('SUBTITLE',subtitle),('TOC','\n'.join(toc)),('BODY',body)]:
    page = page.replace('{{'+key+'}}',value)
(folder/'index.html').write_text(page,encoding='utf-8')
