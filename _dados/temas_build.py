#!/usr/bin/env python3
"""Base de temas da Soléo Consultoria Empresarial: palavras-chave do Google Brasil (Ubersuggest, 21/12/2026),
agrupadas por tema, com volume mensal, CPC (R$), concorrência paga, dificuldade (SD),
intenção e cobertura no site. Gera keywords.csv, temas.csv e temas.json.
Uso: python3 temas_build.py <pasta-saida>
"""
import csv, json, math, sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
I = {1: "informacional", 2: "navegacional", 3: "comercial", 4: "transacional"}
# (palavra, volume, cpc_R$, concorrência, sd, intenções, tema)
K = [
("reforma tributária",90500,1.87,.24,58,[1],"Fundamentos"),
("reforma tributária 2026",22200,2.55,.56,29,[1],"Fundamentos"),
("reforma tributária 2027",3600,1.87,.33,20,[1],"Fundamentos"),
("reforma tributária 2026 o que muda",2900,2.50,.59,55,[1],"Fundamentos"),
("nova reforma tributária",2900,1.65,.45,45,[1],"Fundamentos"),
("lei da reforma tributária",2900,4.31,.08,53,[1],"Fundamentos"),
("o que é reforma tributária",2400,2.21,.29,50,[1],"Fundamentos"),
("portal da reforma tributária",4400,1.93,.17,47,[2],"Fundamentos"),
("ibs e cbs",22200,1.93,.44,20,[1],"IBS, CBS e alíquotas"),
("o que é ibs e cbs",4400,1.70,.45,26,[1],"IBS, CBS e alíquotas"),
("ibs e cbs 2026",3600,2.27,.46,30,[1],"IBS, CBS e alíquotas"),
("ibs e cbs o que é",2900,1.70,.41,18,[1],"IBS, CBS e alíquotas"),
("aliquota ibs e cbs",2400,3.92,.13,31,[1,4],"IBS, CBS e alíquotas"),
("alíquota cbs 2027",210,0.97,.05,18,[1,3],"IBS, CBS e alíquotas"),
("split payment",40500,1.25,.16,18,[1],"Split payment e caixa"),
("o que é split payment",6600,1.25,.16,20,[1],"Split payment e caixa"),
("split payment brasil",6600,1.65,.16,23,[1],"Split payment e caixa"),
("split payment reforma tributária",4400,2.50,.20,26,[1],"Split payment e caixa"),
("split payment o que é",2400,0.74,.13,27,[1],"Split payment e caixa"),
("reforma tributária simples nacional",1900,3.07,.41,38,[1],"Simples Nacional e opção de 2027"),
("prazo para opção do simples nacional 2027",390,7.84,.06,42,[4],"Simples Nacional e opção de 2027"),
("simples nacional 2027",260,3.75,.07,25,[4],"Simples Nacional e opção de 2027"),
("opção pelo simples nacional 2027",260,8.86,.03,28,[4],"Simples Nacional e opção de 2027"),
("tabela simples nacional 2027",260,9.37,.02,11,[1],"Simples Nacional e opção de 2027"),
("reforma tributária simples nacional 2026",260,2.04,.29,32,[3,1],"Simples Nacional e opção de 2027"),
("opção simples nacional 2027",170,0.85,.07,32,[4],"Simples Nacional e opção de 2027"),
("cst ibs cbs",880,1.87,.05,16,[1],"Nota fiscal, CST e cClassTrib"),
("tabela cst ibs cbs",480,3.63,.05,12,[2,1],"Nota fiscal, CST e cClassTrib"),
("tabela cst ibs cbs excel",170,3.86,.13,13,[2],"Nota fiscal, CST e cClassTrib"),
("cst ibs cbs e cclasstrib",70,1.05,.10,9,[1],"Nota fiscal, CST e cClassTrib"),
("reforma tributária aluguel",1300,1.19,.16,16,[1],"Imóveis e aluguel"),
("reforma tributária aluguel pessoa física",320,4.09,.11,20,[4],"Imóveis e aluguel"),
("reforma tributária aluguel de imóveis",260,1.14,.33,16,[1],"Imóveis e aluguel"),
("reforma tributária aluguel pessoa jurídica",210,4.26,.27,17,[3],"Imóveis e aluguel"),
("reforma tributária aluguel 2026",170,2.16,.20,13,[3,1],"Imóveis e aluguel"),
("reforma tributária imobiliária",90,2.92,.29,22,[],"Imóveis e aluguel"),
("reforma tributária holding",40,1.19,.19,19,[],"Imóveis e aluguel"),
("reforma tributária construção civil",140,8.06,.21,15,[1],"Construção civil"),
("curso reforma tributária",4400,6.25,.77,32,[1],"Cursos e aulas"),
("curso reforma tributária receita federal",1300,5.05,.45,39,[1,3],"Cursos e aulas"),
("curso reforma tributária gratuito",720,2.16,.44,22,[1],"Cursos e aulas"),
("curso reforma tributária 2026",720,5.85,.80,20,[3],"Cursos e aulas"),
("curso reforma tributária cfc",480,4.71,.17,26,[3],"Cursos e aulas"),
("curso reforma tributária 2026 gratuito",320,2.27,.47,24,[3],"Cursos e aulas"),
("curso reforma tributária presencial",260,4.66,.68,18,[1],"Cursos e aulas"),
("curso reforma tributária online",210,6.08,.75,29,[1],"Cursos e aulas"),
("curso reforma tributária para contadores",70,3.92,.86,31,[],"Cursos e aulas"),
("webinar reforma tributária",90,3.24,.66,33,[],"Cursos e aulas"),
("aula reforma tributária",40,2.64,.54,30,[],"Cursos e aulas"),
("planejamento tributário",2400,7.95,.42,29,[1],"Planejamento tributário"),
("o que planejamento tributário",480,0.28,.24,29,[1,3],"Planejamento tributário"),
("planejamento tributário curso",320,6.05,.83,38,[3,1],"Planejamento tributário"),
("curso planejamento tributário",260,8.80,.82,16,[1],"Planejamento tributário"),
("planilha planejamento tributário",140,5.11,1.0,14,[3],"Planejamento tributário"),
("consultoria tributária",880,25.78,.44,34,[3],"Consultoria (intenção de contratar)"),
("consultoria tributária e fiscal",140,19.64,.65,25,[],"Consultoria (intenção de contratar)"),
("consultoria reforma tributária",90,13.85,.69,34,[3,2],"Consultoria (intenção de contratar)"),
("empresa de consultoria tributária",50,7.75,.99,35,[],"Consultoria (intenção de contratar)"),
("cronograma reforma tributária",1000,4.43,.10,29,[1],"Cronograma e prazos"),
("cronograma reforma tributária 2026",210,3.12,.17,30,[1],"Cronograma e prazos"),
("reforma tributária contabilidade",110,7.44,.08,16,[],"Contadores e escritórios"),
("reforma tributária agronegócio",140,2.67,1.0,19,[1],"Outros setores"),
("reforma tributária transporte de cargas",70,2.44,.28,14,[],"Outros setores"),
("reforma tributária advogados",50,3.04,.56,30,[],"Outros setores"),
("reforma tributária indústria",40,2.78,.40,26,[],"Outros setores"),
("reforma tributária restaurantes",20,3.18,.17,19,[],"Outros setores"),
("precificação reforma tributária",50,5.37,.62,32,[],"Preço e contratos"),
]
# cobertura atual no site e página de destino
COB = {
"Fundamentos":("parcial","/artigos/cronograma-reforma-tributaria-2026-2033/"),
"IBS, CBS e alíquotas":("coberto","/artigos/cbs-e-ibs-o-que-sao-e-diferencas/"),
"Split payment e caixa":("coberto","/artigos/split-payment-reforma-tributaria-quando-comeca/"),
"Simples Nacional e opção de 2027":("parcial","/artigos/reforma-tributaria-simples-nacional-o-que-muda/"),
"Nota fiscal, CST e cClassTrib":("parcial","/artigos/cbs-e-ibs-na-nota-fiscal-campos-cst/"),
"Imóveis e aluguel":("novo nesta rodada","/artigos/reforma-tributaria-aluguel-venda-imoveis/"),
"Construção civil":("novo nesta rodada","/artigos/reforma-tributaria-aluguel-venda-imoveis/"),
"Cursos e aulas":("novo nesta rodada","/aulas/"),
"Planejamento tributário":("lacuna",""),
"Consultoria (intenção de contratar)":("novo nesta rodada","/servicos/"),
"Cronograma e prazos":("coberto","/artigos/cronograma-reforma-tributaria-2026-2033/"),
"Contadores e escritórios":("novo nesta rodada","/servicos/#contadores"),
"Outros setores":("parcial","/artigos/reforma-tributaria-postos-de-combustiveis/"),
"Preço e contratos":("coberto","/artigos/como-precificar-com-cbs-e-ibs/"),
}
rows=[]
for kw,v,cpc,comp,sd,it,tema in K:
    rows.append(dict(palavra=kw,tema=tema,volume_mes=v,cpc_brl=cpc,concorrencia_paga=comp,dificuldade_seo=sd,
        intencao="; ".join(I[i] for i in it) or "sem dado"))
with open(OUT/"keywords.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
temas={}
for r in rows:
    t=temas.setdefault(r["tema"],dict(tema=r["tema"],volume=0,cpcv=0,sdv=0,n=0,comercial=0))
    t["volume"]+=r["volume_mes"]; t["cpcv"]+=r["cpc_brl"]*r["volume_mes"]; t["sdv"]+=r["dificuldade_seo"]*r["volume_mes"]; t["n"]+=1
    if "comercial" in r["intencao"] or "transacional" in r["intencao"]: t["comercial"]+=r["volume_mes"]
out=[]
for t in temas.values():
    cpc=t["cpcv"]/t["volume"]; sd=t["sdv"]/t["volume"]
    # valor comercial mensal estimado: volume x CPC (quanto o mercado paga por esse tráfego)
    valor=t["volume"]*cpc
    # oportunidade: tráfego (log) x valor do clique, dividido pela dificuldade
    opo=math.log10(t["volume"]+10)*(1+cpc)/max(sd,8)*10
    out.append(dict(tema=t["tema"],palavras=t["n"],volume_mes=t["volume"],cpc_medio_brl=round(cpc,2),
        dificuldade_media=round(sd,1),pct_intencao_comercial=round(100*t["comercial"]/t["volume"]),
        valor_trafego_brl_mes=round(valor),oportunidade=round(opo,1),cobertura_site=COB[t["tema"]][0],pagina=COB[t["tema"]][1]))
out.sort(key=lambda x:-x["oportunidade"])
with open(OUT/"temas.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
(OUT/"temas.json").write_text(json.dumps(dict(fonte="Ubersuggest, Google Brasil, pt, consulta de 21/12/2026",temas=out,palavras=rows),ensure_ascii=False,indent=1),encoding="utf-8")
for o in out: print(o)
