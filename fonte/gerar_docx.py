import re,html,sys,subprocess
s=open(sys.argv[1]).read()
def txt(x):
    x=re.sub(r'<br\s*/?>',' · ',x); x=re.sub(r'<b>(.*?)</b>',r'**\1**',x); x=re.sub(r'<[^>]+>','',x); return html.unescape(re.sub(r'\s+',' ',x)).strip()
h1=txt(re.search(r'<h1>(.*?)</h1>',s).group(1)); t=txt(re.search(r'<div class="t">(.*?)</div>',s).group(1)); sub=txt(re.search(r'<div class="s">(.*?)</div>',s).group(1))
contacts=' · '.join(txt(x) for x in re.findall(r'<span>(.*?)</span>',re.search(r'<div class="c">(.*?)</div>',s,re.S).group(1)))
md=f'---\ntitle: "{h1}"\nsubtitle: "{t} — {sub}"\n---\n\n{contacts}\n\n# Resumo\n\n'
for p in re.findall(r'<p>(.*?)</p>',re.search(r'<div class="sum">(.*?)</div>',s,re.S).group(1),re.S): md+=txt(p)+'\n\n'
md+='# Experiência profissional\n\n'
for j in re.findall(r'<div class="job">(.*?)</ul>\s*</div>',s,re.S):
    md+=f'## {txt(re.search(r"<div class=.co.>(.*?)</div>",j,re.S).group(1))}\n\n'
    for role,d in re.findall(r'<div class="rl"><div><b>(.*?)</b>.*?class="d">(.*?)</span>',j,re.S): md+=f'**{txt(role)}** — {txt(d)}  \n'
    c=re.search(r'<div class="cli">(.*?)</div>',j)
    if c: md+=f'*{txt(c.group(1))}*\n'
    for ck,cp in re.findall(r'<div class="ck">(.*?)</div>\s*<p>(.*?)</p>',j,re.S): md+=f'\n**{txt(ck)}:** {txt(cp)}\n'
    md+='\n'+''.join('- '+txt(li)+'\n' for li in re.findall(r'<li>(.*?)</li>',j,re.S))+'\n'
md+='# Competências\n\n'
for b,sp in re.findall(r'<div class="cp"><b>(.*?)</b><span>(.*?)</span>',s): md+=f'- **{txt(b)}:** {txt(sp)}\n'
md+='\n# Stack técnica\n\n'
for g,tags in re.findall(r'<div class="gh">(.*?)</div>\s*<div class="tags">(.*?)</div>',s,re.S):
    md+=f'- **{txt(g)}:** '+', '.join(txt(x) for x in re.findall(r'<span[^>]*>(.*?)</span>',tags))+'\n'
side=' '.join(s.split('<aside class="side">')[1:])
for sec in ['Formação','Certificações','Certificação','Domínios']:
    if '<h2>'+sec+'</h2>' in side:
        part=side.split('<h2>'+sec+'</h2>')[1].split('<h2>')[0]
        md+='\n# '+sec+'\n\n'
        bg=re.search(r'<div class="big"><b>(.*?)</b><span>(.*?)</span>',part)
        if bg: md+='- **'+txt(bg.group(1))+'** — '+txt(bg.group(2).replace('<br>',' '))+'\n'
        md+=''.join('- '+txt(x)+'\n' for x in re.findall(r'<div class="ql">(.*?)</div>',part))
        tg=re.findall(r'<span class="tg[^"]*">(.*?)</span>',part)
        if tg and sec=='Domínios': md+='- '+', '.join(txt(x) for x in tg)+'\n'
md+='\n# Formação acadêmica\n\n'
for b,sp in re.findall(r'<div class="ed"><b>(.*?)</b><span>(.*?)</span>',s,re.S): md+=f'- **{txt(b)}** — {txt(sp)}\n'
q=re.findall(r'<span class="y">(.*?)</span><span>(.*?)</span>',s)
if q: md+='\n# Qualificações complementares\n\n'
md+=''.join(f'- {y} — {txt(x)}\n' for y,x in re.findall(r'<span class="y">(.*?)</span><span>(.*?)</span>',s))
idi=s.split('<h2>Idiomas</h2>')[1].split('<h2>')[0]
md+='\n# Idiomas\n\n'+''.join('- '+txt(x)+'\n' for x in re.findall(r'<div class="ql">(.*?)</div>',idi))
md=re.sub(r'\n# [^\n]+\n\s*(?=\n# |\Z)','\n',md)
open(sys.argv[2]+'.md','w').write(md)
subprocess.run(['pandoc',sys.argv[2]+'.md','-o',sys.argv[2]],check=True)
