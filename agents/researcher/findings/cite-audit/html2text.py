# Extract main article text from a saved learn.microsoft.com page (run with python3 -I).
import html.parser, re, sys
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.inmain=0; s.skip=0; s.out=[]
    def handle_starttag(s,t,a):
        if t=='main': s.inmain+=1
        if t in('script','style','nav'): s.skip+=1
        if s.inmain and t in('h1','h2','h3','h4','p','li','tr','br'): s.out.append('\n')
        if s.inmain and t in('h1','h2','h3','h4'): s.out.append('## ')
    def handle_endtag(s,t):
        if t=='main': s.inmain-=1
        if t in('script','style','nav'): s.skip-=1
    def handle_data(s,d):
        if s.inmain and not s.skip: s.out.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8',errors='replace').read())
    t=re.sub(r'[ \t]+',' ',''.join(p.out)); t=re.sub(r'\n\s*\n+','\n',t)
    open(f[:-5]+'.txt','w').write(t)
    m=re.search(r'"(?:ms\.date|updated_at)"\s*content="([^"]+)"|name="ms.date" content="([^"]+)"', open(f,errors='replace').read())
    print(f, len(t.split()), 'words; ms.date', m.group(1) or m.group(2) if m else '?')
