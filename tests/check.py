from html.parser import HTMLParser
import re
from pathlib import Path
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if 'href' in a and a['href'].startswith('#') and len(a['href'])>1: self.links.append(a['href'][1:])
page=Page(); root=Path(__file__).resolve().parents[1]; source=(root/'index.html').read_text()
page.feed(source)
assert set(page.links)<=page.ids, set(page.links)-page.ids
assert not re.search(r'\b\d{2}[A-Z]-?\d{4}\b', source) and 'C:\\Users' not in source
print('Static link and privacy checks passed.')

assert 'method="dialog"' in source and 'onsubmit="return false;"' in source
assert 'type="password"' not in source and 'type="file"' not in source
print('Non-submitting demo form checks passed.')
