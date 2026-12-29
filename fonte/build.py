import base64,sys,math,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;s=(R/'fonte/page.html').read_text()
uri=lambda n:'data:image/webp;base64,'+base64.b64encode((R/f'img/{n}.webp').read_bytes()).decode()
F={}
F['LOGO']=''.join(f'<path d="{p}"/>' for p in (R/'fonte/logo.txt').read_text().split('\n'))
F['NAV']=''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in[('servicos','Serviços'),('metodo','Método'),('cases','Projetos'),('clientes','Clientes'),('blog','Blog'),('contato','Contato')])
ic=lambda p:f'<svg class="ic" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
AP='<svg class="logo" viewBox="0 0 187 36" role="img" aria-label="AutoPrime"><use href="#ap"/></svg>'
S=[('Feirões e eventos','Feirões e eventos de vendas','Planejamento, produção e divulgação de feirões de veículos, como o Feirão Alva Carros, com parceiros financeiros e metas de venda.','<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M8 3v4M16 3v4m-7 8 2 2 4-4"/>'),
('Marketing','Marketing para concessionárias','Conteúdo, redes sociais e campanhas que colocam o seu estoque na frente de quem está pronto para comprar.','<path d="M4 10v4a1 1 0 0 0 1 1h3l9 4V5L8 9H5a1 1 0 0 0-1 1ZM8 15l1 5h2.500l-1-4M20 10v4"/>'),
('Tráfego pago','Tráfego pago e geração de leads','Anúncios no Meta e no Google com foco em leads qualificados para financiamento e visitas à loja.','<circle cx="12" cy="12" r="8.500"/><circle cx="12" cy="12" r="4.500"/><circle cx="12" cy="12" r=".8" fill="currentColor"/>'),
('IA no WhatsApp','AutoPrime: IA no WhatsApp','Atendimento 24h que apresenta veículos do estoque e coleta os dados para financiamento. Não perca vendas por demora no atendimento.','<path d="M12 3.500a8.500 8.500 0 0 0-7.300 12.800L3.500 20.500l4.300-1.100A8.500 8.500 0 1 0 12 3.500Z"/><path d="M12 8c.3 2.600 1.400 3.700 4 4-2.600.3-3.700 1.400-4 4-.3-2.600-1.400-3.700-4-4 2.600-.3 3.700-1.400 4-4Z"/>')]
F['LAMINAS']=''.join(f'<article class="lamina grao{" aberta" if i==0 else ""}">{ic(p)}<div class="corpo" id="s{i}">{AP if i==3 else ""}<h3>{t.replace("AutoPrime: ","")}</h3><p>{d}</p></div><button aria-expanded="{str(i==0).lower()}" aria-controls="s{i}" aria-label="{t}"><span>{c}</span></button></article>' for i,(c,t,d,p) in enumerate(S))
def mix(t):
    st=[(0,(20,32,160)),(.4,(43,61,255)),(.72,(18,201,196)),(1,(185,255,43))]
    for (a,x),(b,y) in zip(st,st[1:]):
        if t<=b:
            k=(t-a)/(b-a);return '#%02x%02x%02x'%tuple(round(m+(n-m)*k) for m,n in zip(x,y))
d='<g class="t">'
for i in range(24):
    d+=f'<rect x="191" y="22" width="18" height="60" rx="9" fill="{mix(i/23)}" transform="rotate({i*15} 200 200)"/>'
F['DIAL']=d+'</g>'
L=[('alva','Alva Carros',0),('montana','Montana Automóveis',1),('rocco','Rocco Automóveis',0),('jorjao','Jorjão Automóveis',1),('spacecar','Spacecar Multimarcas',0),('rioprecar','Rioprecar Veículos',1),('dacar','Dacar Multimarcas',0),('carmatti','Carmatti Veículos',1)]
u=lambda a:''.join(f'<li><img class="{"alto" if h else ""}" src="{uri(f)}" alt="{n if a else ""}"></li>' for f,n,h in L)
F['FAIXA']=f'<ul>{u(1)}</ul><ul aria-hidden="true">{u(0)}</ul>'
def para(x,y,w=150):
    return f'<path d="M{x} {y+40}L{x+w} {y}V{y+92}L{x} {y+132}Z" fill="url(#g)"/>'
star=lambda cx,cy,r,k=.3:'M'+'L'.join(f'{cx+(r if i%2==0 else r*k)*math.sin(i*math.pi/4):.1f} {cy-(r if i%2==0 else r*k)*math.cos(i*math.pi/4):.1f}' for i in range(8))+'Z'
C=['<path d="'+star(410,120,190)+'" fill="url(#g)" filter="url(#b)" opacity=".8"/><path d="'+star(410,120,170)+'" fill="url(#g)"/><path d="'+star(110,310,120)+'" fill="url(#g)"/>',
''.join(para(x,y) for x,y in[(410,10),(280,64),(430,128),(120,150),(290,196)]),
''.join(f'<rect x="{i*70}" y="{330-i*34}" width="70" height="{70+i*34+60}" fill="url(#gv)" opacity="{.35+i*.09:.2f}"/>' for i in range(8))+'<circle cx="280" cy="-20" r="150" fill="url(#gv)" transform="rotate(180 280 -20)" filter="url(#b)" opacity=".75"/>']
P=[('quanto-investir-em-trafego-pago-para-loja-de-carros','2','Quanto investir em tráfego pago para loja de carros: como definir a verba certa','Um método simples para calcular a verba de anúncios da sua loja de veículos a partir da meta de vendas, do estoque e da taxa de conversão do time.'),
('como-planejar-feirao-de-veiculos','1','Como planejar um feirão de veículos que vende de verdade','Do estoque à divulgação e aos parceiros de financiamento: o passo a passo que usamos para produzir feirões de carros com resultado.'),
('agencia-de-marketing-para-concessionarias-sao-jose-do-rio-preto','3','Agência de marketing para concessionárias em São José do Rio Preto: o que avaliar antes de contratar','Vai contratar uma agência para a sua loja de carros em Rio Preto? Veja os critérios que separam quem entrega vendas de quem entrega só curtidas.')]
F['POSTS']=''.join(f'<a class="post" href="https://capihub.com.br/blog/{a}"><figure><svg viewBox="0 0 560 350" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{c}</svg></figure><small>16 de dezembro de 2026 · {m} min de leitura</small><h3>{t}</h3><p>{d}</p></a>' for (a,m,t,d),c in zip(P,C))
sys.path.insert(0,str(R/'fonte'));import luz
F.update({f'vidro{i}':uri(f'vidro{i}') for i in(1,2,3,4)});F['autoprime']=uri('autoprime');F['LOGOAP']=''.join(f'<path d="{q}"/>' for q in (R/'fonte/logo-autoprime.txt').read_text().split('\n'));F['arco']=uri('arco');F['aurora']=uri('aurora');F['horizonte']=uri('horizonte');F['LUZ']=luz.svg()
for k,v in F.items(): s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
(R/'index.html').write_text(s);print(len(s))
