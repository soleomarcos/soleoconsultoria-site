# -*- coding: utf-8 -*-
"""Setores da página de licitações. O setor sai do objeto do edital: vale a palavra-chave que aparece primeiro."""
import re
import unicodedata

# slug, nome, exemplos, palavras (sem acento, minúsculas, início de palavra)
SETORES = [
    ("obras", "Obras e engenharia", "construção, reforma, pavimentação", r"obras?\b|construc|reforma|paviment|engenharia|edificac|drenagem|asfalt|recapea|ampliac|muro|quadra|ponte\b|pontes\b|calcada|concreto|pocos? artesian|estradas? vicina|brita|projetos? (basico|executivo)"),
    ("saude", "Saúde", "medicamentos, material hospitalar, exames", r"medicament|hospital|medic[oa]|saude|odonto|laborator|farmac|cirurg|enferm|vacin|protese|ortope|exames|ambulanc|fralda|clinic|nutricao|insulina|diabet|glicose|bandagem|parenter|equipos|seringa|comprimido|quimioter|radiograf|ultrasson|cloridrat|fonoterap|fisioterap"),
    ("alimentos", "Alimentos e refeições", "gêneros alimentícios, merenda, cestas", r"generos? aliment|aliment|merenda|carne|hortifrut|padaria|refeic|agua mineral|cafe\b|cestas?\b|arroz|leite|frutas|ovos|panific|lanche|buffet|coffee|marmit"),
    ("equipamentos-moveis", "Equipamentos e móveis", "mobiliário, ar-condicionado, máquinas", r"mobiliari|moveis|eletrodomest|eletroeletr|ar.condicionado|climatiz|equipament|refriger|bebedouro|cadeiras|motobomba|bombas|motores|material permanente|materiais permanentes|utensilio"),
    ("veiculos", "Veículos, peças e oficina", "compra de veículos, pneus, manutenção", r"veicul|carros?\b|pneu|pecas|oficina\b|oficinas\b|automotiv|onibus|caminh|maquinas pesadas|trator|retroescav|motocicl|frota"),
    ("limpeza", "Limpeza, resíduos e saneamento", "limpeza, coleta de lixo, áreas verdes", r"limpeza|higien|conservac|residuo|lixo|coleta|jardinagem|rocada|areas verdes|desobstruc|esgot|dedetiz|desinset|saneamento|sanitar"),
    ("tecnologia", "Tecnologia e internet", "software, computadores, link de internet", r"software|microcomputador|informatic|computador|notebook|smartphone|ciberneti|link de|voip|tecnologia da informacao|ti\b|internet|sistemas? .{0,30}(gestao|informatizad|integrad)|datacenter|servidor(es)? de (rede|dados)|licencas? .{0,20}uso|impressora|outsourcing|toner|telefonia|telecom|fibra|nuvem|firewall|videomonitor|cameras"),
    ("escolar-escritorio", "Material escolar e de escritório", "papelaria, livros, material didático", r"escolar|papelaria|expediente|materia(l|is) de escritorio|itens de escritorio|didatic|pedagog|livros?|brinquedo|educativ|sistema de ensino|curso|capacitac|treinament"),
    ("transporte", "Transporte e frete", "transporte escolar, locação de veículos", r"transporte|frete|locacao de (veic|onibus)|passage(m|ns)|mudanca"),
    ("mao-de-obra", "Mão de obra e segurança", "vigilância, portaria, terceirização", r"vigilanc|seguranca|portaria|mao de obra|terceiriz|dedicacao exclusiva|recepc|brigad"),
    ("consultoria-seguros", "Consultoria, contabilidade e seguros", "assessoria, auditoria, seguros", r"consultoria|assessoria|contab|juridic|advoc|auditoria|seguros?\b|bancari|financeir|pericia|servicos tecnicos"),
    ("material-construcao", "Material de construção e elétrico", "elétrica, hidráulica, iluminação", r"materia(l|is) (de|para) construc|disjuntor|eletric|materia(l|is) hidraul|ferragen|tintas?\b|pintura|cimento|iluminac|luminaria|madeira|tubos"),
    ("eventos-grafica", "Eventos, gráfica e publicidade", "impressos, palco, som, divulgação", r"grafic|publicidade|impressos|impressao|comunicacao visual|banner|propaganda|midia|sonorizac|shows?\b|eventos?\b|palco|artistic|decorac|trofeu"),
    ("combustiveis", "Combustíveis e lubrificantes", "gasolina, diesel, gás de cozinha", r"combustive|gasolina|diesel|etanol|lubrificant|glp\b|gas de cozinha|oleos? "),
    ("uniformes-epi", "Uniformes, tecidos e EPI", "fardamento, calçados, proteção", r"uniforme|vestuari|fardament|calcados?\b|epi|protecao individual|enxoval|camiseta|tecido|cama, mesa|colcho"),
    ("agro", "Agro e animais", "sementes, ração, veterinária", r"agricol|sementes?|adubo|fertilizant|mudas|racao|veterinar|animais|irrigac|canil"),
]
OUTROS = ("outros", "Outros", "objetos variados")
_RX = [(s[0], re.compile(r"\b(?:" + s[3] + ")")) for s in SETORES]
_FORA = re.compile(r"pessoas? juridicas?|(secretaria|fundo|ministerio|departamento|instituto|centro)s?( municipa(l|is)| estadua(l|is)| federa(l|is))?( de| da| do) \w+( e \w+)?|servicos? especializados?|parecer tecnico")


def setor(objeto):
    s = unicodedata.normalize("NFD", objeto).encode("ascii", "ignore").decode().lower()
    s = _FORA.sub("", s)
    a = [(m.start(), i, k) for i, (k, r) in enumerate(_RX) if (m := r.search(s))]
    return min(a)[2] if a else "outros"
