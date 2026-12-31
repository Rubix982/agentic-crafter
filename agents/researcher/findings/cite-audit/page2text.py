# Plain text from a saved HTML page, keeping what a quote needs to be exact (run with python3 -I).
# Usage: python3 -I page2text.py IN.html OUT.txt
# Keeps emphasis as *italic*, **bold** and `code`, because the meaning of a quote can depend on it (Orwell italicises
# the stock phrases he mentions). Drops scripts, navigation, headers and footers, and Google's "Page Summary" panel,
# which the page marks "Generated with AI" and is not the course text. Asides (notes) are kept. Distill footnotes
# (<d-footnote>) are moved to a numbered list at the end, with [n] where they were; citation markers (<d-cite>) are
# dropped, since their numbers are made by the page's script.
import html.parser, sys
SKIP = {'script', 'style', 'nav', 'header', 'footer', 'noscript', 'svg', 'form', 'button', 'devsite-key-takeaways-panel'}
BLOCK = {'h1', 'h2', 'h3', 'h4', 'p', 'li', 'tr', 'br', 'div', 'pre', 'blockquote', 'dt', 'dd', 'td', 'aside'}
MARK = {'em': '*', 'i': '*', 'strong': '**', 'b': '**', 'code': '`'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.skip = 0; s.pre = 0; s.out = []; s.stack = []; s.notes = []
    def handle_starttag(s, t, a):
        if t in SKIP: s.skip += 1
        if s.skip: return
        if t == 'pre': s.pre += 1
        if t == 'd-cite':                                   # drop the marker and the space before it
            s.skip += 1; text = ''.join(s.out).rstrip(' '); s.out = [text]; return
        if t == 'd-footnote': s.stack.append(s.out); s.out = []; return
        if t in BLOCK: s.out.append('\n')
        if t in ('h1', 'h2', 'h3', 'h4'): s.out.append('## ')
        if t in MARK: s.out.append(MARK[t])
    def handle_endtag(s, t):
        if t == 'd-cite' and s.skip: s.skip -= 1; return
        if t in SKIP and s.skip: s.skip -= 1; return
        if s.skip: return
        if t == 'pre' and s.pre: s.pre -= 1
        if t == 'd-footnote' and s.stack:
            s.notes.append(' '.join(''.join(s.out).split())); s.out = s.stack.pop(); s.out.append(f'[{len(s.notes)}]'); return
        if t in BLOCK: s.out.append('\n')                  # the end of a block ends the line too
        if not s.skip and t in MARK:  # a closing mark goes before trailing spaces: "*Operators,* or", not "*Operators, *or"
            text = ''.join(s.out); body = text.rstrip(' '); s.out = [body, MARK[t], ' ' * (len(text) - len(body))]
    def handle_data(s, d):
        if s.skip: return
        if not s.pre: d = d.replace('\n', ' ')  # a line break in the HTML source is a space, not a new paragraph
        if s.out and s.out[-1] in MARK.values() and d[:1].isspace():  # an opening mark goes after leading spaces
            s.out.insert(len(s.out) - 1, ' '); d = d.lstrip()
        s.out.append(d)
p = P(); p.feed(open(sys.argv[1], encoding='utf-8', errors='replace').read())
lines = [' '.join(l.split()) for l in ''.join(p.out).split('\n')]
if p.notes: lines += ['', '== Footnotes (from the page, numbered here in order) =='] + [f'[{i}] {n}' for i, n in enumerate(p.notes, 1)]
open(sys.argv[2], 'w').write('\n'.join(l for l in lines if l) + '\n')
