# -*- coding: utf-8 -*-
"""Três casos ("Which one is your case?") dos estudos em inglês e espanhol e das páginas de serviço em inglês.
Chave dos estudos: endereço do artigo em português. Cada caso: (rótulo, texto, mensagem). A mensagem recebe antes o título da página."""

from html import escape
from urllib.parse import quote

WA = "https://wa.me/5543991560185?text="

TX_CH = {
    "en": dict(q="Which one is your case?", bt="Contact us", oi='Hello! I read "{h}". ', h="What happens when you contact us",
               p=("You send a short message, in English, Spanish or Portuguese, with the business, the city and the question.", "We run a 5-minute intake over WhatsApp.", "We book a 30-minute online meeting, at no cost. You leave with the three priorities of your case, in order."),
               n="Written opinions are hired separately, under a proposal."),
    "es": dict(q="¿Cuál es el caso de su empresa?", bt="Contáctenos", oi='¡Hola! Leí "{h}". ', h="Qué ocurre cuando nos escribe",
               p=("Usted envía un mensaje corto, en español, inglés o portugués, con la actividad, la ciudad y la duda.", "Hacemos una evaluación inicial de 5 minutos por WhatsApp.", "Agendamos una reunión en línea de 30 minutos, sin costo. Usted sale con las tres prioridades del caso, en orden."),
               n="El dictamen escrito se contrata aparte, mediante propuesta."),
}

EN_CH = {
    "imposto-das-janelas-limites-tributarios-empresa": [
        ("We are close to a tax threshold in Brazil", "Holding back sales to stay under the limit can cost more than the tax. We calculate the profit on both sides of the threshold and the date when the change would apply.", "We are close to a tax threshold in Brazil."),
        ("We run a small company that has grown", "A larger size brings tax, invoicing and accounting duties, and larger customers too. We show the revenue at which growth covers those costs.", "Our small company in Brazil has grown."),
        ("We are thinking of splitting the business", "Opening a second company only to fit a bracket can be challenged by the tax authority. We check whether there is a business reason and compare other options.", "We are thinking of splitting the business in two companies.")],
    "preco-ou-volume-1-por-cento-lucro-operacional": [
        ("Our sales team in Brazil discounts to close", "A 5% discount can require 14% more sales just to break even. We set a limit for each product and what the customer gives in return, such as faster payment or volume.", "Our sales team in Brazil gives discounts to close deals."),
        ("We have not raised prices for over a year", "Contracts, competitors and the new taxes all enter the decision. We check which prices can go up now, what the contract allows and how to notify the customer.", "We have not raised our prices in Brazil for over a year."),
        ("We do not know the margin of each product", "The best seller may be the item that leaves the least. We separate variable cost, commission, freight and tax, and show what remains of each sale.", "We do not know the margin of each product in Brazil.")],
    "tempo-para-cobrar-contrato-na-justica-por-estado": [
        ("A customer in Brazil has not paid", "A contract signed by two witnesses, or with a valid electronic signature, may skip the first stage in court. We read your documents and recommend settlement, protest or enforcement.", "A customer in Brazil has not paid us."),
        ("We are about to sign a large contract", "The question is what the customer owns that you could reach. We check the company, the collateral and the enforcement clause before the first delivery.", "We are about to sign a large contract in Brazil."),
        ("We have used the same template for years", "A template without acceptance, claim periods and a chosen expert makes disputes longer. We rewrite the evidence and collection clauses for the way you sell.", "We want to review our contract template for Brazil.")],
    "produtividade-agropecuaria-brasil-por-bioma": [
        ("We farm on leased land", "A one-season lease does not pay back soil correction. We negotiate term, renewal and compensation, so the investment stays with whoever paid for it.", "We farm on leased land in Brazil."),
        ("We will finance machinery or irrigation", "The loan should follow the harvest and the land contract. We compare total cost, collateral and installments before you sign.", "We are going to finance farm equipment in Brazil."),
        ("We want to invest in farming in Brazil", "Land, partnership and supply contracts have rules of their own, and some limits apply to foreign buyers. We map the options before you commit money.", "We want to invest in farming in Brazil.")],
    "pratica-de-gestao-produtividade-estudo-fabricas": [
        ("Everything waits for head office", "When only one person decides, the Brazilian operation stops with the time zone. We define what each role solves alone and what still needs your signature.", "Every decision in our Brazilian operation waits for head office."),
        ("The same errors return every month", "Without a record, each error looks like the first one. We set up a failure log with cause and cost, and a short meeting where the team decides the fix.", "The same errors return every month in our operation in Brazil."),
        ("Sales are good and profit does not show", "Idle stock, rework and discounts hide the result. We collect one week of numbers and show where the largest loss is.", "Sales in Brazil are good and profit does not show.")],
    "sucessao-familiar-desempenho-da-empresa-estudo": [
        ("A son or daughter will take over", "The study finds losses when the surname alone decides. We write criteria, targets, pay and a transition period, with the founder still present.", "A family member will take over our company in Brazil."),
        ("The heirs do not agree", "Owning and managing are different roles. We draft rules so the family receives profit under a hired manager, with voting rights defined.", "The heirs of our company in Brazil do not agree."),
        ("Part of the family lives abroad", "Heirs outside Brazil need powers of attorney, documents and a tax review. We check the articles of association and settle who runs the company first.", "Part of our family lives abroad and the company is in Brazil.")],
    "custo-de-vazamento-de-dados-brasil-2026": [
        ("An incident is happening now", "If people face relevant risk, the notice to the Brazilian authority is due in three business days. We assess what leaked, who must be told and the text of each notice.", "We have a data incident involving Brazil right now."),
        ("Our team uses spreadsheets and personal accounts", "Systems outside your control raise the cost of a breach. We map where customer data sits and write simple rules for access and use.", "Our team in Brazil keeps customer data in spreadsheets and personal accounts."),
        ("A supplier stores our data", "The software vendor, the accountant and the agency also handle your customers' data. We review the contract for security, notice period and who bears the loss.", "A supplier in Brazil stores our customer data.")],
    "vender-para-o-governo-faz-empresa-crescer-estudo": [
        ("We have never bid in Brazil", "Small direct purchases ask for fewer documents and teach the process. We select an opportunity that matches what you deliver and the capital you can commit.", "We have never taken part in a public tender in Brazil."),
        ("We won and cash is tight", "The government pays later, and costs come first. We redo the contract numbers and review advance payment, payment terms, price adjustment and fines.", "We won a public contract in Brazil and cash is tight."),
        ("The agency is paying late", "Late payment gives a right to monetary correction and, in some cases, to suspend delivery. We check the contract and file the claim in the right procedure.", "A public agency in Brazil is paying us late.")],
    "primeira-marca-registrada-bass-valor-da-marca": [
        ("Our mark is not registered in Brazil", "A foreign registration does not cover Brazil by itself. We search the Brazilian register, choose the classes and file before someone else does.", "Our trademark is not registered in Brazil."),
        ("We received a notice to change our name", "Before you change anything, check the class, the date and the strength of the other mark. We prepare the reply and say whether to settle or defend.", "We received a notice about our trademark in Brazil."),
        ("We are entering Brazil with a franchise or store", "Growing under a name someone else owns multiplies the cost of a change. We check whether it is free before you invest in signs, packaging and ads.", "We are entering Brazil and want to check our trademark.")],
    "controle-de-aluguel-sao-francisco-efeitos": [
        ("We own rented property in Brazil", "A 12-month residential lease makes it harder to recover the property than a 30-month one. We review term, guarantee and adjustment and say what to change at renewal.", "We own rented property in Brazil."),
        ("Our store or office is in a rented space", "With five years of written contracts and three in the same business, there may be a right to renew. We check the contracts and the date to claim it.", "Our business in Brazil operates in a rented space."),
        ("The rent no longer matches the market", "After three years, landlord or tenant may ask for a review. We compare the rent with the area and see whether negotiation solves it before a lawsuit.", "Our rent in Brazil no longer matches the market.")],
    "lei-de-falencias-justica-lenta-custo-do-credito": [
        ("We are renewing credit in Brazil", "Better collateral may lower the rate, and it may also cost you the asset that produces. We compare the options by price and by what each one puts at risk.", "We are renewing our company's credit in Brazil."),
        ("The bank asked partners for a personal guarantee", "A personal guarantee ties private assets to the company. We see whether receivables, machinery or vehicles can replace it and negotiate the limit in writing.", "A bank in Brazil asked our partners for a personal guarantee."),
        ("A customer in Brazil filed for reorganization", "Your claim has a class, a deadline and a vote. We check the amount listed, file the correction if needed and assess the plan.", "A customer of ours in Brazil filed for judicial reorganization.")],
    "assumir-o-erro-reduz-processos-estudo-michigan": [
        ("We received a serious complaint now", "The first reply can be used as evidence later. We read the customer's message and what was already said, and write the answer with you, with a date and a person in charge.", "We received a serious customer complaint in Brazil."),
        ("The customer has already sued", "Settlement is still possible, with other numbers: amount claimed, cost of defense and chance of loss. We compare them and say whether to offer or defend.", "A customer has sued us in Brazil."),
        ("The same complaints return every month", "When a problem returns, nobody is looking for the cause. We set up the steps for each complaint, the amount the team may settle and the settlement template.", "The same complaints return every month in Brazil.")],
    "origem-da-sociedade-limitada-ltda-no-brasil": [
        ("We use the standard articles of association", "The registry template rarely says how a partner leaves or who decides a tie. We read your articles and return a list of what is missing, by importance.", "Our Brazilian company uses the standard articles of association."),
        ("A partner has not paid in the capital", "Creditors can claim the shortfall from any partner, including those who already paid their share. We check the receipts and write the way to correct it.", "A partner in our Brazilian company has not paid in the capital."),
        ("We want to open a company in Brazil", "The limitada accepts foreign partners and a single owner. We define activity, capital, manager and tax regime before registration.", "We want to open a limited company in Brazil.")],
    "trabalho-hibrido-estudo-1612-funcionarios": [
        ("Our team already works from home, with nothing in writing", "Brazilian labor law treats hybrid work as telework and asks for a contract or an amendment. We put documents, time records and equipment costs in order.", "Our team in Brazil works from home with nothing in writing."),
        ("We want everyone back at the office", "The company may order the return, with at least 15 days of transition. We check the contracts and prepare the notice.", "We want our team in Brazil back at the office."),
        ("We hire people in Brazil from abroad", "A contractor who follows your schedule and orders may be treated as an employee. We compare contractor, employee and local company, with the cost of each.", "We hire people in Brazil from abroad.")],
}

ES_CH = {
    "imposto-das-janelas-limites-tributarios-empresa": [
        ("Estamos cerca de un límite tributario en Brasil", "Frenar las ventas para no pasar el límite puede costar más que el impuesto. Calculamos la utilidad de los dos lados y la fecha en que ocurriría el cambio.", "Estamos cerca de un límite tributario en Brasil."),
        ("Nuestra empresa pequeña creció", "Cambiar de tamaño trae impuesto, factura y contador, y también clientes más grandes. Mostramos desde qué ingreso el crecimiento cubre esos costos.", "Nuestra empresa pequeña en Brasil creció."),
        ("Pensamos en dividir la empresa en dos", "Abrir otra empresa solo para entrar en una franja puede ser cuestionado por el fisco. Verificamos si hay un motivo de negocio y comparamos otras opciones.", "Pensamos en dividir la empresa en dos.")],
    "preco-ou-volume-1-por-cento-lucro-operacional": [
        ("El equipo da descuentos para cerrar ventas", "Un descuento de 5% puede exigir 14% más de ventas solo para empatar. Definimos el límite por producto y lo que el cliente entrega a cambio, como plazo menor o volumen.", "Nuestro equipo en Brasil da descuentos para cerrar ventas."),
        ("No ajustamos precios hace más de un año", "Contrato, competencia y nuevos impuestos entran en la decisión. Vemos qué precios pueden subir ahora, qué permite el contrato y cómo avisar al cliente.", "No ajustamos precios en Brasil hace más de un año."),
        ("No sabemos el margen de cada producto", "El producto que más se vende puede ser el que menos deja. Separamos costo variable, comisión, flete e impuesto y mostramos lo que queda de cada venta.", "No sabemos el margen de cada producto en Brasil.")],
    "tempo-para-cobrar-contrato-na-justica-por-estado": [
        ("Un cliente en Brasil no pagó", "Un contrato con dos testigos o firma electrónica válida puede saltar la primera etapa judicial. Revisamos los documentos e indicamos acuerdo, protesto o ejecución.", "Un cliente en Brasil no nos pagó."),
        ("Vamos a firmar un contrato grande", "La pregunta es qué bienes del cliente se pueden alcanzar. Verificamos la empresa, la garantía y la cláusula de ejecución antes de la primera entrega.", "Vamos a firmar un contrato grande en Brasil."),
        ("Usamos el mismo modelo desde hace años", "Un modelo sin aceptación, plazo de reclamo y perito elegido alarga la disputa. Reescribimos las cláusulas de prueba y de cobro para su tipo de venta.", "Queremos revisar nuestro modelo de contrato para Brasil.")],
    "produtividade-agropecuaria-brasil-por-bioma": [
        ("Cultivamos en tierra arrendada", "Un arriendo de una sola cosecha no recupera la corrección del suelo. Negociamos plazo, renovación e indemnización para que la inversión quede con quien la pagó.", "Cultivamos en tierra arrendada en Brasil."),
        ("Vamos a financiar maquinaria o riego", "El plazo del crédito debe seguir la cosecha y el contrato de la tierra. Comparamos costo total, garantía y cuotas antes de la firma.", "Vamos a financiar maquinaria agrícola en Brasil."),
        ("Queremos invertir en el campo en Brasil", "Tierra, aparcería y suministro tienen reglas propias, y hay límites para compradores extranjeros. Mostramos las opciones antes de que usted comprometa dinero.", "Queremos invertir en el campo en Brasil.")],
    "pratica-de-gestao-produtividade-estudo-fabricas": [
        ("Todo espera a la casa matriz", "Cuando una sola persona decide, la operación en Brasil se detiene. Definimos lo que cada función resuelve sola y lo que todavía necesita su firma.", "Toda decisión de nuestra operación en Brasil espera a la casa matriz."),
        ("Los mismos errores vuelven cada mes", "Sin registro, cada error parece el primero. Armamos la planilla de fallas con causa y costo y la reunión corta en que el equipo decide la corrección.", "Los mismos errores vuelven cada mes en nuestra operación en Brasil."),
        ("Vendemos bien y la utilidad no aparece", "Inventario parado, retrabajo y descuentos esconden el resultado. Reunimos los números de una semana y mostramos dónde está la mayor pérdida.", "Vendemos bien en Brasil y la utilidad no aparece.")],
    "sucessao-familiar-desempenho-da-empresa-estudo": [
        ("Un hijo o una hija va a asumir la empresa", "El estudio encuentra pérdidas cuando solo decide el apellido. Escribimos criterios, metas, remuneración y plazo de transición, con el fundador todavía presente.", "Un familiar va a asumir nuestra empresa en Brasil."),
        ("Los herederos no están de acuerdo", "Ser dueño y administrar son papeles distintos. Redactamos la regla para que la familia reciba utilidades con un administrador contratado y con el voto definido.", "Los herederos de nuestra empresa en Brasil no están de acuerdo."),
        ("Parte de la familia vive fuera de Brasil", "Los herederos en el exterior necesitan poderes, documentos y revisión tributaria. Verificamos el contrato social y resolvemos primero quién administra.", "Parte de nuestra familia vive fuera y la empresa está en Brasil.")],
    "custo-de-vazamento-de-dados-brasil-2026": [
        ("El incidente está ocurriendo ahora", "Si hay riesgo relevante para las personas, el aviso a la autoridad brasileña tiene plazo de tres días hábiles. Evaluamos qué salió, a quién avisar y el texto de cada aviso.", "Tenemos un incidente de datos en Brasil en este momento."),
        ("El equipo usa planillas y cuentas personales", "Un sistema fuera de control aumenta el costo de una filtración. Mapeamos dónde están los datos de los clientes y escribimos reglas simples de acceso y uso.", "Nuestro equipo en Brasil guarda datos en planillas y cuentas personales."),
        ("Un proveedor guarda nuestros datos", "El sistema, el contador y la agencia también tratan los datos de sus clientes. Revisamos el contrato para definir seguridad, plazo de aviso y quién asume la pérdida.", "Un proveedor en Brasil guarda los datos de nuestros clientes.")],
    "vender-para-o-governo-faz-empresa-crescer-estudo": [
        ("Nunca participamos en una licitación en Brasil", "Las compras directas de menor valor piden menos documentos y enseñan el camino. Elegimos una oportunidad compatible con lo que entrega y con el capital disponible.", "Nunca participamos en una licitación en Brasil."),
        ("Ganamos y la caja quedó ajustada", "El gobierno paga después y el costo viene antes. Rehacemos la cuenta del contrato y vemos anticipo, plazo de pago, reajuste y multa.", "Ganamos un contrato público en Brasil y la caja quedó ajustada."),
        ("El organismo público está atrasado", "El atraso da derecho a corrección y, en ciertos casos, a suspender la entrega. Revisamos el contrato y presentamos el cobro en el proceso correcto.", "Un organismo público de Brasil está atrasado con el pago.")],
    "primeira-marca-registrada-bass-valor-da-marca": [
        ("Nuestra marca no está registrada en Brasil", "El registro de otro país no cubre Brasil por sí solo. Buscamos en el registro brasileño, elegimos las clases y presentamos la solicitud antes que otro.", "Nuestra marca no está registrada en Brasil."),
        ("Recibimos un aviso para cambiar el nombre", "Antes de cambiar, conviene revisar la clase, la fecha y la fuerza de la otra marca. Preparamos la respuesta y decimos si cabe acuerdo o defensa.", "Recibimos un aviso sobre nuestra marca en Brasil."),
        ("Vamos a entrar en Brasil con tienda o franquicia", "Crecer con un nombre que es de otro multiplica el costo del cambio. Verificamos si está libre antes de invertir en fachada, empaque y anuncios.", "Vamos a entrar en Brasil y queremos verificar la marca.")],
    "controle-de-aluguel-sao-francisco-efeitos": [
        ("Tenemos inmuebles alquilados en Brasil", "El contrato residencial de 12 meses dificulta la recuperación del inmueble más que el de 30. Revisamos plazo, garantía y reajuste e indicamos qué cambiar en la renovación.", "Tenemos inmuebles alquilados en Brasil."),
        ("Nuestro negocio funciona en un local alquilado", "Con cinco años de contratos escritos y tres en el mismo ramo, puede haber derecho a renovar. Revisamos los contratos y la fecha para pedirlo.", "Nuestro negocio en Brasil funciona en un local alquilado."),
        ("El alquiler ya no sigue el mercado", "Después de tres años, dueño o inquilino puede pedir la revisión. Comparamos el valor con la zona y vemos si la negociación resuelve antes del juicio.", "Nuestro alquiler en Brasil ya no sigue el mercado.")],
    "lei-de-falencias-justica-lenta-custo-do-credito": [
        ("Vamos a renovar el crédito en Brasil", "Una garantía mejor puede bajar el interés, y también puede llevarse el bien que produce. Comparamos las opciones por costo y por lo que cada una pone en riesgo.", "Vamos a renovar el crédito de la empresa en Brasil."),
        ("El banco pidió aval de los socios", "El aval une el patrimonio personal con la empresa. Vemos si se puede ofrecer cuentas por cobrar, máquina o vehículo en su lugar y negociamos el límite por escrito.", "Un banco en Brasil pidió aval de los socios."),
        ("Un cliente en Brasil pidió recuperación judicial", "Su crédito tiene clase, plazo y voto. Verificamos el valor en la lista, pedimos la corrección si hace falta y evaluamos el plan.", "Un cliente en Brasil pidió recuperación judicial.")],
    "assumir-o-erro-reduz-processos-estudo-michigan": [
        ("Recibimos un reclamo serio ahora", "La primera respuesta puede ser usada como prueba después. Leemos el mensaje del cliente y lo que ya se dijo, y escribimos con usted la respuesta, con fecha y responsable.", "Recibimos un reclamo serio de un cliente en Brasil."),
        ("El cliente ya nos demandó", "El acuerdo todavía es posible, con otra cuenta: valor pedido, costo de la defensa y probabilidad de condena. Comparamos los números y decimos si conviene proponer o defenderse.", "Un cliente nos demandó en Brasil."),
        ("Los reclamos se repiten cada mes", "Cuando el mismo problema vuelve, falta buscar la causa. Armamos los pasos de atención, el valor que el equipo puede acordar y el modelo de acuerdo.", "Los reclamos se repiten cada mes en Brasil.")],
    "origem-da-sociedade-limitada-ltda-no-brasil": [
        ("Usamos el contrato social estándar", "El modelo del registro rara vez dice cómo sale un socio o quién decide en un empate. Leemos su contrato social y devolvemos la lista de lo que falta, por importancia.", "Nuestra empresa en Brasil usa el contrato social estándar."),
        ("Un socio no aportó el capital prometido", "Los acreedores pueden cobrar lo que falta a cualquier socio, incluso a quien ya pagó su parte. Revisamos los comprobantes y escribimos la forma de regularizar.", "Un socio de nuestra empresa en Brasil no aportó el capital."),
        ("Queremos abrir una empresa en Brasil", "La limitada acepta socios extranjeros y un solo dueño. Definimos actividad, capital, administrador y régimen tributario antes del registro.", "Queremos abrir una sociedad limitada en Brasil.")],
    "trabalho-hibrido-estudo-1612-funcionarios": [
        ("El equipo ya trabaja desde casa sin nada escrito", "La ley laboral brasileña trata el híbrido como teletrabajo y pide contrato o adenda. Ordenamos los documentos, el control de horario y el costo de equipos e internet.", "Nuestro equipo en Brasil trabaja desde casa sin nada escrito."),
        ("Queremos a todos de vuelta en la oficina", "La empresa puede ordenar el regreso, con al menos 15 días de transición. Revisamos los contratos y preparamos el aviso.", "Queremos que nuestro equipo en Brasil vuelva a la oficina."),
        ("Contratamos personas en Brasil desde el exterior", "Un prestador que sigue su horario y sus órdenes puede ser considerado empleado. Comparamos prestador, empleado y empresa local, con el costo de cada opción.", "Contratamos personas en Brasil desde el exterior.")],
}

def casos(lang, h1, itens):
    """Bloco dos casos, com o mesmo desenho e a mesma medição das páginas em português."""
    t, e = TX_CH[lang], lambda x: escape(x, quote=False)
    oi = t["oi"].format(h=h1)
    li = "".join(f'<details name="caso"><summary>{e(r)}</summary><p>{e(x)}</p><a href="{WA}{quote(oi + m)}" target="_blank" rel="noopener" data-ev="wa_caso">{t["bt"]}</a></details>' for r, x, m in itens)
    return f'<div class="caso"><p>{t["q"]}</p>{li}</div>'


def passos(lang):
    t = TX_CH[lang]
    return f'<h3>{t["h"]}</h3><ol>' + "".join(f"<li>{x}</li>" for x in t["p"]) + f'</ol><p>{t["n"]}</p>'


SERV_CH = {
    "brazil-import-customs-defense": [
        ("Our goods are held or seized", "The challenge to a seizure notice is due 20 days from the date of notice. We read the notice, gather the evidence and file the defense with your importer.", "Our goods are held at customs in Brazil."),
        ("We received a customs fine", "The answer depends on the product code, the declared value and the documents. We check the ground for the fine and the calculation, and say whether to pay or to challenge.", "We received a customs fine in Brazil."),
        ("We are preparing the first shipment", "The importer registers each product before the declaration, and that data comes from you. We review the catalog, the code, the documents and the contract with the importer.", "We are preparing our first shipment to Brazil.")],
    "brazil-legal-representative": [
        ("We run a platform, app or online service", "Internet application providers need a head office and a legal representative in Brazil. We check whether the decree reaches your service and which powers the representative must hold.", "We run an online service used in Brazil."),
        ("We sell to Brazil from abroad", "Sales subject to CBS and IBS require non-resident tax registration, with no minimum threshold. We check your sales model and prepare the registration documents.", "We sell to Brazil from abroad."),
        ("We are shareholders or directors of a Brazilian company", "A foreign shareholder of a corporation needs a representative with power to receive service of process. We draft the power of attorney and define its limits.", "We are shareholders or directors of a Brazilian company.")],
    "consumer-litigation-defense-brazil": [
        ("We have just been served", "Ordinary civil cases give 15 business days for the defense, and small claims turn on the hearing. We read the summons, set the calendar and define the strategy.", "We have just been served in a Brazilian lawsuit."),
        ("We have hundreds of similar cases", "Volume comes from a policy or a supplier that can change. We group the cases by cause, set a settlement range for each group and report to your legal team in English.", "We have a large portfolio of consumer cases in Brazil."),
        ("We want to change law firms", "A transfer needs a list of cases, deadlines and deposits checked one by one. We take over in stages, so that no hearing is left without a lawyer.", "We want to transfer our litigation portfolio in Brazil.")],
}
