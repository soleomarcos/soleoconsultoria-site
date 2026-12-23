#!/usr/bin/env python3
"""Arquivos para baixar (/baixar/): três modelos em Word e a planilha de preço.
Uso: python3 _ferramentas/modelos.py .   (só quando o texto ou as alíquotas mudarem; pede python-docx e openpyxl)
Campos para preencher vão entre colchetes e saem com fundo amarelo.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
OUT = ROOT / "baixar"
NAVY, GOLD = RGBColor(0x0B, 0x1F, 0x3A), "C9A227"
DATA = datetime(2026, 12, 23, 12, 0)
SITE = "www.soleoconsultoria.com.br"


def runs(p, texto, **k):
    for parte in re.split(r"(\[[^\]]+\]|\*\*.+?\*\*)", texto):
        if not parte:
            continue
        neg = parte.startswith("**")
        r = p.add_run(parte.strip("*") if neg else parte)
        r.bold = neg or k.get("bold")
        if k.get("size"):
            r.font.size = Pt(k["size"])
        if k.get("cor") is not None:
            r.font.color.rgb = k["cor"]
        if parte.startswith("["):
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW


def sombra(cel, cor):
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), cor)
    cel._tc.get_or_add_tcPr().append(s)


class Doc:
    def __init__(self, titulo, tam=11):
        self.d = d = Document()
        s = d.sections[0]
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.5)
        s.top_margin = s.bottom_margin = Cm(2)
        n = d.styles["Normal"]
        n.font.name = "Calibri"; n.font.size = Pt(tam)
        n.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
        n.element.rPr.append(self._lang())
        n.paragraph_format.space_after = Pt(6); n.paragraph_format.line_spacing = 1.08
        h = d.styles["Heading 1"]
        h.font.name = "Calibri"; h.font.size = Pt(11.5); h.font.bold = True; h.font.color.rgb = NAVY
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            h.element.rPr.rFonts.attrib.pop(qn(a), None)
        h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(4); h.paragraph_format.keep_with_next = True
        f = s.footer.paragraphs[0]; f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        runs(f, f"Modelo gratuito da Soléo Consultoria Empresarial · {SITE} · versão de 23/12/2026", size=8, cor=RGBColor(0x4B, 0x55, 0x63))
        c = d.core_properties
        c.title, c.author, c.language, c.created, c.modified, c.last_modified_by, c.comments = titulo, "Soléo Consultoria Empresarial", "pt-BR", DATA, DATA, "Soléo Consultoria Empresarial", ""

    @staticmethod
    def _lang():
        l = OxmlElement("w:lang"); l.set(qn("w:val"), "pt-BR"); return l

    def nota(self, texto):
        t = self.d.add_table(1, 1); c = t.cell(0, 0); sombra(c, "FBF7EC")
        runs(c.paragraphs[0], texto, size=9.5); c.paragraphs[0].paragraph_format.space_after = Pt(4)
        self.d.add_paragraph().paragraph_format.space_after = Pt(0)

    def titulo(self, texto):
        p = self.d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(10); runs(p, texto, bold=True, size=14, cor=NAVY)

    def h(self, texto):
        self.d.add_heading(texto, 1)

    def p(self, texto, just=True, recuo=0):
        p = self.d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if just else WD_ALIGN_PARAGRAPH.LEFT
        if recuo:
            p.paragraph_format.left_indent = Cm(recuo)
        runs(p, texto); return p

    def tabela(self, linhas, larg):
        t = self.d.add_table(0, len(linhas[0])); t.style = "Table Grid"
        for i, l in enumerate(linhas):
            cs = t.add_row().cells
            for j, x in enumerate(l):
                cs[j].width = Cm(larg[j]); q = cs[j].paragraphs[0]; q.paragraph_format.space_after = Pt(2)
                if j == len(l) - 1 and len(l) > 1 and i:
                    q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                runs(q, x, bold=(i == 0), cor=RGBColor(255, 255, 255) if i == 0 else None)
                if i == 0:
                    sombra(cs[j], "0B1F3A")
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)

    def assina(self, nomes):
        t = self.d.add_table(0, 2)
        for i in range(0, len(nomes), 2):
            tr = t.add_row(); x = OxmlElement("w:cantSplit"); tr._tr.get_or_add_trPr().append(x)
            for j, nome in enumerate(nomes[i:i + 2]):
                q = tr.cells[j].paragraphs[0]; q.paragraph_format.space_before = Pt(20)
                runs(q, "_" * 34 + "\n" + nome)

    def salva(self, nome):
        self.d.save(OUT / nome)


def arrendamento():
    d = Doc("Modelo de contrato de arrendamento rural")
    d.nota("**Como usar.** Preencha os campos em amarelo e apague este quadro. Prazo mínimo, preferência, aviso de seis meses e indenização "
           "das benfeitorias vêm do Estatuto da Terra e do Decreto 59.566/1966: não retire essas cláusulas. Anexe a matrícula, o CCIR, o CAR e o croqui da área.")
    d.titulo("CONTRATO DE ARRENDAMENTO RURAL")
    d.p("**ARRENDADOR:** [nome completo ou razão social], [nacionalidade, estado civil e profissão], CPF/CNPJ [número], residente ou com sede em [endereço completo], e-mail [e-mail] e WhatsApp [número]. [Se casado, incluir o cônjuge com os mesmos dados.]")
    d.p("**ARRENDATÁRIO:** [nome completo ou razão social], [nacionalidade, estado civil e profissão], CPF/CNPJ [número], inscrição estadual de produtor [número], residente ou com sede em [endereço completo], e-mail [e-mail] e WhatsApp [número].")
    d.p("As partes contratam o arrendamento do imóvel rural descrito abaixo, conforme as cláusulas seguintes.")
    C = [
     ("Imóvel e área arrendada", ["1.1. O ARRENDADOR é [proprietário / usufrutuário / possuidor] do imóvel rural [nome da propriedade], em [município/UF], matrícula nº [número] do Registro de Imóveis de [comarca], com área total de [número] hectares, CCIR nº [número], CIB (antigo NIRF) nº [número] e CAR nº [número].",
      "1.2. São arrendados [número] hectares de área [agricultável / de pastagem], delimitados no croqui do Anexo 1, que as partes conferiram no local.",
      "1.3. Ficam fora do arrendamento a reserva legal, as áreas de preservação permanente, [a sede, os currais e outras áreas excluídas]."]),
     ("Uso da terra", ["2.1. A área será usada para [cultura ou tipo de pecuária], com [sistema de plantio ou de manejo].",
      "2.2. Mudança de atividade, subarrendamento, cessão ou empréstimo da área, no todo ou em parte, dependem de autorização escrita do ARRENDADOR."]),
     ("Prazo", ["3.1. O prazo é de [número] anos, de [data de início] a [data de fim]. O prazo mínimo é de três anos para lavoura temporária e pecuária de pequeno e médio porte, de cinco anos para lavoura permanente e pecuária de grande porte e de sete anos para exploração florestal.",
      "3.2. Se houver colheita pendente na data final, o prazo se estende até o fim da colheita, inclusive quando ela atrasar por força maior. Na pecuária, estende-se até a parição dos rebanhos ou depois da safra de animais de abate."]),
     ("Preço e pagamento", ["4.1. O preço é de R$ [valor] por hectare ao ano, total de R$ [valor] por ano, respeitado o limite legal calculado sobre o valor cadastral do imóvel.",
      "4.2. O pagamento será feito em [número] parcela(s), com vencimento em [datas], por [Pix, transferência ou depósito] na conta [dados da conta] do ARRENDADOR.",
      "4.3. Se as partes concordarem na data do vencimento, a parcela poderá ser paga em [produto], em quantidade equivalente ao valor em reais, pela cotação do dia em [praça e fonte da cotação].",
      "4.4. O preço será corrigido a cada 12 meses pelo [IPCA / outro índice].",
      "4.5. O atraso gera multa de [2 a 10]% e juros de 1% ao mês, além da correção pelo mesmo índice."]),
     ("Tributos e documentos", ["5.1. O ITR e a contribuição do imóvel são pagos pelo [ARRENDADOR]. Os tributos da produção são pagos pelo ARRENDATÁRIO.",
      "5.2. Se o ARRENDADOR for contribuinte da CBS e do IBS, os tributos do arrendamento serão destacados no documento fiscal e somados ao preço, com a redução prevista em lei.",
      "5.3. O ARRENDATÁRIO manterá inscrição de produtor e emitirá notas fiscais da própria produção."]),
     ("Conservação do solo e meio ambiente", ["6.1. As partes farão análise de solo, em até [30] dias, na entrada e na saída, com laudos juntados a este contrato.",
      "6.2. O ARRENDATÁRIO manterá curvas de nível, terraços, cercas, estradas internas e nascentes, evitará a erosão e devolverá a área com fertilidade igual ou superior à do laudo de entrada, salvo desgaste normal.",
      "6.3. O ARRENDATÁRIO responde pelo uso de defensivos, pela devolução das embalagens e pelas licenças e outorgas da sua atividade. É proibido o uso de fogo sem autorização do órgão ambiental.",
      "6.4. Infrações ambientais anteriores à entrega da área são de responsabilidade do ARRENDADOR."]),
     ("Benfeitorias", ["7.1. As benfeitorias existentes estão descritas no Anexo 2, com fotos e estado de conservação.",
      "7.2. No fim do contrato, o ARRENDATÁRIO tem direito à indenização das benfeitorias necessárias e úteis. As voluptuárias só são indenizadas se o ARRENDADOR as tiver autorizado por escrito.",
      "7.3. Enquanto não receber a indenização das necessárias e úteis, o ARRENDATÁRIO pode permanecer no imóvel, nas condições deste contrato.",
      "7.4. Benfeitoria de valor acima de R$ [valor] será combinada antes, com orçamento e forma de indenização."]),
     ("Seguro e frustração de safra", ["8.1. O ARRENDATÁRIO contratará [seguro rural / Proagro] para a cultura, com cobertura mínima de [percentual]%.",
      "8.2. Em caso de perda comprovada por laudo técnico superior a [percentual]% da produtividade média, por causa climática ou praga sem controle possível, [a parcela da safra será prorrogada por 12 meses, sem multa / o preço da safra será reduzido em até X%]."]),
     ("Garantia e crédito", ["9.1. O pagamento é garantido por [fiança / penhor da safra / caução / sem garantia].",
      "9.2. O ARRENDADOR assinará a carta de anuência pedida pelo banco para o custeio da lavoura, desde que ela não onere o imóvel."]),
     ("Renovação e retomada", ["10.1. O ARRENDATÁRIO tem preferência para renovar em igualdade de condições com terceiros. Até seis meses antes do fim do prazo, o ARRENDADOR enviará a ele, por cartório de títulos e documentos, cópia das propostas recebidas.",
      "10.2. O ARRENDADOR pode retomar o imóvel no fim do prazo para explorá-lo diretamente ou por descendente, desde que avise com a mesma antecedência e pelo mesmo meio.",
      "10.3. Sem aviso, o contrato se renova, se o ARRENDATÁRIO não desistir por escrito nos 30 dias seguintes ao fim do prazo de aviso."]),
     ("Venda do imóvel", ["11.1. Em caso de venda, o ARRENDATÁRIO tem preferência na compra em igualdade de condições e será notificado da proposta. O prazo para responder é de 30 dias, contados da notificação.",
      "11.2. A venda ou a imposição de ônus sobre o imóvel não interrompe este contrato, que segue com o novo proprietário."]),
     ("Morte das partes", ["12.1. A morte do ARRENDADOR não encerra o contrato, que segue com os herdeiros até o fim do prazo.",
      "12.2. Se o ARRENDATÁRIO for pessoa física e o conjunto familiar continuar a exploração, o contrato segue com a família, nas mesmas condições."]),
     ("Descumprimento e encerramento", ["13.1. São causas de encerramento o fim do prazo, a falta de pagamento, o subarrendamento sem autorização, a mudança do uso da terra, o dano à área e as demais hipóteses da lei.",
      "13.2. Antes de encerrar, a parte prejudicada notificará a outra para corrigir a falta em [15] dias, quando a correção for possível. Na falta de pagamento, o ARRENDATÁRIO pode evitar o despejo pagando o débito, os encargos e as custas no prazo da defesa.",
      "13.3. A infração não corrigida gera multa de [percentual]% do valor anual do arrendamento, além das perdas e danos que a superarem."]),
     ("Disposições finais", ["14.1. Avisos são válidos quando enviados aos endereços, e-mails e WhatsApp acima, exceto nos casos em que este contrato exige cartório.",
      "14.2. Os dados pessoais serão usados apenas para cumprir este contrato e as obrigações legais.",
      "14.3. As partes autorizam o registro deste contrato no cartório competente, com custo de [parte]. Fica eleito o foro de [comarca onde está o imóvel]."])]
    for i, (t, ps) in enumerate(C, 1):
        d.h(f"Cláusula {i}. {t}")
        for x in ps:
            d.p(x)
    d.p("[Cidade], [data].", False)
    d.assina(["ARRENDADOR\n[nome e CPF/CNPJ]", "ARRENDATÁRIO\n[nome e CPF/CNPJ]", "Cônjuge do ARRENDADOR, se houver\n[nome e CPF]", "Cônjuge do ARRENDATÁRIO, se houver\n[nome e CPF]", "Testemunha 1\n[nome e CPF]", "Testemunha 2\n[nome e CPF]"])
    d.p("")
    d.p("**Anexos:** 1. Croqui ou memorial da área, com a matrícula, o CCIR e o CAR. 2. Lista das benfeitorias, com fotos. 3. Laudo de análise de solo na entrada.", False)
    d.salva("modelo-contrato-arrendamento-rural.docx")


def cobranca():
    d = Doc("Modelo de notificação extrajudicial de cobrança", 10.5)
    d.nota("**Como usar.** Preencha os campos em amarelo, apague este quadro e envie com prova de recebimento: aviso de recebimento, cartório de títulos e documentos ou o e-mail e o WhatsApp indicados no contrato. Junte o contrato e a nota.")
    d.titulo("NOTIFICAÇÃO EXTRAJUDICIAL DE COBRANÇA")
    d.p("**De:** [razão social de quem cobra], CNPJ [número], [endereço], [e-mail e telefone].\n**Para:** [nome ou razão social do devedor], CPF/CNPJ [número], [endereço], [e-mail e telefone].", False)
    d.p("[Cidade], [data].", False)
    d.p("Prezado(a) [nome],")
    d.p("Consta em aberto o valor abaixo, referente a [produto entregue ou serviço prestado], conforme [contrato / pedido / nota fiscal] nº [número], de [data], com vencimento em [data].")
    d.tabela([("Item", "Conta", "Valor"), ("Valor original", "", "R$ [valor]"), ("Multa prevista no contrato", "[percentual]%", "R$ [valor]"), ("Juros", "[1]% ao mês, [número] dias", "R$ [valor]"),
              ("Correção monetária", "[índice], de [data] a [data]", "R$ [valor]"), ("**Total em** [data]", "", "**R$** [valor]")], (6, 6, 4))
    d.p("Pedimos o pagamento em até [5] dias úteis do recebimento desta carta, por [Pix, chave / boleto em anexo]. Envie o comprovante para [e-mail ou WhatsApp].")
    d.p("Se preferir parcelar, responda no mesmo prazo com uma proposta de datas e valores. O acordo será feito por escrito.")
    d.p("Sem pagamento nem resposta no prazo, a empresa poderá levar o título a protesto, comunicar a dívida aos serviços de proteção ao crédito, depois do aviso prévio exigido em lei, e propor a cobrança judicial, com os encargos cabíveis.")
    d.p("Se o pagamento já foi feito, desconsidere esta carta e envie o comprovante para baixa. Se houver discordância sobre a entrega ou o valor, informe o motivo por escrito, com os documentos.")
    d.p("Atenciosamente,", False)
    d.assina(["[nome e cargo de quem assina]\n[razão social]"])
    d.salva("modelo-notificacao-extrajudicial-cobranca.docx")


def aditivo():
    d = Doc("Modelo de aditivo contratual de CBS e IBS")
    d.nota("**Como usar.** Serve para contrato assinado antes de 1º de março de 2027 e que continua depois. Preencha os campos em amarelo, escolha uma das opções da cláusula 3 e apague este quadro. "
           "A data de 1º de março vem do acordo homologado no STF em 21/12/2026 e depende do julgamento do plenário; por isso a cláusula 1 acompanha a data legal.")
    d.titulo("[PRIMEIRO] TERMO ADITIVO\nAO CONTRATO Nº [NÚMERO], DE [DATA]")
    d.p("**CONTRATANTE:** [razão social], CNPJ [número], [endereço], representada por [nome e CPF].")
    d.p("**CONTRATADA:** [razão social], CNPJ [número], [endereço], representada por [nome e CPF].")
    d.p("As partes ajustam o contrato de [objeto do contrato] à Emenda Constitucional 132/2023 e à Lei Complementar 214/2025, conforme as cláusulas seguintes.")
    C = [
     ("Início dos efeitos", ["1.1. Este aditivo produz efeitos a partir da data em que a CBS passar a ser cobrada, hoje fixada em 1º de março de 2027. Se a data legal mudar, os efeitos acompanham a nova data, sem necessidade de outro aditivo.",
       "1.2. As operações ocorridas antes dessa data seguem as regras tributárias e o preço anteriores, mesmo que o pagamento seja posterior."]),
     ("Preço sem os tributos sobre o consumo", ["2.1. O preço atual é de R$ [20.000,00] por [mês / entrega / etapa] e inclui PIS e Cofins de [3,65]%, no valor de R$ [730,00].",
       "2.2. A partir do início dos efeitos, o preço passa a ser de R$ [19.270,00], sem PIS, Cofins, CBS e IBS. Os demais tributos já incluídos no preço, como [ISS / ICMS], não mudam por este aditivo."]),
     ("CBS e IBS", ["3.1. [OPÇÃO A, cliente que toma crédito] A CBS e o IBS serão somados ao preço da cláusula 2.2 e destacados no documento fiscal, pela alíquota em vigor na data da operação.",
       "3.1. [OPÇÃO B, cliente que não toma crédito] O aumento ou a redução da carga total em relação ao preço da cláusula 2.1 será dividido entre as partes, na proporção de [50]% para cada uma.",
       "3.2. Reduções, isenções, regimes específicos e devoluções previstos em lei para o objeto do contrato serão aplicados ao preço no mesmo mês em que valerem."]),
     ("Mudanças de alíquota e de ICMS e ISS até 2033", ["4.1. A mudança da alíquota da CBS ou do IBS altera apenas o tributo destacado, e não o preço da cláusula 2.2.",
       "4.2. De 2029 a 2032, a redução do [ISS / ICMS] incluído no preço será abatida do valor da cláusula 2.2, na mesma data em que ocorrer.",
       "4.3. A CONTRATADA enviará a memória de cálculo com [30] dias de antecedência."]),
     ("Documento fiscal e crédito", ["5.1. A CONTRATADA emitirá o documento fiscal com a CBS, o IBS e os códigos de tributação corretos.",
       "5.2. Se um erro da CONTRATADA impedir ou reduzir o crédito da CONTRATANTE, ela corrigirá o documento em até [5] dias úteis. Sem a correção, a CONTRATANTE poderá reter o valor do crédito perdido até a regularização.",
       "5.3. A CONTRATADA avisará com [30] dias de antecedência qualquer mudança de regime que altere o crédito, inclusive a opção do Simples Nacional por recolher a CBS e o IBS dentro ou fora do DAS."]),
     ("Pagamento e split payment", ["6.1. Quando o meio de pagamento separar a CBS e o IBS e os enviar direto ao Fisco, o valor separado será considerado pago à CONTRATADA para todos os fins deste contrato."]),
     ("Reequilíbrio", ["7.1. Se nova lei, decisão judicial ou mudança de regime alterar em mais de [2]% o custo do contrato, a parte prejudicada pode pedir a revisão do preço, com a memória de cálculo.",
       "7.2. As partes terão [30] dias para negociar. Sem acordo, qualquer delas pode encerrar o contrato com aviso de [60] dias, sem multa."]),
     ("Demais cláusulas", ["8.1. Continuam valendo todas as cláusulas do contrato que este aditivo não alterou."])]
    for i, (t, ps) in enumerate(C, 1):
        d.h(f"Cláusula {i}. {t}")
        for x in ps:
            d.p(x)
    d.p("[Cidade], [data].", False)
    d.assina(["CONTRATANTE\n[nome e CPF]", "CONTRATADA\n[nome e CPF]", "Testemunha 1\n[nome e CPF]", "Testemunha 2\n[nome e CPF]"])
    d.salva("modelo-aditivo-cbs-ibs.docx")


def planilha():
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.formatting.rule import CellIsRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter as L
    from openpyxl.worksheet.datavalidation import DataValidation

    wb = Workbook(); w = wb.active; w.title = "Preço"
    navy, ent, cinza = PatternFill("solid", fgColor="0B1F3A"), PatternFill("solid", fgColor="FBF7EC"), PatternFill("solid", fgColor="F3F4F6")
    fio = Border(*[Side(style="thin", color="D1D5DB")] * 4)
    w["A1"] = "Planilha de preço com CBS e IBS em 2027"; w["A1"].font = Font(name="Calibri", size=16, bold=True, color="0B1F3A")
    w["A2"] = f"Preencha só as células de fundo claro. O resto se calcula sozinho. Soléo Consultoria Empresarial · {SITE}"
    w["A4"], w["B4"] = "Alíquota cheia de CBS e IBS", 0.105
    w["A5"], w["B5"] = "PIS e Cofins embutidos nas suas compras", 0.0365
    w["D4"] = "10,4% de CBS e 0,1% de IBS a partir de 1º de março de 2027. Atualize todo dezembro."
    w["D5"] = "O quanto o fornecedor cobra hoje de PIS e Cofins. Se ele não baixar o preço, use 0%."
    COL = [  # título, largura, formato, fórmula (None = digitar), comentário
     ("Produto ou serviço", 40, None, None, ""),
     ("Quem compra", 22, None, None, "Empresa com crédito: regime regular. Sem crédito: consumidor, governo ou empresa do Simples no DAS."),
     ("Preço de venda hoje", 13, "m", None, "O preço cheio, com PIS, Cofins e ICMS ou ISS."),
     ("PIS e Cofins hoje", 10, "p", None, "3,65% no lucro presumido; 9,25% no lucro real."),
     ("ICMS ou ISS no preço", 10, "p", None, "Continua igual em 2027 e 2028."),
     ("Compras por unidade, hoje", 13, "m", None, "Mercadoria, insumo e serviço de fornecedor que destaca CBS e IBS."),
     ("Crédito de PIS e Cofins nas compras hoje", 12, "p", None, "0% no lucro presumido; em geral 9,25% no lucro real."),
     ("Outros custos por unidade", 13, "m", None, "Folha, comissão, aluguel de pessoa física e fornecedor sem crédito."),
     ("Redução da alíquota", 10, "p", None, "0%, 30%, 40%, 50%, 60%, 70% ou 100%, conforme a atividade."),
     ("Preço sem PIS e Cofins", 13, "m", "=C{r}*(1-D{r})", ""),
     ("CBS e IBS na nota", 13, "m", "=(J{r}-J{r}*E{r})*$B$4*(1-I{r})", "Até 2032, o ICMS e o ISS ficam fora da base da CBS e do IBS (LC 214/2025, art. 12, § 2º, V)."),
     ("Total da nota em 2027", 13, "m", "=J{r}+K{r}", ""),
     ("Custo real para o cliente", 13, "m", '=IF(B{r}="Empresa com crédito",J{r},L{r})', ""),
     ("Variação para o cliente", 11, "p", '=IF(C{r}=0,0,M{r}/C{r}-1)', "Compara com o preço cheio de hoje, sem contar crédito de PIS e Cofins que o cliente já tenha."),
     ("Crédito nas compras", 13, "m", "=F{r}*(1-$B$5)*$B$4", "Estimativa com a alíquota cheia. Confira na nota do fornecedor."),
     ("CBS e IBS a recolher", 13, "m", "=K{r}-O{r}", "Negativo significa saldo de crédito."),
     ("Lucro bruto hoje", 13, "m", "=C{r}*(1-D{r}-E{r})-F{r}*(1-G{r})-H{r}", ""),
     ("Lucro bruto em 2027", 13, "m", "=J{r}*(1-E{r})-F{r}*(1-$B$5)-H{r}", ""),
     ("Margem hoje", 10, "p", "=IF(C{r}=0,0,Q{r}/C{r})", "Sobre o preço cheio de hoje."),
     ("Margem em 2027", 10, "p", "=IF(J{r}=0,0,R{r}/J{r})", "Sobre o preço sem CBS e IBS."),
     ("Preço sem CBS e IBS que mantém o lucro de hoje", 15, "m", "=(Q{r}+F{r}*(1-$B$5)+H{r})/(1-E{r})", "Quanto cobrar, antes do tributo, para ganhar em reais o mesmo que hoje."),
    ]
    FM = {"m": 'R$ #,##0.00;[Red]-R$ #,##0.00', "p": '0.00%;[Red]-0.00%'}
    H = 8
    for a, b, t in (("A", "I", "O que você preenche"), ("J", "N", "O preço em 2027"), ("O", "P", "Tributo"), ("Q", "U", "O que sobra para a empresa")):
        w.merge_cells(f"{a}{H-1}:{b}{H-1}"); c = w[f"{a}{H-1}"]; c.value = t; c.fill = PatternFill("solid", fgColor=GOLD); c.font = Font(name="Calibri", bold=True, color="0B1F3A"); c.alignment = Alignment(horizontal="center")
    for i, (t, lg, *_, obs) in enumerate(COL, 1):
        c = w.cell(H, i, t); c.fill = navy; c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center"); c.border = fio
        w.column_dimensions[L(i)].width = lg
        if obs:
            c.comment = Comment(obs, "Soléo Consultoria Empresarial", width=260, height=90)
    w.row_dimensions[H].height = 78
    EX = [("Exemplo: serviço, lucro presumido", "Empresa com crédito", 10000, .0365, .05, 1500, 0, 5000, 0), ("Exemplo: comércio, lucro real", "Sem crédito", 10000, .0925, .18, 5500, .0925, 500, 0), ("Exemplo: engenharia, redução de 30%", "Empresa com crédito", 10000, .0365, .05, 1000, 0, 5500, .3)]
    for n in range(30):
        r = H + 1 + n
        for i, (_, _, f, fo, _) in enumerate(COL, 1):
            c = w.cell(r, i); c.border = fio
            if fo:
                c.value = f'=IF($C{r}="","",{fo.format(r=r)[1:]})'; c.fill = cinza
            else:
                c.fill = ent
                if n < len(EX):
                    c.value = EX[n][i - 1]
            if f:
                c.number_format = FM[f]
    fim = H + 30
    dv = DataValidation(type="list", formula1='"Empresa com crédito,Sem crédito"', allow_blank=True); dv.add(f"B{H+1}:B{fim}")
    dr = DataValidation(type="list", formula1='"0%,30%,40%,50%,60%,70%,100%"', allow_blank=True); dr.add(f"I{H+1}:I{fim}")
    w.add_data_validation(dv); w.add_data_validation(dr)
    for c in ("B4", "B5"):
        w[c].fill = ent; w[c].number_format = "0.00%"; w[c].border = fio; w[c].font = Font(name="Calibri", bold=True)
    for c in ("D4", "D5", "A2"):
        w[c].font = Font(name="Calibri", italic=True, color="4B5563")
    w.conditional_formatting.add(f"R{H+1}:R{fim}", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", bgColor="FEE2E2")))
    w.freeze_panes = f"B{H+1}"; w.sheet_view.showGridLines = False
    w.page_setup.orientation = "landscape"; w.page_setup.paperSize = 9; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True
    w.print_title_rows = f"{H-1}:{H}"

    g = wb.create_sheet("Como usar"); g.column_dimensions["A"].width = 110; g.sheet_view.showGridLines = False
    T = ["Como usar", "1. Apague as três linhas de exemplo e escreva um produto ou serviço por linha.",
         "2. Preço de venda hoje é o preço cheio. A planilha tira o PIS e a Cofins e soma a CBS e o IBS por fora.",
         "3. Em compras, some só o que vem com CBS e IBS destacados na nota. Folha, fornecedor pessoa física e o que não dá crédito vão em outros custos.",
         "4. Compare a margem de hoje com a de 2027. A última coluna mostra o preço, antes do tributo, que mantém o mesmo lucro em reais.",
         "5. Olhe a variação para o cliente antes de reajustar: a empresa que toma crédito vê o preço sem tributo; o consumidor vê o total da nota.", "",
         "O que a conta considera", "Regime regular de CBS e IBS, com alíquota de 10,5% a partir de 1º de março de 2027. A data vem do acordo homologado no STF em 21/12/2026 e ainda passa pelo plenário.",
         "ICMS e ISS iguais aos de hoje e fora da base da CBS e do IBS, como manda a LC 214/2025 até 2032.",
         "Não calcula empresa do Simples com CBS e IBS no DAS, Imposto Seletivo, IPI, substituição tributária, imposto de renda e CSLL.", "",
         f"Artigo com o método completo: {SITE}/artigos/como-precificar-com-cbs-e-ibs/", f"Reduções por atividade: {SITE}/reforma-tributaria-por-setor/", "Versão de 23/12/2026."]
    for i, t in enumerate(T, 1):
        c = g.cell(i, 1, t); c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(name="Calibri", size=14, bold=True, color="0B1F3A") if t in ("Como usar", "O que a conta considera") else Font(name="Calibri", size=11)
    p = wb.properties; p.creator = p.lastModifiedBy = "Soléo Consultoria Empresarial"; p.title = "Planilha de preço com CBS e IBS em 2027"; p.created = p.modified = DATA
    # passa pelo LibreOffice para gravar os resultados das fórmulas: sem isso, o celular mostra as células vazias
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        wb.save(Path(t) / "planilha-preco-cbs-ibs.xlsx")
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(OUT), f"{t}/planilha-preco-cbs-ibs.xlsx"], check=True, capture_output=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    arrendamento(); cobranca(); aditivo(); planilha()
    print(sorted(x.name for x in OUT.iterdir()))
