# Plain text from a saved HTML page: drops script, style, nav, header, footer, aside (run with python3 -I).
# Usage: python3 -I page2text.py IN.html OUT.txt
import html.parser, sys
SKIP = {'script', 'style', 'nav', 'header', 'footer', 'aside', 'noscript', 'svg', 'form', 'button'}
BLOCK = {'h1', 'h2', 'h3', 'h4', 'p', 'li', 'tr', 'br', 'div', 'pre', 'blockquote', 'dt', 'dd', 'td'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.skip = 0; s.out = []
    def handle_starttag(s, t, a):
        if t in SKIP: s.skip += 1
        if t in BLOCK: s.out.append('\n')
        if t in ('h1', 'h2', 'h3', 'h4') and not s.skip: s.out.append('## ')
    def handle_endtag(s, t):
        if t in SKIP and s.skip: s.skip -= 1
    def handle_data(s, d):
        if not s.skip: s.out.append(d)
p = P(); p.feed(open(sys.argv[1], encoding='utf-8', errors='replace').read())
lines = [' '.join(l.split()) for l in ''.join(p.out).split('\n')]
open(sys.argv[2], 'w').write('\n'.join(l for l in lines if l) + '\n')
