#!/usr/bin/env python3
"""Gera o site-portfólio de Ana Paula Lemos (index + páginas de case) em ./site."""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'site'
SITE = 'https://anapaulalemos.github.io/'
LINKEDIN = 'https://www.linkedin.com/in/ana-paula-silva-lemos'
EMAIL = 'ana.slemmos@gmail.com'

ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 21h14"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 11-.01 5 2.5 2.5 0 01.01-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.5c0-1.3-.02-3-1.83-3-1.83 0-2.11 1.43-2.11 2.9V21H9z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'

def head(title, desc, root, url):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#FAF9F6">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css">
<script>try{{const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
'''

def nav(root):
    h = '' if root == '' else root + 'index.html'
    links = [('Cases', '#cases'), ('Como trabalho', '#processo'), ('Trajetória', '#trajetoria'), ('Sobre', '#sobre'), ('Contato', '#contato')]
    a = ''.join(f'<a href="{h}{x}">{n}</a>' for n, x in links)
    return f'''<nav id="nav"><div class="wrap navin">
  <a class="logo" href="{h or '#top'}"><i>AP</i>Ana Paula Lemos</a>
  <div class="links">{a}</div>
  <div class="navr">
    <button class="theme" id="theme" aria-label="Alternar tema claro/escuro"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 000 18z" fill="currentColor"/></svg></button>
    <a class="btn pri" href="{root}CV.pdf" target="_blank" rel="noopener">{ICON_DL}Currículo</a>
  </div>
  <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false">☰</button>
</div></nav>
<div class="drawer" id="drawer">{a}<a href="{root}CV.pdf" target="_blank" rel="noopener">Baixar currículo (PDF)</a></div>
'''

FOOT = f'''<footer><div class="wrap"><span>© <span id="yr"></span> Ana Paula Lemos · São Paulo, SP</span><span>Senior Product Manager · Pagamentos, Dados e IA</span></div></footer>
<script>
(() => {{
  document.getElementById('yr').textContent = new Date().getFullYear();
  const nav = document.getElementById('nav'), b = document.getElementById('burger');
  const sc = () => nav.classList.toggle('solid', scrollY > 10); addEventListener('scroll', sc, {{passive:true}}); sc();
  b.addEventListener('click', () => {{ const o = document.body.classList.toggle('open'); b.setAttribute('aria-expanded', o); }});
  document.querySelectorAll('#drawer a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('open')));
  document.getElementById('theme').addEventListener('click', () => {{
    const root = document.documentElement;
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
    try {{ localStorage.setItem('theme', root.dataset.theme); }} catch (e) {{}}
  }});
  const io = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}), {{threshold:.1}});
  document.querySelectorAll('.reveal').forEach(r => io.observe(r));
}})();
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ cases
CASES = [
 dict(slug='tarifacao-pagamentos', short='Tarifação de pagamentos com cartão',
  tags=[('Pagamentos','t'),('iti Itaú',''),('Estratégia','n')],
  title='Tornar sustentável uma <em>funcionalidade gratuita</em> de alto uso — sem perder o cliente',
  tldr='No iti, a tarifação do pagamento de contas com cartão de crédito — funcionalidade de alto uso, antes gratuita — reduziu <strong>cerca de R$ 20 milhões por mês em custos</strong>, com um plano de comunicação, atendimento e retenção para proteger a base.',
  meta=[('Empresa','iti Itaú'),('Período','2021 – 2023'),('Papel','Senior PM · Customer Experience'),('Time','iOS, Android, backend, QA, acessibilidade, UX')],
  card_metric=('~R$ 20MM','por mês em custos reduzidos'),
  sections=[
   ('Contexto', '<p>No <strong>iti</strong>, banco digital do Itaú, eu era Senior Product Manager de Customer Experience na jornada de <strong>pagamentos via Pix</strong>, que podiam ser feitos com saldo em conta ou com <strong>cartão de crédito</strong>.</p>'),
   ('O desafio', '<p>O pagamento de contas com cartão de crédito era uma funcionalidade de <strong>alto uso e gratuita</strong>. Para a sustentabilidade do negócio, ela passaria a ser tarifada — uma decisão com impacto direto em quem já usava o recurso.</p><ul><li><strong>Negócio:</strong> reduzir o custo da operação.</li><li><strong>Cliente:</strong> evitar ruptura de confiança e cancelamentos (churn) em uma mudança sensível.</li></ul>'),
   ('Meu papel', '<p>Liderei o squad <strong>por influência</strong>, sem autoridade formal, e conduzi o alinhamento entre tecnologia, marketing, atendimento, negócios e jurídico para uma execução coordenada.</p>'),
   ('Abordagem e decisões', '<div class="flow"><div><b>1 · Decisão</b>Tarifar como movimento estratégico de sustentabilidade</div><div><b>2 · Comunicação</b>Plano proativo com o time de marketing</div><div><b>3 · Atendimento</b>Scripts estruturados e validados com o atendimento</div><div><b>4 · Retenção</b>Ações para reduzir churn e preservar a base</div></div><ul><li>Gestão de risco e impacto ao cliente tratada como parte do produto, não como etapa final.</li><li>Métricas e dashboards acompanhando a evolução do produto para orientar as decisões.</li></ul>'),
   ('Resultado', '<div class="result"><b class="big">~R$ 20 milhões/mês</b><span>de redução em custos</span></div>'),
   ('O que este case mostra', '<ul><li><strong>Visão de negócio</strong>: decisões de monetização e sustentabilidade.</li><li><strong>Gestão de risco</strong> e cuidado com a experiência do cliente em uma mudança impopular.</li><li><strong>Coordenação de stakeholders</strong> de áreas muito diferentes.</li></ul>'),
  ]),
 dict(slug='categorizacao-transacoes', short='Categorização automática de transações',
  tags=[('Gestão financeira','t'),('Itaú Unibanco',''),('Discovery','n')],
  title='Do manual ao automático: <em>categorizar transações</em> para engajar na gestão financeira',
  tldr='No Itaú, levei de ponta a ponta a <strong>automação da categorização de transações financeiras</strong>, antes manual — menos fricção na jornada, mais escala, dados consistentes e impacto positivo na ativação e no engajamento.',
  meta=[('Empresa','Itaú Unibanco'),('Período','2021'),('Papel','Senior PM · End-to-end'),('Time','iOS, Android, QA, acessibilidade, design')],
  card_metric=None,
  card_list=['Menos fricção na jornada','Escala e eficiência operacional','Dados mais consistentes','Mais ativação e engajamento'],
  sections=[
   ('Contexto', '<p>Solução de <strong>gestão financeira</strong> do Itaú. Atuei como Senior PM <strong>end-to-end</strong>: discovery, desenvolvimento e entrega, definindo funcionalidades e a evolução do produto com foco em valor para o cliente e impacto no negócio.</p>'),
   ('O problema', '<p>A <strong>categorização das transações era manual</strong>. Isso gerava fricção para o usuário, limitava a escala da operação e deixava os dados menos consistentes — enfraquecendo a própria proposta de organizar as finanças.</p>'),
   ('Meu papel', '<p>Conduzi o produto da descoberta à entrega, junto com design, e facilitei planning, refinamento e retrospectiva de um squad com iOS, Android, QA e especialistas em acessibilidade.</p>'),
   ('Abordagem e decisões', '<div class="flow"><div><b>Discovery</b>Pesquisas e validação de hipóteses com usuários</div><div><b>Estratégia</b>Direcionamento e roadmap por valor e impacto</div><div><b>Priorização</b>Backlog por valor para o cliente</div><div><b>Entrega</b>Squad multidisciplinar e acessível</div></div>'),
   ('Resultado', '<div class="result"><ul><li>Redução de fricção e melhor experiência na jornada</li><li>Ganho de escala e eficiência operacional</li><li>Mais qualidade e consistência dos dados</li><li>Impacto positivo na ativação e no engajamento da gestão financeira</li></ul></div>'),
   ('O que este case mostra', '<ul><li><strong>Discovery orientado a hipóteses</strong> em parceria com design.</li><li><strong>Automação como alavanca de produto</strong>: experiência, operação e dados ao mesmo tempo.</li><li>Atenção a <strong>acessibilidade</strong> no time desde o início.</li></ul>'),
  ]),
 dict(slug='apis-dados-lgpd', short='APIs de dados e governança LGPD',
  tags=[('Produto de dados','t'),('Itaú Unibanco',''),('Technical PM','n')],
  title='Produto de dados: <em>APIs de integração</em> com governança da LGPD',
  tldr='Como Technical / Data PM, defini a estratégia de <strong>APIs e estruturas de dados</strong> para gestão financeira e <strong>compliance com a LGPD</strong> — conexão, processamento e distribuição de dados para consumo em app e web.',
  meta=[('Empresa','Itaú Unibanco'),('Período','2019 – 2020'),('Papel','Technical / Data PM'),('Time','Engenharia de dados, arquitetura, cloud')],
  card_metric=None,
  card_list=['APIs de integração e governança LGPD','Dados para consumo em app e web','Documentação com rastreabilidade'],
  sections=[
   ('Contexto', '<p>Atuei junto à <strong>engenharia de dados</strong> na construção de APIs de integração e governança da <strong>LGPD</strong> e da solução de gestão financeira: conexão, processamento e distribuição de dados para consumo.</p>'),
   ('O desafio', '<p>Produtos de dados atendem muitos consumidores e regras ao mesmo tempo. Era preciso equilibrar <strong>valor de negócio</strong>, <strong>viabilidade técnica</strong> e <strong>exigências regulatórias</strong>, com clareza para times de canais (app e web) que dependiam dessas entregas.</p>'),
   ('Meu papel', '<p>Responsável pela <strong>estratégia do produto de dados</strong> e pela orquestração entre negócios, engenharia, arquitetura, cloud e canais.</p>'),
   ('Abordagem e decisões', '<ul><li><strong>Backlog</strong> priorizado por valor de negócio, viabilidade técnica e necessidade regulatória.</li><li><strong>Requisitos e discovery</strong>: tradução de necessidades de negócio em soluções técnicas.</li><li><strong>Documentação de produto</strong> com rastreabilidade e clareza técnica entre as áreas.</li><li>Alinhamento contínuo com stakeholders internos e externos sobre escopo e prioridades.</li></ul>'),
   ('Entregas', '<div class="result"><ul><li>APIs de integração e governança da LGPD</li><li>Estruturas de dados para a gestão financeira</li><li>Dados distribuídos para consumo por app e web</li></ul></div>'),
   ('O que este case mostra', '<ul><li><strong>PM técnica</strong>: fluência em APIs, dados e arquitetura — herança de 5 anos como engenheira.</li><li><strong>Produto regulado</strong>: compliance como requisito de produto.</li><li><strong>Plataforma</strong>: pensar em quem consome os dados, não só em quem usa o app.</li></ul>'),
  ]),
 dict(slug='paralelos', short='PARALELOS — projeto independente',
  tags=[('Projeto independente','t'),('PUC-SP',''),('0 → 1','n')],
  title='PARALELOS: uma plataforma para <em>aprender arte</em> de forma cocriada',
  tldr='No TCC da pós em Arte, Crítica e Curadoria (PUC-SP, 2025), concebi uma <strong>plataforma digital</strong> para ampliar o engajamento do público com instituições culturais — da pesquisa de comportamento à <strong>prototipação e validação</strong>.',
  meta=[('Contexto','Pós-graduação PUC-SP'),('Período','2025'),('Papel','Autora · produto 0→1'),('Etapas','Pesquisa → validação')],
  card_metric=None,
  card_list=['Pesquisa de comportamento e tendências','Concepção e prototipação','Validação da solução'],
  sections=[
   ('Contexto', '<p>Durante a <strong>pausa planejada</strong> (2023–2025), cursei a pós em Arte, Crítica e Curadoria na PUC-SP e fiz a curadoria de uma exposição para a <strong>Cutrale</strong>. O TCC virou um exercício completo de produto do zero.</p>'),
   ('A oportunidade', '<p>Instituições de arte querem relações contínuas com o público, mas a experiência costuma ser pontual e pouco participativa. A proposta: uma plataforma de <strong>aprendizado cocriado e contextualizado</strong> das histórias da arte, que fortaleça o <strong>pertencimento</strong>.</p>'),
   ('Abordagem', '<div class="flow"><div><b>Pesquisa</b>Comportamento dos usuários e tendências de mercado</div><div><b>Princípios</b>UX, democratização do acesso, cocriação e contexto</div><div><b>Concepção</b>Desenho da plataforma e da experiência</div><div><b>Validação</b>Prototipação e validação da solução</div></div>'),
   ('Paralelos com produto', '<p>A curadoria e o projeto exercitaram o que faço como PM: <strong>análise, recorte de escopo, priorização, colaboração multidisciplinar, desenho da experiência do público</strong> e definição de métricas de acompanhamento.</p>'),
   ('O que este case mostra', '<ul><li><strong>Produto 0 → 1</strong> com ciclo completo de descoberta e validação.</li><li><strong>Narrativa e repertório</strong> além da tecnologia — útil para produtos centrados em pessoas.</li><li>Continuidade da prática de produto durante a pausa.</li></ul>'),
  ]),
]

def case_card(c, feat=False):
    tags = ''.join(f'<span class="tag {k}">{t}</span>' for t, k in c['tags'])
    if c.get('card_metric'):
        side = f'<div class="metric"><b class="gt">{c["card_metric"][0]}</b><span>{c["card_metric"][1]}</span></div>'
    else:
        side = '<div class="metric"><ul>' + ''.join(f'<li>{x}</li>' for x in c['card_list']) + '</ul></div>'
    import re
    tl = re.sub(r'<[^>]+>', '', c['tldr'])
    if feat:
        return f'<a class="case feat reveal" href="cases/{c["slug"]}.html"><div style="display:flex;flex-direction:column;gap:12px"><div class="tags">{tags}</div><h3>{c["short"]}</h3><p>{tl}</p><span class="more">Ler o case →</span></div>{side}</a>'
    return f'<a class="case reveal" href="cases/{c["slug"]}.html"><div class="tags">{tags}</div><h3>{c["short"]}</h3><p>{tl}</p>{side}<span class="more">Ler o case →</span></a>'

def case_page(i, c):
    tags = ''.join(f'<span class="tag {k}">{t}</span>' for t, k in c['tags'])
    meta = ''.join(f'<div><small>{a}</small><span>{b}</span></div>' for a, b in c['meta'])
    body = ''.join(f'<h2><span class="n">{n:02d}</span>{t}</h2>{h}' for n, (t, h) in enumerate(c['sections'], 1))
    prev_c = CASES[i - 1] if i > 0 else None
    next_c = CASES[i + 1] if i + 1 < len(CASES) else None
    nx = '<div class="next">'
    nx += f'<a href="{prev_c["slug"]}.html">← Case anterior<b>{prev_c["short"]}</b></a>' if prev_c else '<a href="../index.html#cases">← Voltar<b>Todos os cases</b></a>'
    nx += f'<a href="{next_c["slug"]}.html" style="text-align:right">Próximo case →<b>{next_c["short"]}</b></a>' if next_c else '<a href="../index.html#contato" style="text-align:right">Gostou? →<b>Vamos conversar</b></a>'
    nx += '</div>'
    import re
    plain = re.sub(r'<[^>]+>', '', c['title'])
    html = head(f'{plain} · Ana Paula Lemos', re.sub(r'<[^>]+>', '', c['tldr']), '../', SITE + f'cases/{c["slug"]}.html') + nav('../')
    html += f'''<main>
<div class="wrap narrow crumb"><a href="../index.html#cases">Cases</a> / {c["short"]}</div>
<header class="wrap narrow chead">
  <div class="tags">{tags}</div>
  <h1>{c["title"]}</h1>
  <div class="tldr"><b class="l">TL;DR</b>{c["tldr"]}</div>
  <div class="meta">{meta}</div>
</header>
<article class="wrap narrow cbody">
{body}
<p class="note">Informações públicas e de alto nível, sem dados confidenciais das empresas. Detalhes adicionais em conversa.</p>
{nx}
</article>
</main>
'''
    return html + FOOT

def index():
    feat = case_card(CASES[0], True)
    rest = ''.join(case_card(c) for c in CASES[1:-1]) + case_card(CASES[-1], True)
    h = head('Ana Paula Lemos · Senior Product Manager', 'Senior Product Manager com background de engenharia: pagamentos via Pix, produtos de dados e IA. Cases do iti Itaú e do Itaú Unibanco.', '', SITE) + nav('')
    h += f'''<main id="top">
<header class="hero"><div class="wrap grid">
  <div>
    <div class="mono">Senior Product Manager · Pagamentos, Dados e IA</div>
    <h1>Produtos que equilibram <em class="s">cliente</em>, <em class="s">negócio</em> e <em class="s">tecnologia</em>.</h1>
    <p class="lead">Sou Ana Paula. Comecei como engenheira de software no Itaú e virei Product Manager de produtos de dados, gestão financeira e pagamentos via Pix no iti. Hoje foco em <strong>produtos de IA, dados e fintech</strong>.</p>
    <div class="ctas">
      <a class="btn pri" href="#cases">Ver cases</a>
      <a class="btn" href="CV.pdf" target="_blank" rel="noopener">{ICON_DL}Currículo</a>
      <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">{ICON_IN}LinkedIn</a>
    </div>
  </div>
  <aside class="impact reveal">
    <div class="who"><div class="av">AP<img src="foto.jpg" alt="" onerror="this.classList.add('off')"></div><div><b>Ana Paula Lemos</b><span>São Paulo, SP · Senior PM</span></div></div>
    <div class="kpis">
      <div class="kpi big"><b>~R$ 20MM/mês</b><span>em custos reduzidos com a tarifação de pagamentos com cartão no iti</span></div>
      <div class="kpi"><b>8+ anos</b><span>em tecnologia no Itaú e no iti</span></div>
      <div class="kpi"><b>5 anos</b><span>como engenheira de software antes de produto</span></div>
      <div class="kpi"><b>3 frentes</b><span>dados e APIs, gestão financeira e Pix</span></div>
      <div class="kpi"><b>IA</b><span>PM for AI &amp; Data Science (2026)</span></div>
    </div>
    <div class="status"><i></i>Aberta a oportunidades em Produto</div>
  </aside>
</div></header>

<div class="strip"><div class="wrap"><small>Onde construí e aprendi</small><b>iti Itaú</b><b>Itaú Unibanco</b><b>Insper</b><b>USP</b><b>PUC-SP</b></div></div>

<section id="cases"><div class="wrap">
  <div class="sh reveal"><div><div class="mono">01 · cases selecionados</div><h2>Problema, decisão, <em>resultado</em>.</h2></div><p>Cada case mostra o contexto, o meu papel, as decisões e o que mudou.</p></div>
  <div class="cases">{feat}{rest}</div>
</div></section>

<section id="processo" class="alt"><div class="wrap">
  <div class="sh reveal"><div><div class="mono">02 · como eu trabalho</div><h2>Do problema ao <em>impacto</em>.</h2></div></div>
  <div class="proc">
    <div class="step reveal"><div class="n">01 · discovery</div><h3>Hipóteses antes de soluções</h3><p>Entrevistas, pesquisa e validação com clientes, sempre ao lado de UX Design e Research.</p></div>
    <div class="step reveal"><div class="n">02 · estratégia</div><h3>Priorizar por impacto</h3><p>Roadmap e backlog guiados por valor para o cliente, resultado de negócio e exigências regulatórias.</p></div>
    <div class="step reveal"><div class="n">03 · entrega</div><h3>Engenharia como parceira</h3><p>Background técnico para discutir trade-offs e traduzir negócio em solução. Liderança por influência no squad.</p></div>
    <div class="step reveal"><div class="n">04 · métricas</div><h3>Decidir com dados</h3><p>Métricas e dashboards acompanhando o produto e orientando a próxima decisão.</p></div>
  </div>
</div></section>

<section id="trajetoria"><div class="wrap">
  <div class="sh reveal"><div><div class="mono">03 · trajetória</div><h2>De engenheira a <em>Product Manager</em>.</h2></div><a class="btn" href="CV.pdf" target="_blank" rel="noopener">{ICON_DL}Currículo completo</a></div>
  <div class="tl">
    <div class="ti cur reveal"><div class="d">2026</div><h3>Product Management for AI &amp; Data Science <span>· 365 Data Science</span></h3><p>Estratégia de produtos de IA e dados: machine learning, ciclo de vida de modelos, governança de dados, métricas, UX para IA e ética em algoritmos.</p></div>
    <div class="ti reveal"><div class="d">2023 – 2025</div><h3>Pausa planejada <span>· pós PUC-SP, curadoria e PARALELOS</span></h3><p>Pós em Arte, Crítica e Curadoria, curadoria de exposição para a Cutrale e o projeto PARALELOS, de produto 0 → 1.</p></div>
    <div class="ti reveal"><div class="d">2021 – 2023</div><h3>Senior Product Manager <span>· iti Itaú</span></h3><p>Customer Experience na jornada de pagamentos via Pix com saldo ou cartão. Tarifação que reduziu ~R$ 20 milhões/mês em custos.</p></div>
    <div class="ti reveal"><div class="d">2021</div><h3>Senior Product Manager · End-to-end <span>· Itaú Unibanco</span></h3><p>Gestão financeira: automação da categorização de transações.</p></div>
    <div class="ti reveal"><div class="d">2019 – 2020</div><h3>Technical / Data Product Manager <span>· Itaú Unibanco</span></h3><p>APIs de integração e governança da LGPD; dados para gestão financeira.</p></div>
    <div class="ti reveal"><div class="d">2014 – 2019</div><h3>Engenheira de Software <span>· Itaú Unibanco</span></h3><p>Prevenção à lavagem de dinheiro (NICE Actimize) e, a partir de 2016, backend com Java, Node.js, Kafka e Cassandra.</p></div>
    <div class="ti reveal"><div class="d">2018 e 2019</div><h3>Professora Auxiliar de Co-Design <span>· Insper</span></h3><p>Do problema ao protótipo com alunos de Engenharia: UX, Design Thinking e front-end.</p></div>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="sh reveal"><div><div class="mono">04 · competências</div><h2>Caixa de <em>ferramentas</em>.</h2></div></div>
  <div class="sk">
    <div class="skc reveal"><h3>Produto</h3><div class="chips"><span class="chip k">Product strategy</span><span class="chip k">Discovery</span><span class="chip">Roadmap</span><span class="chip">Backlog</span><span class="chip">Métricas e dashboards</span><span class="chip">Stakeholders</span><span class="chip">Liderança por influência</span><span class="chip">Gestão de fornecedores</span><span class="chip">Customer Experience</span></div></div>
    <div class="skc reveal"><h3>Dados, IA e engenharia</h3><div class="chips"><span class="chip k">APIs</span><span class="chip k">Produtos de dados</span><span class="chip">LGPD</span><span class="chip">IA e ML (certificação)</span><span class="chip">Java · Spring Boot</span><span class="chip">Node.js</span><span class="chip">Kafka</span><span class="chip">Cassandra</span><span class="chip">SQL</span><span class="chip">Git</span></div></div>
    <div class="skc reveal"><h3>Métodos e ferramentas</h3><div class="chips"><span class="chip k">Jira</span><span class="chip k">Figma</span><span class="chip">Confluence</span><span class="chip">Miro</span><span class="chip">Scrum</span><span class="chip">Lean</span><span class="chip">Design Thinking</span><span class="chip">UX</span><span class="chip">Acessibilidade</span></div></div>
  </div>
</div></section>

<section id="sobre"><div class="wrap">
  <div class="sh reveal"><div><div class="mono">05 · sobre</div><h2>Além do <em>backlog</em>.</h2></div></div>
  <div class="about">
    <div class="reveal">
      <p>Sou formada em <strong>Sistemas de Informação pela USP</strong> e passei mais de 8 anos no ecossistema Itaú. O começo como <strong>engenheira de software</strong> me deu fluência para conversar com a engenharia de igual para igual e decidir trade-offs com mais segurança.</p>
      <p>Como PM, liderei squads com iOS, Android, backend, QA, acessibilidade e UX, alinhando tecnologia, marketing, atendimento, negócios e jurídico — e trabalhando com consultorias parceiras como Zup, BRQ e Accenture.</p>
      <p>Na <strong>pausa planejada</strong> de 2023 a 2025, mergulhei em arte e curadoria. A experiência reforçou o que uso em produto: recorte de escopo, narrativa, priorização e desenho da experiência de quem está do outro lado.</p>
    </div>
    <div class="side-cards">
      <div class="sc reveal"><small>Formação</small><b>Sistemas de Informação · USP</b><span>Conclusão em 2015 · aluna especial do Mestrado (2016) · Iniciação Científica GazePaint (2013/2014)</span></div>
      <div class="sc reveal"><small>Pós-graduação</small><b>Arte, Crítica e Curadoria · PUC-SP</b><span>2025 · TCC PARALELOS</span></div>
      <div class="sc reveal"><small>Certificação</small><b>Product Management for AI &amp; Data Science</b><span>365 Data Science · 2026</span></div>
      <div class="sc reveal"><small>Idiomas</small><b>Português nativo · Inglês intermediário</b><span>Uso profissional com fornecedor internacional</span></div>
    </div>
  </div>
</div></section>

<section class="contact alt" id="contato"><div class="wrap">
  <div class="mono">06 · contato</div>
  <h2>Vamos construir o próximo <em>produto</em>?</h2>
  <p>Aberta a oportunidades como Senior Product Manager em pagamentos, dados, IA e fintech.</p>
  <div class="ctas">
    <a class="btn pri" href="mailto:{EMAIL}">{ICON_MAIL}{EMAIL}</a>
    <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">{ICON_IN}LinkedIn</a>
    <a class="btn" href="CV.pdf" target="_blank" rel="noopener">{ICON_DL}Currículo (PDF)</a>
  </div>
</div></section>
</main>
'''
    return h + FOOT

os.makedirs(f'{OUT}/cases', exist_ok=True)
open(f'{OUT}/index.html', 'w').write(index())
for i, c in enumerate(CASES):
    open(f'{OUT}/cases/{c["slug"]}.html', 'w').write(case_page(i, c))
print('ok', len(CASES), 'cases')
