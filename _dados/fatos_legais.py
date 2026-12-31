# -*- coding: utf-8 -*-
"""Números e datas que se repetem no site, com a fonte e o dia em que devem ser conferidos de novo.

Lido por _ferramentas/qa_numeros.py. Mudou a lei ou saiu decisão: troque o valor aqui, corrija as páginas e
ponha a frase antiga em VENCIDAS, para ela não voltar.
FATOS: (assunto, valor em vigor, fonte, conferido em, conferir de novo em)
VENCIDAS: (expressão que não pode aparecer, exceção no mesmo trecho ou None, o que é certo)
As edições do boletim ficam fora da conferência: são notícia do dia.
"""
FATOS = [
    ("CBS de 2027", "10,5% de referência, cobrada a 10,4%", "Resolução do Senado aprovada em 9/12/2026; LC 214/2025, art. 347", "2026-12-25", "2027-02-01"),
    ("IBS de 2027", "0,1%", "LC 214/2025, arts. 343 e 344", "2026-12-25", "2027-02-01"),
    ("Início da cobrança de CBS, IBS e Imposto Seletivo", "1º/3/2027", "STF, ADIs 8.053 e 8.071, acordo homologado em 21/12/2026; LC 242/2026", "2026-12-25", "2027-02-01"),
    ("Destaque de CBS e IBS na nota em janeiro e fevereiro de 2027", "10,4% e 0,1%, sem cobrança", "Comunicado conjunto da Receita Federal e do Comitê Gestor do IBS, 24/12/2026", "2026-12-25", "2027-01-11"),
    ("Programa de conformidade das notas", "será prorrogado até 28/2/2027; ato ainda não publicado", "Comunicado conjunto da Receita Federal e do Comitê Gestor do IBS, 24/12/2026", "2026-12-25", "2027-01-04"),
    ("NFS-e do Simples Nacional e da locação", "1º/3/2027", "Ato Conjunto RFB/CGIBS 27/2026", "2026-12-25", "2027-02-01"),
    ("Imposto Seletivo de 2027, produto nacional", "refrigerante 2,6%, cerveja 4,2%, maior parte dos vinhos 8%, destilados até 24%, minério zero", "Lei 15.588/2026, arts. 19 e 22 e Anexo IV; projeto para 2028 até 31/5/2027 (art. 31)", "2026-12-31", "2027-06-01"),
    ("Locação de imóvel", "alíquota reduzida em 70% (3,15% em 2027)", "LC 214/2025, art. 261, parágrafo único", "2026-12-25", "2027-12-01"),
    ("Construção civil, corretagem e administração de imóvel", "alíquota reduzida em 50% (5,25% em 2027)", "LC 214/2025, arts. 252 e 261", "2026-12-25", "2027-12-01"),
    ("Saída do Simples Nacional por opção", "comunicada até 31/12 vale em 1º de janeiro seguinte; em janeiro já não retroage", "LC 123/2006, arts. 30 e 31, com o § 4º revogado pela LC 227/2026 em 30/11/2026; Resolução CGSN 190/2026", "2026-12-25", "2027-01-04"),
    ("Transação da dívida ativa da União", "adesão até 29/1/2027, 19h", "Editais PGDAU 6/2026 e 10/2026", "2026-12-25", "2027-01-25"),
    ("Transação de dívida de FGTS", "adesão até 29/1/2027, 19h; inscrição até 17/7/2026; rescisório em até 12 parcelas", "Edital PGDAU 12/2026", "2026-12-25", "2027-01-25"),
    ("Termo de exclusão do Simples por débitos", "90 dias da ciência para regularizar; termos de março de 2026 excluem em 1º/1/2027", "LC 123/2006, art. 31, § 2º, com a LC 216/2025; Receita Federal, março de 2026", "2026-12-25", "2027-03-15"),
    ("Retenção de 10% sobre dividendos", "acima de R$ 50 mil por mês, por empresa e por sócio, sobre o total", "Lei 15.270/2025, art. 6º-A da Lei 9.250/1995; instrução normativa em consulta até 9/12/2026", "2026-12-25", "2027-01-15"),
    ("Acréscimo do lucro presumido acima de R$ 5 milhões por ano", "20% sobre os percentuais de presunção: IRPJ desde 1º/1/2027, CSLL desde 1º/3/2027 (em 2026, 10%)", "LC 224/2025, art. 4º, com a LC 239/2026, arts. 4º e 15; ADIs 7.936, 7.944 e 7.982 pendentes", "2026-12-28", "2027-03-01"),
    ("Jornada semanal", "42 horas desde 16/12/2026; 40 horas a partir de 16/12/2027", "Emenda Constitucional 141/2026", "2026-12-25", "2027-12-01"),
    ("Divisor da hora de trabalho", "210 desde 16/12/2026; 200 a partir de 16/12/2027", "Emenda Constitucional 141/2026 e Portaria MTE 2.041", "2026-12-25", "2027-12-01"),
    ("Salário mínimo de 2027", "R$ 1.743", "Decreto 13.219/2026", "2026-12-25", "2027-12-20"),
    ("Tabelas do INSS e do imposto de renda na folha", "tabelas de 2026", "Portaria interministerial e Receita Federal; as de 2027 saem em janeiro", "2026-12-25", "2027-01-12"),
    ("Limites da Lei de Licitações em 2027", "dispensa abaixo de R$ 137.634,36 (obras) e de R$ 68.817,19 (demais); exclusiva de pequena empresa até R$ 137.634,36 por item; só para MEI até R$ 34.408,59; grande vulto R$ 275.268.741,15; compra verbal R$ 13.763,43", "Portaria MGI 10.379, DOU de 31/12/2026, lida em Atlas Público e O Fluminense (o DOU não abriu); LC 238/2026", "2026-12-31", "2027-01-04"),
    ("Tempo dos processos na Justiça", "até a sentença, no primeiro grau: 1 ano e 3 meses (conhecimento) e 4 anos e 11 meses (execução); idade dos processos pendentes: 2 anos e 5 meses e 4 anos e 9 meses", "CNJ, Justiça em Números 2026 (dados de 2025); os tempos até a sentença foram lidos na reprodução da Projuris", "2026-12-31", "2027-07-01"),
]

VENCIDAS = [
    (r"(?:dura|duração|leva|demora|pula|dispensa|fase de)[^.<:]{0,40}2 anos e 5 meses", None, "2 anos e 5 meses é a idade dos processos pendentes; até a sentença, a média é de 1 ano e 3 meses (CNJ, Justiça em Números 2026)"),
    (r"130\.984,20|65\.492,11|261\.968\.421|13\.098,41|32\.746,05", r"2026", "limites de licitação de 2027: R$ 137.634,36 e R$ 68.817,19 (Portaria MGI 10.379/2026)"),
    (r"80 mil por item", r"deixa de|deixou|antes|até 2026", "a licitação exclusiva de pequena empresa vai até R$ 137.634,36 por item em 2027 (LC 238/2026)"),
    (r"em 10% a presun[çc]", r"2026", "em 2027 o acréscimo do presumido é de 20% (LC 239/2026)"),
    (r"11,3%|11,2%", r"TCU|Tribunal de Cu?entas|estimad|estimat|10,5%", "a CBS de referência de 2027 é 10,5%, cobrada a 10,4%"),
    (r"(?:cobran[çc]a|cobrad[ao]s?|começam?|entram? em vigor|passam? a valer)[^.<]{0,50}\b(?:CBS|IBS)\b[^.<]{0,40}1º(?:/1/| de janeiro de )2027", r"adia|era |antes|previst|mar[çc]o", "a cobrança começa em 1º/3/2027"),
    (r"programa de conformidade[^.<]{0,90}(?:31/12/2026|31 de dezembro de 2026)", r"prorrog", "o programa será prorrogado até 28/2/2027"),
    (r"NFS-e[^.<]{0,60}1º(?:/1/| de janeiro de )2027", r"adiad|\bera\b", "NFS-e do Simples e da locação: 1º/3/2027"),
    (r"(?:janeiro e fevereiro|janeiro ou fevereiro) de 2027[^.<]{0,60}0,9%", None, "a nota de janeiro e fevereiro mostra 10,4% e 0,1%, sem cobrança"),
    (r"divisor (?:é |de )?220|(?:÷|/|por) 220\b(?! ?mil)", r"antes|até 15/12|anterior|antig|ficou|era |200|km|volts?|\bV\b", "o divisor é 210 desde 16/12/2026"),
    (r"al[ií]quotas? (?:ainda )?depende[mr]? de lei ordin", None, "o Imposto Seletivo de 2027 tem alíquotas na Lei 15.588/2026"),
    (r"aluguel[^.<]{0,60}(?:crédito integral|crédito cheio)", r"\bnão\b|3,15|70%|só gera", "o aluguel gera crédito reduzido em 70%"),
]
