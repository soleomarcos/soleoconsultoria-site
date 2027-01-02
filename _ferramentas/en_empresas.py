# -*- coding: utf-8 -*-
"""Páginas em inglês para empresas estrangeiras com interesses no Brasil.

Gera /en/foreign-companies-brazil/ (central), /en/consumer-litigation-defense-brazil/,
/en/brazil-legal-representative/ e /en/brazil-import-customs-defense/; põe a chamada na
home em inglês, ajusta a página de Reforma Tributária, o sitemap e o llms.txt.
Idempotente. Rodar depois do round11 e antes do qa_estatico.
Uso: python3 _ferramentas/en_empresas.py .
"""
import html, json, re, sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round8 as r8  # noqa: E402
import round11 as r11  # noqa: E402
from chamadas_idiomas import SERV_CH, casos  # noqa: E402

ROOT, SITE = r8.ROOT, r8.SITE
DATA, DATA_TXT = "2026-12-23", "December 23, 2026"
WA = "https://wa.me/5543991560185?text="
MAIL = "atendimento@soleoconsultoria.com.br"
HUB, LIT, REP, CUS = "/en/foreign-companies-brazil/", "/en/consumer-litigation-defense-brazil/", "/en/brazil-legal-representative/", "/en/brazil-import-customs-defense/"
TAX, SIM = "/en/brazil-tax-reform-consulting/", "/en/cbs-ibs-simulator/"

CDC = "https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm"
CPC = "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm"
JEC = "https://www.planalto.gov.br/ccivil_03/leis/l9099.htm"
LSA = "https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm"
D12975 = "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12975.htm"
L14651 = "https://www.planalto.gov.br/ccivil%5F03/_Ato2023-2026/2023/Lei/L14651.htm"
SCE = "https://www.gov.br/pt-br/servicos/Declarar-capitais-estrangeiros-decorrentes-de-investimento-estrangeiro-direto-SCE-IED"
PERD = "https://www.gov.br/pt-br/servicos/impugnar-pena-de-perdimento-ou-multa"
KPMG = "https://kpmg.com/us/en/taxnewsflash/news/2026/05/brazil-indirect-tax-reform-nonresident-sellers-digital-platforms.html"
AIR = "https://www.mercadoeeventos.com.br/noticias/aviacao/aviacao-brasileira-acumula-331-mil-acoes-judiciais-entre-janeiro-e-outubro-de-2026/"
CONJ = "https://conjur.com.br/2025-jun-26/bancos-lideram-com-folga-lista-de-principais-reus-em-acoes-consumeristas/"
DUIMP = "https://jccomex.com.br/2026/11/06/duimp-obrigatoria-cronograma-prazos-2026/"
DESP = "https://www.dhl.com/discover/pt-br/conselhos-de-logistica/despachante-aduaneiro"
UE = "https://policy.trade.ec.europa.eu/news/eu-mercosur-interim-trade-agreement-starts-provisionally-apply-2026-04-30_en"
REDATA = "https://tiinside.com.br/en/15/09/2026/sancionado-regime-especial-para-incentivar-instalacao-de-datacenters-no-pais/"
ECA = "https://www.legalmondo.com/2026/05/brazils-new-digital-child-protection-law-implications-foreign-tech-companies/"
STJ = "https://www.migalhas.com.br/quentes/316025/stj-fixa-precedente-sobre-citacao-de-pessoa-juridica-estrangeira-no-brasil"
esc = html.escape


def a(u, t):
    ext = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
    return f'<a href="{u}"{ext}>{t}</a>'


def ul(*x):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"


def ol(*x):
    return '<ol class="st">' + "".join(f"<li>{i}</li>" for i in x) + "</ol>"


def tb(cab, *lin):
    return ('<div class="tw"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f'<td data-t="{esc(h)}">{c}</td>' for h, c in zip(cab, l)) + "</tr>" for l in lin) + "</tbody></table></div>")


# inscrição e idiomas conforme os perfis públicos no LinkedIn (enviados pelo Marcos em 23/12/2026)
REG = ("Admitted to the Paraná Bar (<b>OAB/PR 92.909</b>), in practice since 2018. You can check the registration in the Brazilian Bar's public register.")
MARI = "<b>Mariana Ehlers Pinto is a Brazilian lawyer</b> (<b>OAB/PR 93.472</b>). She has worked on contracts, corporate matters and consumer litigation, and has advised large companies and clients abroad. She holds a law degree from the State University of Londrina. Her English is C2 (EF SET), and she also speaks some Spanish and French."

PROVA = ('<section class="who"><img src="/img/autores/marcos-soleo-160.webp" alt="Marcos Soléo" width="112" height="112" loading="lazy"><div>'
         '<h2 id="who">Who handles your case</h2><p>Marcos and Mariana both serve clients at Soléo Business Consulting. Marcos leads the firm and handles litigation, administrative defense and tax matters. Mariana handles contracts, corporate matters and consumer litigation.</p><p><b>Marcos Soléo is a Brazilian lawyer.</b> From 2022 to 2025 he worked as outside counsel on the national portfolio of a multinational retailer: civil and consumer claims, administrative proceedings, risk management and case workflow. '
         "He holds a law degree from the State University of Londrina and a postgraduate degree in Business Law from FGV.</p>"
         f"<p>{REG}</p></div>"
         '<img src="/img/autores/mariana-ehlers-160.webp" alt="Mariana Ehlers Pinto" width="112" height="112" loading="lazy"><div>'
         f"<p>{MARI}</p>"
         "<p>Court and administrative defense is contracted directly with Marcos, in a separate agreement from the consulting work of Soléo Business Consulting.</p></div></section>")

PASSOS = ol("<b>First conversation, at no cost.</b> You tell us what happened, where, and the next deadline.",
            "<b>Document review.</b> We list what is missing, what needs an apostille and what needs a sworn translation.",
            "<b>Written proposal.</b> Scope, fees and responsibilities, in English, before any work starts.",
            "<b>Work and reporting.</b> We act in Portuguese before Brazilian authorities and report to your team in English.")

PAGES = {
    HUB: dict(
        nav="Foreign companies", title="Legal Support for Foreign Companies in Brazil",
        desc="Consumer lawsuits, administrative fines, legal representation, imports and market entry in Brazil, handled in English by a Brazilian lawyer.",
        eb="For foreign companies with interests in Brazil",
        h1="Sued, fined or importing in Brazil? Get one contact, in English",
        lead="We defend foreign companies in Brazilian consumer lawsuits and administrative proceedings, prepare import and corporate documents, and report to your legal team in English.",
        body="<h2 id=\"services\">What we handle</h2><div class=\"svc\">"
        + "".join(f'<a href="{u}"><b>{t}</b><span>{d}</span><i>{c}</i></a>' for u, t, d, c in [
            (LIT, "Consumer lawsuits and administrative defense", "Defense of single cases and high-volume portfolios, plus proceedings before consumer protection agencies.", "See litigation defense"),
            (REP, "Legal representative and registration", "Who must have a representative in Brazil, which documents are needed, and how to register as a non-resident.", "See representation and entry"),
            (CUS, "Import documents and customs defense", "Import paperwork, contracts with the importer, and defense against fines, holds and seizure of goods.", "See import support"),
            (TAX, "Tax Reform: CBS and IBS", "How the new consumption taxes affect prices, contracts and cash flow in Brazil.", "See tax reform consulting")])
        + "</div>"
        + '<h2 id="which">Which situation is yours?</h2>'
        + tb(("Your situation", "Why it matters", "First step"),
             ("You received a Brazilian lawsuit or summons", f"In ordinary civil cases, the defense is due in {a(CPC, '15 business days')}. In small claims, missing the hearing can lead the judge to accept the {a(JEC, 'facts as claimed')}.", "Send us the summons and the date you received it"),
             ("You sell to Brazilian consumers from abroad", f"The Consumer Code covers {a(CDC, 'national and foreign suppliers')}.", "Map who sells, who imports and who answers complaints"),
             ("You run a platform, app or online service", f"Since July 2026, internet application providers must keep {a(D12975, 'a head office and a legal representative in Brazil')}.", "Check whether and how the rule applies to you"),
             ("Your goods are held at customs", f"A seizure penalty must be challenged within {a(PERD, '20 days of notice')}.", "Send us the notice and the import documents"),
             ("You are opening or buying a company", f"Foreign capital movements of {a(SCE, 'US$100,000 or more')} must be reported to the Central Bank.", "Plan structure, documents and reporting together"))
        + '<h2 id="incentives">Incentives and trade agreements</h2><p>Two recent changes may matter to you. Tell us about the project, and we check whether it qualifies and which documents you need.</p>'
        + ul(f"<b>EU-Mercosur agreement.</b> It has been {a(UE, 'provisionally applied since May 1, 2026')}, with the first tariff cuts already in effect. Your goods must meet the rules of origin.",
             f"<b>Redata, the data center regime.</b> {a(REDATA, 'Signed into law on September 15, 2026')}, it offers federal tax benefits tied to sustainability and other conditions. Some criteria still depend on regulation.")
        + '<h2 id="how">How we work</h2>' + PASSOS + PROVA,
        faq=[("Do we need a company in Brazil to be defended there?", "No. A foreign company can appoint a lawyer in Brazil through a power of attorney. Documents issued abroad usually need an apostille and a sworn translation into Portuguese."),
             ("Will we have to communicate in Portuguese?", "No. Meetings, proposals and reports are in English or Spanish. Filings are in Portuguese because Brazilian law requires it in court proceedings."),
             ("Do you work with our law firm abroad?", "Yes. We can act as local counsel and report to your in-house team, your outside firm, or both."),
             ("Can you work with our accountant?", "Yes. If you already have an accountant in Brazil, we work with them. If not, we can refer you to a partner. The same goes for engineers, real estate brokers and other professionals a case may need."),
             ("How are fees set?", "The first conversation has no cost. After reviewing the case, we send a written proposal with the scope and the fees.")]),
    LIT: dict(
        nav="Litigation defense", title="Consumer Litigation Defense in Brazil for Companies",
        desc="Defense for foreign companies in Brazilian consumer lawsuits, high-volume portfolios and agency proceedings, with reporting in English.",
        eb="Consumer lawsuits · Administrative proceedings",
        h1="Consumer lawsuits in Brazil: defense for single cases and large portfolios",
        lead="Brazilian consumers sue often, and every case has its own deadline and hearing. We defend you, keep all the cases in one list and show your team what is causing them.",
        body='<h2 id="scale">Why volume is the real problem</h2>'
        + f"<p>Airlines faced {a(AIR, '331,032 lawsuits in Brazil from January to October 2026')}, about one for every 335 passengers. They are not alone. A survey of {a(CONJ, 'five Brazilian states, from January 2023 to May 2025')}, shows how consumer cases spread across sectors:</p>"
        + tb(("Sector sued", "Consumer cases"), ("Airlines", "266,067"), ("Retailers", "220,010"), ("Travel agencies", "92,284"), ("Big tech", "44,848"))
        + "<p>With one case, you need a lawyer. With hundreds of similar cases, you also need to find out why customers keep complaining. The same complaint, over and over, usually comes from a policy or a supplier you can change.</p>"
        + '<h2 id="exposure">Can a foreign company be sued in Brazil?</h2><p>Yes, in several situations:</p>'
        + ul(f"The {a(CDC, 'Consumer Code')} defines a supplier as any company, national or foreign, that sells products or services in the market (art. 3).",
             "Manufacturers, foreign ones included, and importers answer for damage caused by defective products, even without fault (art. 12).",
             f"Brazilian courts have jurisdiction when the obligation is to be performed in Brazil or the facts took place there ({a(CPC, 'Civil Procedure Code')}, art. 21).",
             f"The Superior Court of Justice has accepted {a(STJ, 'service of process through a Brazilian company')} that acted for a foreign one, even though it was not a formal branch.")
        + '<h2 id="deadlines">Deadlines that decide cases</h2>'
        + tb(("Stage", "Rule", "Risk if missed"),
             ("Ordinary civil case", f"Defense in 15 business days ({a(CPC, 'Civil Procedure Code')}, arts. 219 and 335)", "The facts alleged may be presumed true"),
             ("Small claims court, for claims up to 40 minimum wages", f"The company must attend the hearings, through an authorized representative ({a(JEC, 'Law 9,099/1995')}, arts. 3, 9 and 20)", "The facts alleged are taken as true, unless the judge is convinced otherwise"),
             ("Small claims appeal", "10 days from notice of the judgment (art. 42)", "The judgment becomes final"),
             ("Consumer agency proceeding", "Deadline set in the notice", f"Fines and other penalties ({a(CDC, 'Consumer Code')}, arts. 56 and 57)"))
        + "<p>The start date depends on how the company was notified, so keep the envelope, the email or the system record.</p>"
        + '<h2 id="deliver">What we deliver</h2>'
        + ul("<b>Case defense:</b> pleadings, hearings, appeals and settlements.",
             "<b>Administrative defense:</b> replies to Procon, the consumer protection agency, and to other authorities.",
             "<b>Portfolio control:</b> one list with status, deadlines, amounts and risk for each case.",
             "<b>Settlement policy:</b> written criteria for when to settle, when to fight and up to what amount.",
             "<b>Root-cause report:</b> which products, suppliers or policies generate the claims, with proposed fixes.",
             "<b>Reports in English:</b> written for your legal and finance teams.")
        + '<h2 id="start">Taking over an existing portfolio</h2>'
        + ol("<b>Inventory.</b> We list the open cases, deadlines and hearings, starting with the most urgent.",
             "<b>Triage.</b> Cases are grouped by subject, amount and chance of success.",
             "<b>Transfer.</b> New powers of attorney are filed and the previous files are collected.",
             "<b>Routine.</b> Defense, settlements and reports follow one agreed standard.") + PROVA,
        faq=[("We have only one lawsuit. Do you take it?", "Yes. We handle single cases and portfolios. A single case can also be a precedent for others, so we check that before proposing a settlement."),
             ("Do our executives have to travel to Brazil for hearings?", "Usually not. In small claims, the law lets a company be represented by an authorized person who does not need to be its employee."),
             ("Is it better to settle or to go to judgment?", "It depends on the evidence, the amount and how many similar cases exist. We define the criteria with you and apply them case by case."),
             ("How are fees set for large portfolios?", "By written proposal, based on the number of active cases, the type of claim and the reporting you need.")]),
    REP: dict(
        nav="Representation and entry", title="Legal Representative in Brazil for Foreign Companies",
        desc="When a foreign company needs a legal representative in Brazil, which documents to prepare, and how registration and market entry work.",
        eb="Legal representative · Registration · Market entry",
        h1="Legal representative in Brazil: who needs one and how to appoint it",
        lead="The rules for a platform are not the rules for a foreign shareholder or a non-resident seller. We find out which ones apply to you and prepare the documents.",
        body='<h2 id="who-needs">Who needs a representative or registration</h2>'
        + tb(("Who you are", "What Brazil requires", "Source"),
             ("Internet application provider: platform, app or online service", "Head office and legal representative in Brazil. The representative must be a legal entity, with contact details easy to find on your website", a(D12975, "Decree 12,975/2026")),
             ("Digital service likely to be used by children or teenagers", "Legal representative in Brazil, plus child protection duties", a(ECA, "Law 15,211/2025, overview")),
             ("Seller of goods or services from abroad, subject to CBS and IBS", "Non-resident tax registration (CNPJ), with no minimum sales threshold", a(KPMG, "KPMG summary of the regulations")),
             ("Foreign shareholder of a Brazilian corporation (S.A.)", "Representative in Brazil with power to receive service of process", a(LSA, "Law 6,404/1976, art. 119")),
             ("Board member living abroad, in a Brazilian corporation", "Representative in Brazil, with powers lasting at least three years after the term ends", a(LSA, "Law 6,404/1976, art. 146")))
        + '<h2 id="role">What the platform representative does</h2><p>Under the decree, the representative must have powers to:</p>'
        + ul("answer to courts and administrative authorities;", "give authorities information on how the service works, its moderation rules and its advertising;", "comply with court orders;", "answer for penalties and fines, and pay them.")
        + "<p>The representative answers for the company, so a mailing address will not do. We help you decide which powers to give and how information reaches them, and we coordinate the appointment of a qualified Brazilian entity. The authority may set different criteria for small providers.</p>"
        + f"<p>The child protection law provides for fines of up to {a(ECA, '10% of the group revenue in Brazil, capped at R$50 million per violation')}.</p>"
        + '<h2 id="tax">Non-resident tax registration</h2>'
        + f"<p>Foreign sellers and platforms must register {a(KPMG, 'before starting taxable activity in Brazil')}. The registration rules took effect on August 1, 2026. CBS collection is now scheduled for March 1, 2027, under a settlement ratified at the Supreme Court. See {a(TAX, 'our page on the Tax Reform')} for the calendar.</p>"
        + '<h2 id="entry">Opening or buying a company in Brazil</h2>'
        + ol("<b>Structure.</b> Limited company (Ltda.) or corporation (S.A.), shareholders, managers and powers.",
             "<b>Foreign documents.</b> Corporate documents and powers of attorney, with apostille and sworn translation.",
             "<b>Registration.</b> Commercial registry, tax registration and licenses for the activity.",
             f"<b>Foreign capital.</b> Reports to the Central Bank for movements of {a(SCE, 'US$100,000 or more')}, plus periodic returns based on total assets.",
             "<b>Contracts.</b> Distribution, agency, supply, lease and employment, reviewed before signature.")
        + '<h2 id="documents">Documents to have ready</h2>'
        + ul("Articles of association or equivalent, and proof that the company is active.", "Proof of who can sign for the company.", "Identification of the ultimate beneficial owners.", "Power of attorney with the specific powers required in Brazil.", "Description of the activity and of how you serve customers in Brazil.") + PROVA,
        faq=[("Can one representative serve every purpose?", "Not always. Platform rules, corporate law and tax registration ask for different powers. We check whether one appointment covers all of them."),
             ("Can the representative of a platform be an individual?", "No. Decree 12,975/2026 requires a legal entity."),
             ("Do we need a Brazilian partner to open a company?", "In general, no. Some regulated activities have restrictions on foreign ownership, so the activity must be checked first."),
             ("Is an apostille enough for our documents?", "The apostille confirms the origin of the document. For official use in Brazil, a sworn translation into Portuguese is usually required as well.")]),
    CUS: dict(
        nav="Import and customs", title="Brazil Import Documents and Customs Defense",
        desc="Import documents, importer contracts and defense against customs fines, holds and seizure of goods in Brazil, with support in English.",
        eb="Import documents · Customs clearance · Defense",
        h1="Importing into Brazil: documents in order and defense when cargo stops",
        lead="One wrong code or one unclear clause can hold your shipment. We prepare the legal side of the import and defend you if customs issues a fine or seizes the goods.",
        body='<h2 id="new">What changed: the DUIMP import declaration</h2>'
        + f"<p>Brazil is replacing its old import declaration with the DUIMP, a single electronic declaration. It became mandatory in stages during 2026, and {a(DUIMP, 'land transport followed on December 1, 2026')}. Two points delay foreign exporters most:</p>"
        + ul("<b>Product Catalog.</b> The importer must register each product, with its attributes, before the declaration. That information comes from you.",
             "<b>Product code (NCM).</b> The code defines taxes, licenses and required attributes. An error can lead to a fine and a new classification.")
        + '<h2 id="roles">Who does what in the clearance</h2>'
        + tb(("Role", "Who", "What we do"),
             ("Importer of record", "The company in Brazil that imports the goods", "Contract, liability and payment terms between you and the importer"),
             ("Filing the clearance", a(DESP, "A manager or employee of the importer, or a licensed customs broker"), "Work alongside your broker, or help you select one"),
             ("Legal defense", "Lawyer", "Challenge fines, holds and seizure, before the authorities and in court"))
        + '<h2 id="deadlines">If your goods are held or seized</h2>'
        + tb(("Event", "Deadline", "What to do"),
             ("Notice of seizure (perdimento) or related customs fine", f"{a(PERD, '20 days')} from the date of notice", "File a written challenge with evidence"),
             ("Unfavorable first decision", f"{a(L14651, '20 days')} from notice of the decision", "Appeal to the second administrative level"),
             ("No challenge filed", "After the 20 days", "The company is in default, and the goods may be disposed of"))
        + "<p>A court action may also be possible while the administrative case is open. The choice depends on the type of goods, storage costs and the evidence.</p>"
        + '<h2 id="deliver">What we deliver</h2>'
        + ul("<b>Document check before shipping:</b> invoice, packing list, bill of lading, certificate of origin and licenses.",
             "<b>Contracts:</b> distribution, supply and import on behalf of third parties, with clear liability for fines and delays.",
             "<b>Origin and tariff preferences:</b> requirements to claim them, including under the EU-Mercosur agreement.",
             "<b>Defense:</b> fines, reclassification, holds and seizure of goods.",
             "<b>After-sales risk:</b> consumer liability of the foreign manufacturer and of the importer.")
        + '<h2 id="eu">Exporting from the European Union</h2>'
        + f"<p>The EU-Mercosur agreement has been {a(UE, 'provisionally applied since May 1, 2026')}. Some tariffs fell at once and others fall in stages. The reduction is not automatic: the goods must meet the rules of origin, and the documents must support the claim.</p>"
        + '<h2 id="checklist">Checklist before the next shipment</h2>'
        + ul("Is the NCM code confirmed in writing by the importer and the broker?", "Are all products in the Catalog, with complete attributes?", "Does any agency need to approve the product before it ships?", "Does the contract say who pays for storage, fines and returns?", "Do the invoice, the packing list and the bill of lading show the same data?") + PROVA,
        faq=[("Do you clear the goods yourselves?", "No. The clearance is filed by the importer or by a licensed customs broker. We handle the documents, the contracts and the legal defense, together with the broker."),
             ("Can a foreign company be the importer of record?", "Imports are normally made by a company registered in Brazil. Without a local entity, the usual routes are a distributor or a trading company, under a contract that divides the risks."),
             ("My cargo is held. What should I send first?", "The customs notice, the date you received it, the commercial invoice, the bill of lading and the import declaration."),
             ("Can seized goods be recovered?", "It depends on the reason for the seizure and on the evidence. The first step is to file the challenge within 20 days.")]),
}

CSS = """<style id="enx">
*{box-sizing:border-box}body{margin:0;font-size:17px;line-height:1.7}main.m8 a{color:var(--gold-deep)}
main.m8.wide>*{max-width:none}main.m8 h2{margin:44px 0 12px;scroll-margin-top:90px}main.m8 p{margin:0 0 14px}
main.m8 li{margin:0 0 9px}main.m8 ul,main.m8 ol{padding-left:22px;margin:0 0 16px}
.lay{display:grid;grid-template-columns:minmax(0,1fr) 270px;gap:56px;align-items:start}.lay .col>h2:first-child{margin-top:8px}
.tocx{position:sticky;top:96px;border-left:3px solid var(--gold);padding:4px 0 4px 18px;font-size:15px}.tocx b{display:block;margin:0 0 8px;color:var(--navy)}.tocx a{display:block;padding:6px 0;text-decoration:none;line-height:1.35}.tocx a:hover{text-decoration:underline}
.tocx hr{border:0;border-top:1px solid #ead7a6;margin:14px 0}
.tw{overflow-x:auto;margin:16px 0 20px}.tw table{border-collapse:collapse;width:100%;font-size:15.5px;line-height:1.5;background:#fff}.tw th{background:var(--navy);color:#fff;text-align:left;padding:11px 14px;font-weight:600}.tw td{border:1px solid #e5e7eb;padding:11px 14px;vertical-align:top;text-align:left}.tw td:first-child{font-weight:600;color:var(--navy)}
.svc{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:18px 0 10px}main.m8 .svc a{display:flex;flex-direction:column;background:#fff;border:1px solid #e5e7eb;border-top:4px solid var(--gold);border-radius:6px;padding:22px;text-decoration:none;color:var(--ink);transition:box-shadow .2s,transform .2s}.svc a:hover{box-shadow:0 14px 30px rgba(11,29,64,.14);transform:translateY(-2px)}
.svc b{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:22px;line-height:1.25;color:var(--navy);margin-bottom:8px}.svc span{font-size:15.5px;line-height:1.55}.svc i{font-style:normal;font-weight:600;color:var(--gold-deep);margin-top:auto;padding-top:14px;font-size:15px}
.who{display:grid;grid-template-columns:112px 1fr;gap:24px;background:var(--gold-soft);border-radius:8px;padding:26px;margin:44px 0 0}.who img{border-radius:50%;flex:none;width:112px;height:112px;object-fit:cover}main.m8 .who h2{margin:0 0 8px;font-size:26px}.who p:last-child{margin:0}
.fq details{background:#fff;border:1px solid #e5e7eb;border-radius:6px;padding:14px 18px;margin:10px 0}.fq summary{cursor:pointer;font-weight:600;color:var(--navy)}.fq p{margin:10px 0 0!important}
.frm{background:var(--navy);color:#fff;border-radius:8px;padding:32px;margin:48px 0 0}main.m8 .frm h2{color:#fff;margin:0 0 8px}.frm p{color:#e5e7eb}.frm .g2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.frm label{display:block;font-size:15px;font-weight:600}.frm input,.frm select,.frm textarea{display:block;width:100%;margin-top:6px;padding:12px;border:1px solid #94a3b8;border-radius:4px;font:inherit;font-weight:400;background:#fff;color:var(--ink)}.frm .full{grid-column:1/-1}.frm .bts{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 0}.frm button{font-family:inherit;cursor:pointer}.frm .btn8.gh{background:transparent;color:#fff!important;border-color:#fff}.frm small{display:block;margin-top:14px;color:#cbd5e1;font-size:14px}main.m8 .frm small a{color:#fff}
.srcn{font-size:14.5px;color:var(--muted);margin-top:28px!important}
.hero8 .seal8{height:auto}
:focus-visible{outline:3px solid #c89f54;outline-offset:2px}
@media(max-width:980px){.lay{grid-template-columns:minmax(0,1fr);gap:0}.tocx{display:none}}
@media(max-width:620px){.svc,.frm .g2{grid-template-columns:1fr}.who{grid-template-columns:1fr;gap:16px;padding:20px}.frm{padding:22px 18px}.frm .btn8{width:100%}.tw thead{position:absolute;left:-9999px}.tw table,.tw tbody,.tw tr,.tw td{display:block}.tw table{background:none}.tw tr{background:#fff;border:1px solid #e5e7eb;border-left:4px solid var(--gold);border-radius:4px;margin:0 0 12px;padding:8px 0}.tw td{border:0;padding:5px 14px}.tw td:not(:first-child)::before{content:attr(data-t);display:block;font-size:13.5px;font-weight:600;color:var(--muted)}main.m8 h2{margin-top:34px}}
@media(max-width:480px){.hd8 .brand8 span::before{content:"Soléo Business\\A Consulting";white-space:pre;display:block;line-height:1.2}}
</style>"""

JS = """<script id="enx-js">(function(){var f=document.getElementById("intake");if(!f)return;
function m(){var o=["Hello! I would like to talk about a case in Brazil.",""];f.querySelectorAll("[name]").forEach(function(i){if(i.value.trim())o.push(i.dataset.l+": "+i.value.trim())});o.push("","Page: "+location.pathname);return o.join("\\n")}
f.addEventListener("submit",function(e){e.preventDefault();var w=e.submitter&&e.submitter.value==="wa";if(window.gtag)gtag("event","en_intake",{method:w?"whatsapp":"email"});
if(w)window.open("https://wa.me/5543991560185?text="+encodeURIComponent(m()),"_blank","noopener");else location.href="mailto:%s?subject="+encodeURIComponent("Case in Brazil: "+(f.company.value||"new inquiry"))+"&body="+encodeURIComponent(m())})})();</script>""" % MAIL

FORM = ('<section class="frm" id="contact"><h2>Tell us about your case</h2><p>Five short answers let us prepare the first conversation. It has no cost.</p><form id="intake"><div class="g2">'
        '<label>Company and country<input name="company" data-l="Company and country" autocomplete="organization" required></label>'
        '<label>Sector<input name="sector" data-l="Sector"></label>'
        '<label>Company or registration in Brazil?<select name="entity" data-l="Entity in Brazil"><option value="">Select</option><option>Yes</option><option>No</option><option>Not sure</option></select></label>'
        '<label>Open cases in Brazil<select name="cases" data-l="Open cases"><option value="">Select</option><option>None yet</option><option>1</option><option>2 to 20</option><option>21 to 100</option><option>More than 100</option></select></label>'
        '<label class="full">What happened, and the next deadline<textarea name="matter" data-l="Matter and next deadline" rows="4" required></textarea></label></div>'
        '<div class="bts"><button class="btn8" type="submit" value="mail">Send by email</button><button class="btn8 gh" type="submit" value="wa">Send by WhatsApp</button></div>'
        f'<small>The buttons open your own email or WhatsApp with the message ready. This site does not store your answers. Direct email: <a href="mailto:{MAIL}">{MAIL}</a></small></form></section>')


def header(cur):
    nav = [("Overview", HUB), ("Litigation", LIT), ("Representation", REP), ("Imports", CUS), ("Tax Reform", TAX), ("Simulator", SIM), ("Insights", "/en/insights/")]
    lk = "".join(f'<a class="lk{" on" if u == cur else ""}" href="{u}"{" aria-current=\"page\"" if u == cur else ""}>{t}</a>' for t, u in nav)
    return ('<header class="hd8"><div class="w8"><a class="brand8" href="/en/"><img src="/brasao-104.webp" alt="Soléo Business Consulting coat of arms" width="44" height="44"><span>Soléo Business Consulting</span></a>'
            '<div class="right8"><a class="btn8 sm cta8m" href="#contact">Contact us</a><button class="tog8" type="button" aria-expanded="false" aria-controls="nav8" aria-label="Open menu"><span></span></button>'
            f'<nav id="nav8" aria-label="Main menu">{lk}<a class="btn8 sm" href="#contact">Contact us</a></nav></div></div></header>')


FOOT = ('<footer class="ft8"><div class="w8 g"><div><div class="b8"><img src="/brasao-104.webp" alt="" width="52" height="52" loading="lazy"><b>Soléo Business Consulting</b></div>'
        "<p>Support for companies in Brazil and abroad, 100% online, in English, Spanish and Portuguese.</p>"
        '<p class="legal">Soléo Business Consulting is the trade name of 68.804.940 MARCOS ANTONIO GONCALVES SOLEO · CNPJ (Brazilian company ID) 68.804.940/0001-77 · Rua Piauí, 211, Room 41, 4th floor, Centro, Londrina, PR, 86010-420, Brazil · © 2026</p></div>'
        f'<div><h3>Foreign companies</h3><ul><li><a href="{HUB}">Overview</a></li><li><a href="{LIT}">Litigation defense</a></li><li><a href="{REP}">Legal representative and entry</a></li><li><a href="{CUS}">Import and customs</a></li></ul></div>'
        f'<div><h3>Tax Reform</h3><ul><li><a href="{TAX}">CBS and IBS consulting</a></li><li><a href="{SIM}">CBS and IBS simulator</a></li><li><a href="/en/insights/">Business insights</a></li></ul></div>'
        f'<div><h3>Contact</h3><ul><li><a href="{WA}{quote("Hello! I would like to talk about a case in Brazil.")}" target="_blank" rel="noopener">WhatsApp +55 43 99156-0185</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="https://www.linkedin.com/company/soleoconsultoria/" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.youtube.com/@soleoconsultoria" target="_blank" rel="noopener">YouTube</a></li>'
        '<li><a href="/politica-de-privacidade/" hreflang="pt-BR">Privacy (in Portuguese)</a></li><li><a href="/" hreflang="pt-BR" lang="pt-BR">Português</a></li></ul></div></div></footer>')


def pagina(u, p, base):
    url = SITE + u
    k = u.strip("/").split("/")[-1]
    corpo = (casos("en", p["h1"], SERV_CH[k]) if k in SERV_CH else "") + p["body"]
    crumbs = [("Home", "/en/")] + ([] if u == HUB else [("Foreign companies", HUB)]) + [(p["nav"], u)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": p["h1"], "url": url, "description": p["desc"], "serviceType": p["eb"],
         "provider": {"@type": "Organization", "@id": SITE + "/#org", "name": "Soléo Business Consulting", "url": SITE + "/", "email": MAIL, "telephone": "+55 43 99156-0185",
                      "address": {"@type": "PostalAddress", "streetAddress": "Rua Piauí, 211, Sala 41, 4º andar, Centro", "addressLocality": "Londrina", "addressRegion": "PR", "postalCode": "86010-420", "addressCountry": "BR"}},
         "areaServed": {"@type": "Country", "name": "Brazil"}, "audience": {"@type": "BusinessAudience", "audienceType": "Foreign companies with interests in Brazil"},
         "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": ["en", "es", "pt-BR"]}},
        {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "inLanguage": "en", "datePublished": DATA, "dateModified": DATA,
         "author": {"@type": "Person", "name": "Marcos Soléo", "jobTitle": "Lawyer", "url": SITE + "/sobre/"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": SITE + v} for i, (n, v) in enumerate(crumbs, 1)]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}]}
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])) + '<a href="#faq">Common questions</a>'
    outros = "".join(f'<a href="{v}">{PAGES[v]["nav"]}</a>' for v in PAGES if v != u)
    faq = '<section class="fq"><h2 id="faq">Common questions</h2>' + "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in p["faq"]) + "</section>"
    cr = " › ".join(f'<a href="{v}">{n}</a>' if v != u else n for n, v in crumbs)
    ga = "".join(re.findall(r'<script id="ga-guard">.*?</script>|<script async src="https://www\.googletagmanager[^>]*></script>\s*<script>.*?</script>', base, re.S))
    assert "G-QHY0ERBZ2D" in ga
    ico = "".join(re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>', base))
    t = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
         f'<title>{esc(p["title"])}</title><meta name="description" content="{esc(p["desc"])}"><meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{url}">{ico}'
         f'<meta property="og:type" content="website"><meta property="og:locale" content="en_US"><meta property="og:site_name" content="Soléo Business Consulting"><meta property="og:url" content="{url}"><meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["desc"])}"><meta property="og:image" content="{SITE}/og-selo.jpg"><meta name="twitter:card" content="summary">'
         f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
         f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{r8.FONTS}">{r8.CSS}{CSS}{ga}</head><body>'
         + header(u) + f'<section class="hero8"><div class="w8"><div class="txt8"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="eb8">{p["eb"]}</p><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p>'
         f'<div class="ctas8"><a class="btn8" href="#contact">Tell us about your case</a><a class="btn8 wa" href="{WA}{quote("Hello! I would like to talk about a case in Brazil.")}" target="_blank" rel="noopener">{r8.WA_ICO}WhatsApp</a></div></div>'
         '<div class="side8"><img class="seal8" src="/selo-soleo-360.webp" alt="" width="360" height="360"></div></div></section>'
         f'<main class="m8 wide"><div class="lay"><div class="col">{corpo}{faq}{FORM}<p class="srcn">Updated on {DATA_TXT}. General information on Brazilian rules; deadlines depend on how and when each company was notified.</p></div>'
         f'<aside><nav class="tocx" aria-label="On this page"><b>On this page</b>{toc}<hr><b>Other services</b>{outros}</nav></aside></div></main>'
         + FOOT + r8.JS.replace("Fechar menu", "Close menu").replace("Abrir menu", "Open menu") + JS + "</body></html>\n")
    return r11.comum(t, "en", "")


def main():
    fx = ROOT / "en/brazil-tax-reform-consulting/index.html"
    base = fx.read_text(encoding="utf-8")
    for u, p in PAGES.items():
        f = ROOT / u.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(pagina(u, p, base), encoding="utf-8")
    # Reforma Tributária: separa a consultoria da defesa e aponta para a central
    t = base
    t = t.replace("It does not replace your accountant or legal counsel, does not file tax returns or represent you before tax authorities, and does not promise results, deadlines or rates.",
                  f'It does not replace your accountant, does not file tax returns and does not promise results, deadlines or rates. Defense in court or before authorities is a separate service: see <a href="{HUB}">legal support for foreign companies</a>.')
    if HUB not in t:
        raise SystemExit("texto da página de Reforma Tributária mudou: conferir")
    fx.write_text(t, encoding="utf-8")
    # home em inglês
    fh = ROOT / "en/index.html"
    t = re.sub(r"<!--enx-->.*?<!--/enx-->\s*", "", fh.read_text(encoding="utf-8"), flags=re.S)
    s = ('<!--enx--><section class="enxh" aria-labelledby="enxh"><style>.enxh{background:#0b1d40;color:#fff;padding:44px 24px}.enxh>div{max-width:1112px;margin:0 auto;display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center}.enxh h2{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:34px;line-height:1.2;color:#fff;margin:0 0 12px}.enxh p{margin:0 0 20px;color:#e5e7eb;font-size:17px;line-height:1.6}.enxh ul{list-style:none;margin:0;padding:0}.enxh li{border-bottom:1px solid rgba(255,255,255,.2)}.enxh li a{display:block;padding:14px 0;color:#fff;text-decoration:none;font-weight:600}.enxh li a:hover{color:#d8b371}.enxh .go{display:inline-block;background:#c89f54;color:#0b1d40;font-weight:600;padding:14px 24px;border-radius:4px;text-decoration:none}@media(max-width:800px){.enxh>div{grid-template-columns:1fr;gap:20px}.enxh h2{font-size:27px}}</style>'
         '<div><div><h2 id="enxh">Foreign company with a case or cargo in Brazil?</h2><p>Consumer lawsuits, administrative fines, legal representation and customs defense, with reports in English.</p>'
         f'<a class="go" href="{HUB}">See support for foreign companies</a></div><ul><li><a href="{LIT}">Consumer lawsuits and administrative defense</a></li><li><a href="{REP}">Legal representative, registration and market entry</a></li><li><a href="{CUS}">Import documents and customs defense</a></li></ul></div></section><!--/enx-->\n')
    i = t.index('<section class="alt" id="vantagens"')
    fh.write_text(t[:i] + s + t[i:], encoding="utf-8")
    # sitemap e llms.txt
    fs = ROOT / "sitemap.xml"
    t = fs.read_text(encoding="utf-8")
    for u in PAGES:
        if f"<loc>{SITE}{u}</loc>" not in t:
            t = t.replace("</urlset>", f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{DATA}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n</urlset>")
    fs.write_text(t, encoding="utf-8")
    fl = ROOT / "llms.txt"
    t = fl.read_text(encoding="utf-8")
    m = "- [Brazil tax reform consulting for companies]"
    for u, p in PAGES.items():
        if SITE + u not in t:
            t = t.replace(m, f'- [{p["title"].split(" | ")[0]}]({SITE}{u}): {p["desc"]}\n{m}', 1)
    fl.write_text(t, encoding="utf-8")
    print("en_empresas:", len(PAGES), "páginas")


if __name__ == "__main__":
    main()
