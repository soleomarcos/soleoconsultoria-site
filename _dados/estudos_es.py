# -*- coding: utf-8 -*-
"""Negócios em Dados em espanhol. Mesma marcação de estudos.py; "pt" é o slug do artigo em português."""
ES = [
dict(pt="imposto-das-janelas-limites-tributarios-empresa", slug="impuesto-ventanas-limites-tributarios-brasil", area="Tributario", crumb="Impuesto a las ventanas",
 title="El impuesto a las ventanas y los límites tributarios",
 h1="El impuesto a las ventanas y los límites tributarios que deciden por su empresa",
 desc="En la Inglaterra del siglo XVIII, las familias tapiaban ventanas para pagar menos. El estudio con 493 casas ayuda a decidir sobre límites tributarios en Brasil.",
 curta="cuando el impuesto sube en escalón, las personas se detienen justo antes, aunque eso empeore su vida. Pasó con las ventanas inglesas y pasa con el Simples Nacional de Brasil. Antes de frenar el crecimiento para quedarse en un tramo, calcule cuánto cuesta pasarlo y cuánto cuesta quedarse.",
 corpo="""
En 1696 Inglaterra creó un impuesto a las ventanas. La idea parecía razonable. Una casa con muchas ventanas era de gente rica, y el inspector podía contarlas desde la calle. Debía durar tres años. Se derogó en 1851, después de 155.

FOTO|imposto-das-janelas

Lo que hicieron las familias le resultará conocido a cualquier empresa que haya pensado en facturar menos en diciembre para no cambiar de tramo.

## Lo que muestran 493 casas
Entre 1747 y 1757, la casa con menos de diez ventanas no pagaba el cargo por ventana. Con diez, la familia pagaba seis peniques por cada una. Con 15, nueve peniques. Con 20, un chelín. La décima ventana hacía pagar también las nueve anteriores.

Los economistas Wallace Oates y Robert Schwab encontraron registros de 493 casas de ese período. Si el impuesto no influyera en nadie, el número de ventanas se repartiría de forma suave. En cambio, las casas se amontonan justo debajo de cada límite.

GRAF|Las casas se detenían una ventana antes del impuesto|Porcentaje de casas de la muestra, por número de ventanas (1747 a 1757)|Oates y Schwab, Lincoln Institute of Land Policy
: 8 ventanas = 3.9 | 3,9%
: 9 ventanas (último número exento) = 18.4 | 18,4% | *
: 10 ventanas = 4.6 | 4,6%
: 14 ventanas (antes de los 9 peniques) = 16.6 | 16,6% | *
: 19 ventanas (antes de 1 chelín) = 7.1 | 7,1% | *

Cuando la exención bajó a menos de ocho ventanas, en la década de 1760, el amontonamiento se movió con ella. En otra muestra, de 170 casas, el 28,2% tenía exactamente siete.

FICHA
: Autores = Wallace Oates y Robert Schwab, publicado por el Lincoln Institute of Land Policy
: Datos = Registros fiscales de 493 casas inglesas de 1747 a 1757 y de 170 casas de 1761 a 1765
: Resultado = Las casas se concentran en el último número antes de cada aumento
: Límites = Muestra pequeña de registros que sobrevivieron; el costo se estima con un modelo económico

## La parte cara no aparecía en el recibo
La familia que tapiaba una ventana ahorraba en impuesto y pasaba a vivir en una casa oscura. Ese segundo costo no le rendía nada al gobierno. Los economistas lo llaman pérdida irrecuperable de eficiencia. En las casas que estaban sobre el límite, los autores calculan una pérdida de cerca del 62% del impuesto pagado. En el promedio de todas, el 14%.

CTAM|¡Hola! Leí el artículo sobre límites tributarios y quiero revisar el régimen de nuestra empresa en Brasil.|¿Su empresa en Brasil está cerca de un límite de facturación? Calculamos cuánto cuesta pasarlo y cuánto cuesta quedarse.

## Dónde están las ventanas en Brasil
El Simples Nacional es el régimen simplificado para empresas que facturan hasta R$ 4,8 millones al año. Pasar de un tramo a otro es gradual, porque la tabla incluye una deducción. Facturar un real más no le hace perder dinero. Los escalones de verdad están en otros puntos:

- **Factor R.** Muchas empresas de servicios pagan por una tabla más barata si la nómina llega al 28% de los ingresos, y por una más cara si no llega.
- **Sublímite de R$ 3,6 millones.** Por encima, el ICMS estatal y el ISS municipal salen del pago único y se calculan aparte.
- **Techo de R$ 4,8 millones.** Quien lo pasa sale del régimen.

### Un ejemplo con el factor R
Una empresa de servicios factura R$ 360.000 en 12 meses. Con las tablas de 2026:

| | Nómina del 27% | Nómina del 28% |
| Nómina en 12 meses | R$ 97.200 | R$ 100.800 |
| Tabla aplicada | V | III |
| Alícuota efectiva | 16,75% | 8,60% |
| Impuesto del año | R$ 60.300 | R$ 30.960 |

Por falta de R$ 3.600 de nómina, la empresa paga R$ 29.340 más. Aquí el escalón castiga a quien no mira.

## Cuando frenar cuesta más que el impuesto
El error contrario es más común. El dueño rechaza un pedido en noviembre, posterga una factura o abre una segunda empresa a nombre de un familiar solo para seguir en el régimen. La ventana quedó tapiada. El impuesto es menor y la empresa también.

Suponga que una empresa ya facturó R$ 4,7 millones y recibe en diciembre un pedido de R$ 300.000, con margen del 25%. Rechazarlo cuesta R$ 75.000, con certeza. Si el cambio de régimen agrega R$ 40.000 de impuesto el año siguiente, aceptar era mejor. Si agrega R$ 120.000, conviene negociar la entrega para enero o subir el precio.

En nuestra lectura, frenar ventas por más de unos meses casi nunca compensa. Y dividir la operación entre empresas con la misma caja, el mismo personal y el mismo mando puede ser tratado como simulación por el fisco brasileño.

## Qué hacer antes de marzo de 2027
1. **Sume los últimos 12 meses** Ingresos y nómina por mes, con proyección hasta junio.
2. **Marque la distancia a cada límite** Menos del 10% pide un cálculo detallado.
3. **Calcule los dos lados** Impuesto, cargas y margen de la venta que dejaría de hacer.
4. **Incluya la CBS y el IBS** Del 1 al 31 de marzo de 2027, quien está en el Simples decide si paga los dos tributos nuevos por separado en el segundo semestre. La elección cambia el crédito fiscal que recibe su cliente.

Si el resultado queda cerca del empate, prefiera el camino que deja crecer a la empresa. En [consultoría sobre la reforma tributaria de Brasil](/es/consultoria-reforma-tributaria-brasil/) explicamos cómo trabajamos con su contador.
""",
 pitch="Revisamos ingresos, nómina y contratos de los últimos 12 meses y le decimos por escrito qué régimen conviene a su empresa en Brasil. Su contador participa en el cálculo.",
 msg="¡Hola! Leí el artículo sobre el impuesto a las ventanas y quiero revisar nuestro régimen tributario en Brasil.",
 chamada="¿Su empresa está frenando el crecimiento en Brasil por causa del impuesto? La primera conversación es gratuita.",
 faq=[("¿Existió de verdad el impuesto a las ventanas?", "Sí. Inglaterra lo creó en 1696 y lo derogó en 1851. Aún hay edificios británicos con ventanas tapiadas, aunque no todas se cerraron por el impuesto."),
      ("¿Facturar más en el Simples puede dejar menos dinero?", "Dentro de los tramos, no, porque la deducción suaviza el paso. El problema aparece en el factor R, en el sublímite de R$ 3,6 millones y en el techo de R$ 4,8 millones."),
      ("¿Una empresa de dueños extranjeros puede usar el Simples?", "En general, no. La ley excluye a las empresas con un socio domiciliado en el exterior o con otra empresa como socia. Revise la estructura antes de elegir el régimen.")]),

dict(pt="preco-ou-volume-1-por-cento-lucro-operacional", slug="precio-o-volumen-1-por-ciento-utilidad-operativa", area="Finanzas", crumb="Precio o volumen",
 title="Precio o volumen: qué hace un 1% con la utilidad",
 h1="Precio, volumen o costo: dónde un 1% rinde más utilidad",
 desc="Un estudio con 2.463 empresas muestra que un 1% más de precio eleva la utilidad operativa un 11,1%, contra un 3,3% del volumen. Vea la cuenta de los descuentos.",
 curta="en 2.463 empresas, un 1% más de precio aumentaba la utilidad operativa un 11,1% en promedio. El mismo 1% en volumen rendía un 3,3%. Con el descuento pasa lo contrario. Bajar el precio un 5% puede exigir vender un 14% más solo para empatar.",
 corpo="""
Cuando la utilidad aprieta, la reacción más común es vender más. Contratar vendedores, aumentar la publicidad, abrir una promoción. Un estudio publicado en Harvard Business Review sugiere mirar antes hacia otro lado.

En 1992, los consultores Michael Marn y Robert Rosiello, de McKinsey, usaron las cifras promedio de 2.463 empresas para responder una pregunta sencilla. Si mejora una sola cosa un 1% y deja el resto igual, ¿cuánto cambia la utilidad?

GRAF|El precio pesa más que el volumen|Aumento promedio de la utilidad operativa por cada 1% de mejora|Marn y Rosiello, Harvard Business Review, 1992
: Precio = 11.1 | 11,1% | *
: Costo variable = 7.8 | 7,8%
: Volumen de ventas = 3.3 | 3,3%
: Costo fijo = 2.3 | 2,3%

El real adicional de precio llega casi entero a la utilidad. El real adicional de ventas trae consigo mercadería, comisión y flete.

FICHA
: Autores = Michael Marn y Robert Rosiello, Harvard Business Review, septiembre y octubre de 1992
: Datos = Economía promedio de 2.463 empresas
: Resultado = Un 1% más de precio, sin perder volumen, eleva la utilidad operativa un 11,1%
: Límites = Promedio de empresas grandes de principios de los años noventa; supone que el cliente no compra menos con el precio nuevo

## Rehaga la cuenta con sus números
Suponga una empresa que vende R$ 100.000 al mes, con R$ 60.000 de costo variable y R$ 32.000 de costo fijo. Quedan R$ 8.000.

| Cambio del 1% | Efecto en el mes | Nueva utilidad | Variación |
| Precio 1% mayor | + R$ 1.000 | R$ 9.000 | 12,5% |
| Costo variable 1% menor | + R$ 600 | R$ 8.600 | 7,5% |
| Volumen 1% mayor | + R$ 400 | R$ 8.400 | 5,0% |
| Costo fijo 1% menor | + R$ 320 | R$ 8.320 | 4,0% |

El ejemplo deja fuera el impuesto sobre la venta, que reduce un poco la ganancia del precio. Cuanto menor es el margen, mayor es la diferencia entre las filas. Un distribuidor que gana el 3% siente cada punto de descuento mucho más que una oficina que gana el 30%.

CTAM|¡Hola! Leí el artículo sobre precio y utilidad y quiero revisar nuestros márgenes en Brasil.|¿Conoce el margen de cada producto o contrato en Brasil? Hacemos esa cuenta con usted y con su contador.

## El descuento del 5% que nadie anotó
En la misma empresa, el vendedor da un 5% para cerrar. El precio baja a R$ 95.000, los costos siguen donde estaban y la utilidad pasa de R$ 8.000 a R$ 3.000. Es un 62,5% menos.

GRAF|Cuánto más hay que vender para compensar el descuento|Volumen adicional necesario con margen de contribución del 40%|Cálculo de Soléo Consultoría Empresarial
: Descuento del 3% = 8.1 | 8,1%
: Descuento del 5% = 14.3 | 14,3% | *
: Descuento del 10% = 33.3 | 33,3%
: Descuento del 15% = 60 | 60,0%

El artículo de 1992 también advierte sobre las rebajas que no salen en la factura, como plazos más largos, flete gratis, bonificaciones y comisión de la tarjeta. Súmelas por cliente. A menudo el mayor comprador es el que menos deja.

## El plazo también es un descuento
El cliente pide 60 días para pagar una compra de R$ 100.000, y su empresa se financia al 2% mensual. Esperar cuesta cerca de R$ 4.000. Dar 60 días sin cobrar equivale a un descuento del 4% que nadie llamó descuento.

| Condición ofrecida | Costo aproximado en R$ 100.000 |
| Pago al contado con 3% de descuento | R$ 3.000 |
| 30 días sin recargo | R$ 2.000 |
| 60 días sin recargo | R$ 4.040 |
| 90 días sin recargo | R$ 6.120 |

En Brasil las tasas de interés son altas. Revise esta tabla cada vez que el banco cambie la suya.

## Subir el precio sin perder al cliente
El estudio supone volumen constante, y la vida real no lo concede. La pregunta útil es cuántos clientes puede perder. Con el margen del ejemplo, un aumento del 5% se paga aunque las ventas caigan hasta un 11,1%.

1. **Empiece donde nadie compara** Servicio a medida, urgencia, artículos de bajo valor. Deje para el final el producto que el cliente cotiza en tres lugares.
2. **Cambie descuento por contrapartida** Pago al contado, volumen mínimo o contrato más largo.
3. **Ponga un límite al vendedor** Hasta un 3% por su cuenta. Más que eso, con aprobación y motivo registrado.
4. **Revise los contratos largos** Sin cláusula de reajuste, la inflación baja su precio todos los meses.

## Por qué 2027 es el año de esta cuenta en Brasil
El nuevo tributo federal, la CBS, sustituye al PIS y a la Cofins el 1 de marzo de 2027 y se cobrará por fuera del precio. Quien repita la lista anterior puede dar un descuento sin darse cuenta, o subir el precio sin querer. Pruebe el efecto en el [simulador de CBS e IBS](/es/simulador-cbs-ibs/).

Tome sus 20 mayores ventas de noviembre y calcule el margen de cada una después de descuento, flete y plazo. Apostamos a que al menos una lo va a sorprender.
""",
 pitch="Medimos el margen por producto, cliente y contrato, mostramos dónde el descuento consume la utilidad y entregamos una política de precios por escrito, ya con CBS e IBS.",
 msg="¡Hola! Leí el artículo sobre precio y volumen y quiero revisar nuestros precios en Brasil.",
 chamada="¿Cuánto vale un 1% de precio en su operación en Brasil? Traiga los ingresos y costos del último mes a la primera conversación, que es gratuita.",
 faq=[("¿Conviene más subir el precio o vender más?", "A corto plazo, el precio suele rendir más por punto porcentual, porque no trae costo variable. El límite es la pérdida de clientes. Calcule antes cuántos puede perder sin reducir la utilidad."),
      ("¿Cómo calculo el volumen adicional que exige un descuento?", "Divida el descuento por el margen de contribución que queda. Con margen del 40% y descuento del 5%, divida 5 por 35. El resultado es un 14,3% más de volumen."),
      ("¿Un estudio de 1992 todavía sirve?", "Sirve la lógica. El 11,1% exacto es de aquella muestra. Rehaga la cuenta con su margen.")]),

dict(pt="tempo-para-cobrar-contrato-na-justica-por-estado", slug="tiempo-para-cobrar-contrato-brasil-por-estado", area="Contratos", crumb="Cobrar un contrato",
 title="Cuánto tarda cobrar un contrato en Brasil, por estado",
 h1="Cobrar un contrato lleva 538 días en Sergipe y 1.516 en Espírito Santo",
 desc="El Banco Mundial midió cuánto tiempo y dinero cuesta cobrar un contrato en cada estado de Brasil. Vea qué escribir antes de firmar para depender menos del juez.",
 curta="para un cobro comercial común, el Banco Mundial estimó de 538 días en Sergipe a 1.516 en Espírito Santo. El promedio del país fue de unos 32 meses. Buena parte de ese tiempo se evita antes de la firma, con prueba de entrega, un documento que permita ejecución directa y una etapa de acuerdo con plazo.",
 corpo="""
Una empresa vende mercadería por encargo, el comprador dice que llegó con defectos y no paga. La vendedora demanda, hay peritaje, sale la sentencia y empieza la búsqueda del dinero. ¿Cuánto pasa hasta el último paso?

El Banco Mundial hizo esa pregunta sobre el mismo caso estándar en los 26 estados de Brasil y en el Distrito Federal. La respuesta depende de la dirección.

GRAF|El mismo contrato, casi tres años de diferencia|Días entre el inicio del cobro y el pago, en un caso estándar|Banco Mundial, Doing Business Subnacional Brasil 2021
: Sergipe, el más rápido = 538 | 538 días | *
: Brasil, promedio aproximado = 960 | 32 meses
: Espírito Santo, el más lento = 1516 | 1.516 días | *

FICHA
: Autor = Banco Mundial, Doing Business Subnacional Brasil 2021
: Qué midió = Tiempo, costo y calidad del proceso para cobrar una venta en disputa, con peritaje
: Dónde = Capitales de los 26 estados y Distrito Federal
: Límites = Caso estándar estimado con especialistas locales, con datos de 2021

## Las cifras más recientes del país
El retrato de 2021 ayuda a comparar estados. Para la situación actual, el dato es del Consejo Nacional de Justicia. Según el informe Justicia en Números 2026, el país tiene 75,5 millones de procesos en curso y recibió 40,9 millones de casos nuevos. En primera instancia, la fase en que el juez decide quién tiene razón tarda en promedio 1 año y 3 meses hasta la sentencia. En la ejecución, que es la fase de cobrar, el promedio hasta la sentencia sube a 4 años y 11 meses.

El informe también mide cuánto tiempo llevan en la Justicia los procesos aún abiertos: 2 años y 5 meses en la primera fase y 4 años y 9 meses en la ejecución. Esa es la edad de los procesos en curso y no indica cuánto falta para que terminen. Los promedios reúnen todas las ramas de la Justicia, y el de ejecución incluye el cobro de impuestos. Sirven como referencia del país, sin predecir la duración de un caso.

Cobrar lleva casi cuatro veces el tiempo de obtener la sentencia. Por eso, la pregunta más útil antes de firmar es qué bienes de ese cliente podría alcanzar usted.

## Cuánto cuesta esperar
Los gastos del proceso iban del 3,7% del valor cobrado en Rio Grande do Norte al 13,4% en Piauí, sin contar los honorarios del abogado.

Falta sumar el dinero parado. Una factura de R$ 100.000 que tarda 32 meses le cuesta R$ 32.000 a una empresa que paga 1% mensual en el banco, en interés simple. Con un margen del 10%, tiene que vender R$ 320.000 más solo para cubrir la espera.

CTAM|¡Hola! Leí el artículo sobre el tiempo de cobro y quiero revisar nuestros contratos en Brasil.|¿Su contrato permite cobrar directamente, sin discutir primero si la deuda existe? Envíenos un modelo y lo verificamos.

## Qué escribir antes de firmar
Usted no controla los plazos del tribunal. El punto de partida, sí. Un contrato que ya nace como título ejecutivo se salta la primera fase, que tarda en promedio 1 año y 3 meses hasta la sentencia, y empieza por la ejecución.

| Problema en el proceso | Qué lo resuelve en el contrato |
| Discutir si la deuda existe | Firma del deudor y de dos testigos, o firma electrónica con integridad verificada por un proveedor |
| Discutir si la mercadería llegó | Recibo firmado o aceptación electrónica, con nombre, fecha y plazo corto para reclamar |
| Discutir si había defecto | Especificación técnica anexa y perito elegido por ambas partes |
| No encontrar bienes | Garantía personal, alienación fiduciaria, seguro o retención |
| Proceso lejos de su sede | Cláusula de foro ligada al domicilio de las partes o al lugar de cumplimiento |

La regla sobre el foro cambió en 2024. Desde la Ley 14.879, elegir un tribunal sin vínculo con las partes o con la obligación puede tratarse como práctica abusiva, y el juez puede enviar el caso a otro lugar. Copiar el estado más rápido del gráfico no funciona.

Si firma desde el exterior, defina también el idioma del contrato, la ley aplicable y cómo se notificará a la otra parte. Una sentencia extranjera necesita el reconocimiento del Superior Tribunal de Justicia de Brasil antes de ejecutarse.

## La etapa que casi nadie escribe
Una cláusula de solución por etapas ocupa un párrafo. Primero, una reunión entre responsables en diez días. Luego, mediación en treinta. Solo después, la justicia o el arbitraje. La empresa que debía por desorden suele pagar en la primera etapa. La que no piensa pagar queda identificada en 40 días.

El arbitraje es más rápido y también caro. Para contratos pequeños preferimos buena garantía y ejecución directa.

## Cuánto exigir a cada cliente
| Saldo abierto por cliente | Exigencia mínima sugerida |
| Hasta R$ 5.000 | Pedido por escrito, factura y comprobante de entrega |
| De R$ 5.000 a R$ 50.000 | Contrato firmado y consulta de crédito antes de la entrega |
| De R$ 50.000 a R$ 200.000 | Lo anterior, garantía personal y entrega por etapas |
| Más de R$ 200.000 | Garantía sobre un bien o cuentas por cobrar, seguro de crédito o anticipo |

Son valores de partida. Bájelos si su caja es corta. La prueba es si su flujo de caja aguanta 32 meses de espera.

## Revise primero estos contratos
1. **Sus cinco mayores clientes** Ahí un atraso compromete la caja.
2. **Los que no tienen firma** Un pedido por WhatsApp prueba la relación y deja el valor abierto a discusión.
3. **Los que pasan de marzo de 2027** Entra en vigor la CBS, y un contrato sin regla de traslado se vuelve otra disputa.

Trabajamos con empresas de América Latina y España que venden o invierten en Brasil, y respondemos en español.
""",
 pitch="Revisamos su contrato estándar, la prueba de entrega y las garantías, y le devolvemos un modelo listo para usar en Brasil, con instrucciones en español para su equipo comercial.",
 msg="¡Hola! Leí el artículo sobre el cobro de contratos en Brasil y quiero revisar los nuestros.",
 chamada="¿Prefiere resolver en el contrato lo que llevaría años en el juzgado? Contáctenos. La primera conversación es gratuita.",
 faq=[("¿Podemos elegir cualquier ciudad de Brasil como foro?", "No. Desde la Ley 14.879/2024, el foro debe tener relación con el domicilio o la residencia de una de las partes, o con el lugar de la obligación."),
      ("¿Un contrato con firma electrónica necesita testigos?", "Para valer como título ejecutivo, el Código de Proceso Civil brasileño dispensa los testigos cuando el proveedor verifica la integridad de la firma."),
      ("¿Los plazos de 2021 siguen iguales?", "No necesariamente. Sirven para comparar estados en el mismo caso. Para el cuadro actual del país, use el informe anual Justicia en Números.")]),

dict(pt="produtividade-agropecuaria-brasil-por-bioma", slug="productividad-agropecuaria-brasil-por-bioma", area="Agronegocio", crumb="Productividad agropecuaria",
 title="Productividad agropecuaria en Brasil: qué la explica",
 h1="Por qué el Cerrado duplicó su productividad y la Caatinga quedó quieta",
 desc="Cuatro censos y 32 años de datos muestran dónde creció la productividad agropecuaria de Brasil, cuánto vino de la investigación pública y qué cambia.",
 curta="entre 1985 y 2017, la productividad agropecuaria de Brasil creció un 1,56% al año. En el Cerrado fue un 2,43%; en la Caatinga, un 0,07%. La investigación pública explica cerca del 42% de la mejora del país. En cada finca, la diferencia está en la técnica adoptada, en un contrato que permita invertir y en conocer el costo por lote.",
 corpo="""
Producir más con más tierra, fertilizante y maquinaria es escala. Producir más con los mismos recursos es productividad. Los economistas la miden con la productividad total de los factores, que compara todo lo que sale de la finca con todo lo que entra.

FOTO|cerrado

Un estudio publicado por el Banco Interamericano de Desarrollo hizo esa cuenta para todo Brasil con cuatro censos agropecuarios, de 1985 a 2017.

GRAF|Cada bioma creció a su ritmo|Crecimiento anual de la productividad total de los factores, 1985 a 2017|Banco Interamericano de Desarrollo
: Cerrado = 2.43 | 2,43% | *
: Brasil = 1.56 | 1,56%
: Bosque Atlántico = 1.25 | 1,25%
: Amazonia = 1.02 | 1,02%
: Caatinga = 0.07 | 0,07%

Un punto porcentual al año parece poco. En 32 años, el Cerrado pasó a producir unas 2,2 veces lo que producía con el mismo conjunto de recursos. En la Caatinga, la mejora acumulada quedó cerca del 2%.

FICHA
: Autor = Estudio publicado por el Banco Interamericano de Desarrollo
: Datos = Censos agropecuarios de 1985, 1995/96, 2006 y 2017, con unas 3.800 unidades territoriales
: Resultado = 1,56% al año, cerca del 60% de todo el crecimiento de la producción
: Límites = Promedio por territorio; no mide una finca ni un cultivo aislado

## De dónde vino la mejora
La investigación pública, con Embrapa al frente, aportó 0,67 puntos porcentuales al año, cerca del 42% del total. La escolaridad en el campo sumó 0,27. El clima restó 0,56.

GRAF|La investigación sumó, el clima restó|Efecto en la productividad, en puntos porcentuales al año|Banco Interamericano de Desarrollo
: Investigación pública (a favor) = 0.67 | + 0,67 | *
: Escolaridad (a favor) = 0.27 | + 0,27
: Clima (en contra) = 0.56 | − 0,56

Sin el deterioro de la lluvia y la temperatura, el crecimiento habría sido más de un tercio mayor. Quien siembra ya paga ese costo, con seguro o sin él.

## La distancia entre la finca promedio y la mejor
Un trabajo anterior, del Departamento de Agricultura de Estados Unidos, midió la diferencia entre productores brasileños. De 1985 a 2006, las fincas más eficientes ganaron un 4,4% anual. La finca promedio, un 2,5%. En 21 años, las primeras multiplicaron su resultado por 2,5 y las segundas por 1,7. Ambas tenían acceso a la misma investigación pública. Lo que cambió fue la adopción.

CTAM|¡Hola! Leí el artículo sobre productividad agropecuaria en Brasil y quiero hablar de un contrato rural.|¿Invierte en tierra arrendada en Brasil? Verificamos si el contrato protege lo que usted puso en el suelo.

## El contrato puede frenar la productividad
Corregir el suelo, regar y sembrar en directo lleva años en dar retorno. Quien arrienda por una campaña no corrige el suelo, porque la ganancia queda para el siguiente. Tres puntos del contrato rural brasileño cambian la decisión de invertir:

- **Plazo.** El Estatuto de la Tierra y su reglamento fijan plazos mínimos según la actividad. Un plazo acorde con el retorno vale más que una pequeña rebaja en la renta.
- **Mejoras.** Escriba cuáles autoriza el dueño, quién paga y cómo se calcula la indemnización al salir.
- **Preferencia.** El arrendatario tiene preferencia en la renovación y en la compra, dentro de los plazos legales. Perder la fecha es perder el derecho.

### La cuenta de la corrección del suelo
Un arrendatario gasta R$ 3.000 por hectárea para corregir el suelo, con efecto esperado de cinco campañas. En 200 hectáreas son R$ 600.000, o R$ 120.000 por campaña. Si el contrato termina después de la segunda, usó R$ 240.000 de la inversión y dejó R$ 360.000 en tierra ajena.

Un plazo de cinco campañas lo resuelve. También una renta menor en los primeros años, o una indemnización por la parte no usada, que baje cada campaña. Descubrirlo al devolver el campo no resuelve nada.

## Si el inversionista es extranjero
Brasil limita la compra y el arrendamiento de tierras rurales por extranjeros y por empresas brasileñas con control extranjero, con topes de superficie y exigencias de registro. Verifique la estructura antes de firmar o de pagar una seña. Un contrato que ignore esas reglas puede ser nulo.

## Qué medir en la próxima campaña
Conab, la agencia nacional de abastecimiento, estima la cosecha 2025/26 en 361,7 millones de toneladas de granos, un récord. El récord nacional no paga las cuentas de nadie. El número que importa es su costo por bolsa y por lote.

1. **Separe el costo por área** Un lote malo escondido en el promedio consume la ganancia de los demás.
2. **Compárese con usted mismo** Tres campañas, mismo cultivo, mismo lote.
3. **Reserve un área de prueba** Pequeña y con el resultado anotado, antes de cambiar toda la finca.
4. **Ponga el clima en el presupuesto** Seguro o reserva aparte, elegidos antes de sembrar.
5. **Revise la estructura** Persona física, empresa o condominio cambian el impuesto y, desde marzo de 2027, el crédito de CBS en los insumos.
""",
 pitch="Revisamos contratos de arrendamiento y aparcería, la estructura de la finca y sus tributos, junto con su contador y su agrónomo en Brasil.",
 msg="¡Hola! Leí el artículo sobre productividad agropecuaria en Brasil y quiero hablar de una inversión rural.",
 chamada="¿Quiere invertir en el campo brasileño con el contrato y el impuesto resueltos? La primera conversación es en línea y gratuita.",
 faq=[("¿Qué es la productividad total de los factores?", "Compara todo lo que produce la finca con todo lo que usa, como tierra, trabajo, máquinas e insumos. Cuando sube, la finca produce más con los mismos recursos."),
      ("¿Cuánto aportó la investigación pública en Brasil?", "En el estudio, 0,67 puntos porcentuales al año entre 1985 y 2017, cerca del 42% del crecimiento de la productividad."),
      ("¿Un extranjero puede arrendar tierra rural en Brasil?", "Sí, con límites. La ley restringe la superficie, exige registro y alcanza también a empresas brasileñas con control extranjero. Revise el caso antes de firmar.")]),

dict(pt="pratica-de-gestao-produtividade-estudo-fabricas", slug="practicas-de-gestion-productividad-experimento", area="Gestión", crumb="Gestión y productividad",
 title="Gestión y productividad: la prueba en 28 fábricas",
 h1="¿La gestión mejora el resultado? La prueba que comparó 28 fábricas en la India",
 desc="Los investigadores sortearon qué fábricas recibirían consultoría de gestión. La productividad subió un 17% en el primer año. Vea qué cambió y qué le sirve.",
 curta="sí, y hay una prueba por sorteo que lo muestra. En 28 fábricas de la India, las que recibieron consultoría fueron un 17% más productivas en el primer año, con un 43% menos de defectos. Cambiaron rutinas simples, como registrar, reunirse y decidir con el número en la mano.",
 corpo="""
Es difícil probar que la gestión da resultado. Una empresa bien administrada suele tener también más dinero, un dueño con más experiencia y un producto mejor. Compararla con otra no dice qué causó qué.

Un grupo de economistas, con Nicholas Bloom, de Stanford, lo resolvió con un método común en la medicina. Eligió fábricas textiles familiares cerca de Mumbai y sorteó cuáles recibirían cinco meses de consultoría. Las demás sirvieron de comparación.

GRAF|Qué cambió en las fábricas con consultoría|Diferencia frente a las fábricas de comparación|Bloom, Eifert, Mahajan, McKenzie y Roberts
: Defectos de calidad = 43 | 43% menos | *
: Inventario = 21.7 | 21,7% menos
: Productividad en el año 1 = 17 | 17% más | *

FICHA
: Autores = Nicholas Bloom, Benn Eifert, Aprajit Mahajan, David McKenzie y John Roberts
: Método = Sorteo de fábricas para recibir consultoría, con grupo de comparación
: Dónde = 28 fábricas de 17 empresas textiles familiares en la India
: Límites = Muestra pequeña, de un sector y un país; una versión preliminar indicaba una mejora del 11%

## Nada de tecnología cara
Los consultores no llevaron máquinas nuevas. Siguieron 38 prácticas de rutina, como registrar cada parada, medir defectos por turno, etiquetar el inventario y hacer una reunión diaria corta sobre los números del día anterior. Al inicio, las fábricas usaban el 25,6% de ellas. Al final, el 63,4%.

GRAF|Prácticas de gestión en uso|Porcentaje de las 38 prácticas adoptadas en las fábricas con consultoría|Bloom y coautores
: Antes = 25.6 | 25,6%
: Después = 63.4 | 63,4% | *

¿Por qué nadie lo hacía antes? Los dueños dijeron que no conocían la práctica o que no creían que valiera la pena. Muchos pensaban que la fábrica ya era buena.

## El dueño se califica mal
Otra investigación, ligada a la London School of Economics, pidió a los gerentes que calificaran su propia administración. La nota no tenía relación con la productividad de la empresa. A quien le iba mal se calificaba tan bien como a quien le iba bien. La opinión del dueño pesa menos que tres números medidos cada semana.

CTAM|¡Hola! Leí el artículo sobre gestión y productividad y quiero organizar nuestra operación en Brasil.|¿Quiere una mirada externa sobre su operación en Brasil? El diagnóstico inicial muestra dónde pierde tiempo y dinero.

## Llevarlo a un equipo pequeño
Una empresa de 15 personas no necesita 38 prácticas. Empiece por estas:

| Rutina | Cómo empezar | Qué muestra |
| Registro de fallas | Una planilla con fecha, producto, causa y costo | El error que se repite |
| Reunión diaria de diez minutos | Ventas, entregas atrasadas y caja | El problema el mismo día |
| Función escrita | Una página por cargo, con lo que decide solo | Lo que solo avanza con el dueño |
| Inventario o agenda contados | Control semanal por muestra | Dinero parado y horas vacías |
| Meta con plazo | Una por área, revisada cada mes | Quién necesita ayuda |

Un taller con R$ 80.000 de costo mensual y un 6% de retrabajo gasta R$ 4.800 al mes en rehacer servicios. Si redujera los defectos un 43%, como en el estudio, ahorraría R$ 2.064 al mes, casi R$ 25.000 al año. Tal vez su reducción sea la mitad. Aun así, paga el trabajo de anotar.

## El costo de la empresa que espera al dueño
Los dueños indios concentraban casi todas las decisiones. Una matriz en el exterior puede crear el mismo cuello de botella cuando el equipo de Brasil necesita aprobación para todo.

Haga esta prueba durante una semana. Anote cada interrupción y cuánto llevó. Doce al día, de 8 minutos, son 96 minutos diarios y más de 35 horas al mes. A R$ 150 la hora, son R$ 5.250 mensuales en decisiones que media página de reglas resolvería. Fije límites de descuento, compra y reparación que el equipo local decida solo, y revíselos a los 60 días.

## Lo que el estudio no prueba
Son 17 empresas de un sector y un país. La mejora en Brasil puede ser menor o mayor. Cuando los autores volvieron en 2017, cerca de la mitad de las prácticas adoptadas se había abandonado, sobre todo por cambio de gerente y falta de tiempo del dueño. Por eso preferimos empezar con pocas y mantenerlas.

## Un plan de 90 días
1. **Primer mes, medir** Elija tres números y anótelos todos los días. No corrija nada todavía.
2. **Segundo mes, una causa** Tome la falla más cara y cambie el proceso que la produce. Escriba la nueva forma en una página.
3. **Tercer mes, delegar** Dé la rutina a alguien que no sea el dueño, con fecha de revisión.

Cuando la falla viene de una función mal definida o de un contrato vago con un proveedor, la solución es jurídica y administrativa a la vez. Ahí trabajamos nosotros.
""",
 pitch="Mapeamos las rutinas de la empresa, elegimos las pocas que cambian el resultado y dejamos proceso, función y contrato por escrito, con seguimiento.",
 msg="¡Hola! Leí el artículo sobre gestión y productividad y quiero organizar nuestra operación en Brasil.",
 chamada="¿Su operación en Brasil depende de una sola persona para todo? Cuéntenos cómo es su semana. La primera conversación es gratuita.",
 faq=[("¿La consultoría de gestión sirve para empresas pequeñas?", "La prueba más citada se hizo con empresas familiares medianas. En las menores vale el principio. Pocas rutinas, medidas cada semana, con un responsable."),
      ("¿Por dónde empezar?", "Por el registro de fallas durante un mes. Muestra qué proceso cuesta más y evita cambiar lo que ya funciona."),
      ("¿Cuánto tarda en verse el resultado?", "En el estudio, las fábricas recibieron cinco meses de consultoría, y la mejora se midió en el primer año.")]),

dict(pt="sucessao-familiar-desempenho-da-empresa-estudo", slug="sucesion-familiar-desempeno-de-la-empresa", area="Sucesión", crumb="Sucesión familiar",
 title="Sucesión familiar: qué muestran 5.334 empresas",
 h1="¿Un hijo o un ejecutivo? Lo que 5.334 sucesiones muestran sobre el resultado",
 desc="En Dinamarca, pasar el mando a un pariente redujo el retorno de la empresa en al menos 4 puntos. Entienda el estudio y cómo preparar una sucesión en Brasil.",
 curta="en el estudio danés, pasar el mando a un pariente redujo el retorno sobre activos en al menos 4 puntos porcentuales. El resultado no condena al heredero. Condena la elección hecha solo por el apellido. Separe quién será dueño de quién va a administrar y decídalo con un criterio escrito.",
 corpo="""
La empresa familiar va bien y los hijos trabajan en ella. ¿Debe asumir uno de ellos? La respuesta suele venir del corazón, del orden de nacimiento o de una enfermedad que nadie esperaba.

Cuatro economistas quisieron saber qué pasa con el resultado después del cambio. El problema era el de siempre. Una familia puede entregar la empresa al hijo cuando va bien y llamar a alguien de afuera cuando va mal, o al revés. Comparar los dos grupos engañaría.

## La salida fue mirar al primer hijo
Usaron un hecho que la familia no controla, el sexo del primer hijo del jefe que salía. Si era varón, el mando quedaba en la familia el 39% de las veces. Si era mujer, el 29,4%. El dato dice bastante sobre las costumbres de la época. Para la estadística funciona como un sorteo, porque el sexo del bebé no depende de la salud de la empresa.

GRAF|La sucesión familiar dependía del primer hijo|Porcentaje de sucesiones familiares en Dinamarca, 1994 a 2002|Bennedsen, Nielsen, Pérez-González y Wolfenzon
: Primer hijo varón = 39 | 39,0% | *
: Primera hija mujer = 29.4 | 29,4%
: Todas las empresas = 33.3 | 33,3%

Con ese método, pasar el mando a un pariente bajó el retorno operativo sobre activos en al menos cuatro puntos porcentuales. La comparación simple mostraba solo 1,4 puntos y escondía buena parte del costo.

FICHA
: Autores = Morten Bennedsen, Kasper Nielsen, Francisco Pérez-González y Daniel Wolfenzon
: Datos = 5.334 cambios de mando en empresas danesas, de 1994 a 2002
: Resultado = Caída de al menos 4 puntos en el retorno sobre activos tras la sucesión familiar
: Límites = Dinamarca, hace más de 20 años; muestra el promedio, y hay sucesores de la familia con muy buen resultado

## Dónde la pérdida fue mayor
La diferencia creció en sectores que cambian rápido, con mano de obra calificada, y en empresas más grandes. Cuanto más depende el negocio de decisiones técnicas, más caro es elegir entre tres o cuatro personas.

Una empresa con R$ 5 millones en activos y un retorno del 12% genera R$ 600.000 al año. Con cuatro puntos menos, R$ 400.000. La diferencia de R$ 200.000 pagaría a un buen director contratado.

CTAM|¡Hola! Leí el artículo sobre sucesión familiar y quiero conversar sobre una empresa familiar en Brasil.|¿La sucesión sigue solo en la cabeza del fundador? Ayudamos a convertirla en reglas escritas, con la familia en la misma mesa.

## Dueño y administrador son cargos distintos
El heredero tiene derecho a la herencia. El cargo de administrador no forma parte de ella. Muchos conflictos nacen de tratar los dos como un paquete.

| Decisión | Pregunta | Dónde se registra en Brasil |
| Propiedad | ¿Quién recibe las cuotas, cuándo y con qué protección? | Holding, donación con reserva de usufructo, testamento |
| Mando | ¿Quién administra, con qué metas y por cuánto tiempo? | Contrato social, contrato de gestión |
| Convivencia | ¿Quién de la familia puede trabajar allí y con qué sueldo? | Protocolo familiar |
| Salida | ¿Cómo vende su parte un heredero? | Acuerdo de socios, con fórmula de precio |

La holding familiar resuelve la primera fila. Las otras tres necesitan reglas propias. Si hay herederos que viven en el exterior, sume a la lista la residencia fiscal y los poderes.

## Tres formas de organizar el mando
| Modelo | Cuándo suele servir | El cuidado |
| Heredero en la administración | Hay alguien preparado, que quiere el cargo y ya fue probado | La misma meta y evaluación que tendría un ejecutivo |
| Ejecutivo contratado | Nadie de la familia tiene el perfil o hay disputa entre hermanos | Límites de poder en el contrato y familia en el consejo |
| Transición mixta | El heredero promete y todavía no está listo | Plazo definido y criterio de salida del ejecutivo |

El tercero solo funciona si el fundador deja de decidir por fuera. Cuando el empleado aprende que basta con llamar al antiguo jefe, el nuevo mando terminó.

## Solo el 30% tiene reglas escritas
PwC consultó a 1.325 empresas familiares en 62 territorios entre abril y junio de 2025. Solo el 30% dijo tener un protocolo familiar. Las demás cuentan con la buena voluntad de personas que, en el momento de decidir, estarán de duelo o en disputa.

## Un plan de dos años
1. **Primeros tres meses, describa el cargo** Qué hace, decide y firma el fundador.
2. **Hasta el sexto mes, defina el criterio** Formación, experiencia fuera de la empresa y resultado mínimo. El mismo para parientes y para quien viene del mercado.
3. **En el primer año, pruebe** El candidato asume una unidad con meta. Evalúa alguien de fuera de la familia.
4. **En el segundo año, transfiera por etapas** Primero la operación, después el banco y al final el voto de desempate.
5. **Escriba el plan de emergencia** ¿Quién firma mañana si el fundador no puede? Esa respuesta no puede esperar dos años.

Si va a comprar una empresa familiar brasileña o a asociarse con ella, pida estos documentos antes de firmar.
""",
 pitch="Organizamos la sucesión en sus dos partes. La propiedad, con holding, donación y acuerdo de socios, y el mando, con criterios, metas y etapas por escrito.",
 msg="¡Hola! Leí el artículo sobre sucesión familiar y quiero conversar sobre una empresa familiar en Brasil.",
 chamada="¿Prefiere decidir la sucesión con calma, antes de que alguien tenga que decidirla con prisa? La primera conversación es gratuita.",
 faq=[("¿El estudio prueba que un hijo no debe asumir la empresa?", "No. Muestra una caída promedio cuando la elección se limita a la familia. Un heredero preparado y evaluado como un ejecutivo puede ser la mejor opción."),
      ("¿Qué es un protocolo familiar?", "Un documento en el que la familia define quién puede trabajar en la empresa, cómo se elige el mando, cómo se reparte la utilidad y cómo se resuelve un conflicto."),
      ("¿La holding resuelve la sucesión?", "Resuelve la transferencia de las cuotas y parte de los impuestos y de la sucesión hereditaria. Elegir quién administra necesita reglas propias.")]),

dict(pt="custo-de-vazamento-de-dados-brasil-2026", slug="costo-filtracion-de-datos-brasil-2026", area="Protección de datos", crumb="Costo de una filtración",
 title="Cuánto cuesta una filtración de datos en Brasil en 2026",
 h1="Una filtración de datos cuesta R$ 7,44 millones en Brasil. ¿Y en su empresa?",
 desc="IBM calcula en R$ 7,44 millones el costo promedio de una filtración de datos en Brasil. Vea qué entra en la cuenta, el plazo de aviso y cómo estimar el suyo.",
 curta="el promedio de 2026 en Brasil fue de R$ 7,44 millones por incidente, un 3,5% más que en 2025. La cifra viene de 42 organizaciones y no se aplica directamente a la empresa pequeña. Lo que sí sirve es la lista de gastos: dejar de vender, descubrir qué se filtró, avisar a las personas y responder reclamos.",
 corpo="""
R$ 7,44 millones es el costo promedio de una filtración de datos en Brasil en 2026, según el estudio anual de IBM. Subió un 3,5% sobre los R$ 7,19 millones del año anterior.

Si su empresa factura R$ 200.000 al mes, ese número parece de otro planeta. En parte lo es. También esconde información útil para cualquier tamaño.

GRAF|La salud paga la cuenta más alta|Costo promedio por filtración en Brasil, en millones de reales, 2026|IBM, Cost of a Data Breach, datos de Brasil
: Salud = 12.55 | R$ 12,55 M | *
: Tecnología = 8.96 | R$ 8,96 M
: Servicios = 8.63 | R$ 8,63 M
: Promedio de Brasil = 7.44 | R$ 7,44 M

FICHA
: Autor = IBM, informe anual sobre el costo de las filtraciones de datos
: Datos = 602 organizaciones en el mundo, 42 de ellas en Brasil
: Período = Incidentes de marzo de 2025 a febrero de 2026
: Límites = Muestra brasileña pequeña, de organizaciones con incidentes grandes; no representa a la empresa pequeña

## Qué encarece y qué abarata
El primer hallazgo es el sistema que nadie autorizó. Cuando el equipo usa programas y cuentas fuera del control de la empresa, el costo promedio sube R$ 720.300. Es la planilla de clientes en el correo personal o el archivo pegado en un sitio de inteligencia artificial.

El segundo juega a favor. Las organizaciones que usaban automatización e inteligencia artificial en seguridad pagaron cerca de un 30% menos. Lo descubrieron antes.

## La cuenta de la empresa pequeña
La empresa pequeña rara vez recibe una multa millonaria. Pierde días. Tome una clínica con R$ 200.000 de facturación mensual, 22 días hábiles y un sistema bloqueado durante cuatro:

| Gasto | Cómo estimarlo | En el ejemplo |
| Días parados | 4 días de facturación | R$ 36.364 |
| Técnico para recuperar | 40 horas a R$ 250 | R$ 10.000 |
| Avisos y atención a pacientes | 60 horas del equipo a R$ 40 | R$ 2.400 |
| Orientación jurídica y registro | Contratada con prisa | R$ 8.000 |
| Clientes que no vuelven | 2% de la facturación de un año | R$ 48.000 |
| Total | | R$ 104.764 |

Son supuestos nuestros, para que los cambie por los suyos. Casi la mitad de la pérdida llega después de la reparación, cuando el cliente elige otro lugar.

CTAM|¡Hola! Leí el artículo sobre el costo de una filtración y quiero revisar la protección de datos en Brasil.|¿Sabe quién de su empresa puede abrir la base completa de clientes en Brasil? Es la primera pregunta de nuestra revisión.

## El plazo es de tres días hábiles
Cuando el incidente puede causar riesgo o daño relevante a las personas, la empresa avisa a la autoridad brasileña de protección de datos (ANPD) y a los afectados en tres días hábiles. El plazo está en la Resolución 15/2024 de la ANPD y se duplica para agentes de pequeño porte.

Tres días pasan rápido cuando nadie sabe dónde están los datos. Defina de antemano quién puede avisar a la autoridad sin esperar la aprobación de la matriz.

## ¿La ley brasileña alcanza a una empresa del exterior?
Puede alcanzarla. La LGPD se aplica al tratamiento hecho en Brasil, a la oferta de bienes o servicios a personas que están en Brasil y a los datos recogidos allí. Una empresa sin oficina en el país puede estar incluida.

## Cinco medidas que caben en un mes
1. **Liste dónde están los datos** Sistema, planilla, WhatsApp, papel, contador, agencia de marketing.
2. **Quite accesos** Quien salió de la empresa y quien cambió de función. Es la medida más barata.
3. **Active la verificación en dos pasos** Empiece por el correo y el banco.
4. **Pruebe la copia de seguridad** Restaure un archivo y anote cuánto tardó.
5. **Escriba la regla de la inteligencia artificial** Qué herramientas puede usar el equipo y qué datos nunca entran en ellas.

Después evalúe un seguro. Revise la espera para la interrupción del negocio, el deducible, las condiciones de seguridad y si cubre pagos hechos a un proveedor falso.

## El contrato con quien guarda sus datos
El sistema de gestión, la agencia y la empresa de cobranza guardan la lista de sus clientes. La ley brasileña puede responsabilizar a quien decide sobre los datos y también a quien solo los trata. Pida en el contrato:

- aviso de incidente en 24 horas, para que le quede plazo;
- lista de quién más recibe los datos;
- devolución o eliminación al final;
- reparto de la responsabilidad y, si es posible, seguro.

En nuestra evaluación, ese contrato protege más que una política de privacidad de veinte páginas que nadie leyó.
""",
 pitch="Mapeamos los datos que su empresa guarda en Brasil, revisamos los contratos con proveedores y dejamos un plan de respuesta con nombres, teléfonos y plazos.",
 msg="¡Hola! Leí el artículo sobre el costo de una filtración y quiero organizar la protección de datos en Brasil.",
 chamada="¿Cuánto costarían cuatro días sin sistema en su operación en Brasil? Lo estimamos en la primera conversación, sin costo.",
 faq=[("¿Cuánto cuesta una filtración de datos en Brasil?", "El promedio fue de R$ 7,44 millones en 2026, según IBM, con 42 organizaciones brasileñas en la muestra. En empresas pequeñas pesan más los días parados y los clientes perdidos."),
      ("¿Toda empresa debe avisar a la ANPD?", "Sí, cuando el incidente puede traer riesgo o daño relevante a las personas. El plazo es de tres días hábiles, el doble para agentes de pequeño porte. El registro interno se hace siempre."),
      ("¿Respondemos si la filtración fue en un proveedor?", "Es posible. La ley alcanza a quien decide sobre el uso de los datos y a quien los trata en su nombre. El contrato define cómo se reparte la pérdida.")]),

dict(pt="vender-para-o-governo-faz-empresa-crescer-estudo", slug="vender-al-gobierno-brasil-crecimiento-empresa", area="Contratación pública", crumb="Vender al gobierno",
 title="¿Vender al gobierno hace crecer a la empresa?",
 h1="¿Vender al gobierno hace crecer a la empresa? Lo que muestran 42.000 empresas en Brasil",
 desc="Un estudio de subastas electrónicas en Brasil muestra que la empresa ganadora crece más y vuelve a ganar. Vea los números y cómo preparar la primera oferta.",
 curta="sí, según un estudio amplio de subastas electrónicas en Brasil. Ganar eleva el crecimiento del empleo 2,2 puntos porcentuales en el trimestre, y el efecto dura más de dos años. Quien gana también participa más después. El riesgo es la caja, porque el gobierno paga más tarde.",
 corpo="""
Muchas empresas creen que la licitación es para gigantes o para quien tiene contactos. Tres economistas comprobaron qué pasa con quien gana, con registros de subastas electrónicas federales de Brasil de 2004 a 2010.

Algunas terminan con una diferencia de centavos. La empresa del primer lugar y la del segundo eran, en la práctica, iguales. Lo que pasa después con cada una muestra el efecto del contrato.

GRAF|Ganar casi duplica el ritmo de contratación|Crecimiento del empleo en el trimestre|Ferraz, Finan y Szerman, NBER
: Ritmo promedio de las empresas = 2.4 | 2,4%
: Con una subasta ganada = 4.6 | 4,6% | *

La mejora no desaparece con el fin del contrato. Los autores todavía encontraron efecto nueve trimestres después.

FICHA
: Autores = Claudio Ferraz, Frederico Finan y Dimitri Szerman, National Bureau of Economic Research
: Datos = Cerca de 42.400 empresas en subastas electrónicas federales, de 2004 a 2010
: Método = Ganadores comparados con segundos lugares en disputas ajustadas
: Límites = Mide empleo, no utilidad; las reglas de compra cambiaron después, con la Ley 14.133/2021

## Quien gana vuelve
En los tres meses siguientes, la ganadora participa en cerca de un 40% más de subastas que la segunda. Un año después, la diferencia aún es del 20%. La primera victoria enseña a leer el pliego y deja los certificados en orden.

De los nuevos contratados, el 93% estaba desempleado, en la informalidad o fuera del mercado de trabajo. Casi todo el crecimiento trajo gente de afuera del empleo formal.

## El tamaño del mercado hoy
Las micro y pequeñas empresas vendieron cerca de R$ 60.000 millones al sector público en 2024. En 2025, según Sebrae, la agencia de apoyo a la pequeña empresa, fueron cerca de R$ 106.000 millones, un 77% más.

GRAF|Compras públicas a micro y pequeñas empresas en Brasil|Contratado en el año, en miles de millones de reales|Agência Sebrae
: 2024 = 60 | R$ 60 mil M
: 2025 = 106 | R$ 106 mil M | *

CTAM|¡Hola! Leí el artículo sobre vender al gobierno y quiero saber si nuestra empresa puede participar en Brasil.|¿Quiere saber qué compras públicas de Brasil coinciden con lo que usted vende? Envíenos su producto y lo buscamos.

## La cuenta que falta en el estudio
El trabajo mide empleo. El dueño quiere saber si queda dinero. Tome un contrato de R$ 50.000 al mes, con margen del 12%, pagado 45 días después de la factura.

| Concepto | Valor |
| Utilidad mensual prevista | R$ 6.000 |
| Capital parado, mes y medio de costos | R$ 66.000 |
| Costo de ese dinero al 2% mensual | R$ 1.320 |
| Utilidad que queda por mes | R$ 4.680 |

El contrato sigue siendo bueno. Pero una empresa sin R$ 66.000 disponibles entrega el primer mes y se traba en el segundo. Si tuviéramos que revisar una sola fila antes de la oferta, sería esa.

## ¿Puede participar una empresa extranjera?
La ley brasileña prevé licitaciones internacionales y, en general, admite empresas extranjeras. Cada pliego define los documentos, la moneda y si hace falta un representante en Brasil. Muchos proveedores optan por abrir una empresa, nombrar un distribuidor local o entrar en un consorcio. Lea primero la sección de habilitación, porque ella decide cuál de esos caminos es posible.

## Cómo preparar la primera oferta
1. **Elija una compra pequeña** Exige menos documentos y enseña el proceso.
2. **Lea primero el final del pliego** El plazo de entrega, la multa y la forma de pago están en los anexos.
3. **Fije el precio mínimo y deténgase ahí** En el calor de la disputa, unos centavos se vuelven doce meses de pérdida.
4. **Mantenga vigentes los certificados** La pequeña empresa tiene plazo extra para regularizar los fiscales y laborales, pero debe presentarlos aunque estén vencidos.
5. **Guarde prueba de todo** Entrega, orden de servicio, mensajes del fiscal del contrato. De eso dependen el reajuste y el cobro del atraso.

## El contrato que pierde valor en el segundo año
La ley brasileña ofrece dos remedios para el aumento de costos, y las empresas suelen confundirlos.

| | Reajuste | Reequilibrio |
| Para qué sirve | Reponer la inflación | Corregir un hecho imprevisto |
| Cuándo | Cada 12 meses, por el índice del contrato | En cualquier momento, tras el hecho |
| Qué presentar | Solicitud con el índice | Planilla de costos antes y después, facturas y prueba del hecho |

En el ejemplo, con costo de R$ 44.000 mensuales, un alza del 8% quita R$ 3.520 de una utilidad de R$ 6.000. Presente la solicitud en fecha. Prorrogar el contrato sin reservar el reajuste puede llevar al órgano a sostener que usted renunció.

## Cuándo desistir
Deje pasar la oportunidad si el pliego pide un certificado que solo tiene una empresa, si el precio estimado no cubre su costo o si el órgano suele pagar tarde. También se puede impugnar el pliego, hasta tres días hábiles antes de la apertura.

La CBS llega en marzo de 2027 y puede justificar una revisión del precio, siempre que la empresa la pida y muestre la cuenta.
""",
 pitch="Leemos el pliego, calculamos el precio mínimo y el capital necesario, preparamos los documentos y seguimos recursos, ejecución y reajustes.",
 msg="¡Hola! Leí el artículo sobre vender al gobierno en Brasil y quiero preparar nuestra empresa para licitaciones.",
 chamada="¿Encontró un pliego en Brasil y no está seguro de participar? Envíenos el enlace. La primera conversación es gratuita.",
 faq=[("¿Ganar una licitación hace crecer a la empresa?", "En el estudio de subastas federales de 2004 a 2010, el empleo de las ganadoras creció 2,2 puntos porcentuales más en el trimestre, con efecto por al menos nueve trimestres."),
      ("¿Una empresa extranjera puede licitar en Brasil?", "En general, sí. El pliego define los documentos y si hace falta un representante local. Revise la habilitación antes de calcular el precio."),
      ("¿Cuál es el mayor riesgo?", "La caja. La empresa paga proveedores y equipo antes de cobrar. Calcule el capital para al menos 45 días de operación.")]),

dict(pt="primeira-marca-registrada-bass-valor-da-marca", slug="primera-marca-registrada-bass-valor-de-marca", area="Marcas", crumb="Valor de la marca",
 title="La marca británica n.º 1 y el valor del registro",
 h1="La marca registrada en 1876 que sigue vigente y lo que enseña",
 desc="El triángulo rojo de la cerveza Bass es la marca n.º 1 del Reino Unido desde 1876. Datos europeos muestran cuánto vale registrar y cómo funciona Brasil.",
 curta="la marca n.º 1 del Reino Unido, de la cervecería Bass, se registró en 1876 y sigue vigente. En Europa, las pequeñas y medianas empresas con marca registrada tienen un 47% más de ingreso por empleado. Eso no prueba que el registro cause el ingreso. Muestra que la empresa que crece suele registrar.",
 corpo="""
El registro de marcas del Reino Unido abrió el 1 de enero de 1876. Cuenta la tradición que un empleado de Bass pasó la noche de Año Nuevo en la puerta de la oficina para ser el primero. La parte documentada es el resultado. El triángulo rojo de Bass es la marca número 1, y sigue vigente 150 años después.

FOTO|bass

En 1882, Édouard Manet pintó Un bar del Folies-Bergère. Sobre el mostrador, junto al champán, hay botellas con un triángulo rojo en la etiqueta. Quien conocía la cerveza la reconocía de lejos, sin leer el nombre.

## Cuánto vale una marca registrada
La Oficina Europea de Patentes y la Oficina de Propiedad Intelectual de la Unión Europea compararon 119.000 empresas. El estudio de 2025 cruza los registros de cada una con su ingreso por empleado.

GRAF|Quien tiene marca registrada ingresa más por persona|Ingreso anual por empleado, empresas de todos los tamaños, promedio de 2019 a 2022|EPO y EUIPO, 2025
: Con marca registrada = 181.56 | € 181.600 | *
: Sin ningún registro = 147.23 | € 147.200

FICHA
: Autores = Oficina Europea de Patentes (EPO) y EUIPO, informe de 2025
: Datos = 119.000 empresas europeas
: Resultado = Ingreso por empleado un 41% mayor en quien tiene algún registro; un 47% en pequeñas y medianas con marca
: Límites = Muestra asociación. Los autores no afirman que registrar cause mayor ingreso. El gráfico trae promedios simples; los porcentajes ya descuentan país, sector y tamaño

Aun así, solo el 9,2% de las pequeñas y medianas empresas europeas tenía marca registrada.

Nuestra lectura es modesta. Registrar no hace vender más. Una empresa que invierte en nombre, producto y cliente tiene más que perder, y por eso protege.

CTAM|¡Hola! Leí el artículo sobre marcas y quiero saber si nuestra marca se puede registrar en Brasil.|¿Su marca está libre en Brasil? Hacemos la búsqueda antes de la solicitud y le decimos cuál es el riesgo.

## El registro de su país no cubre Brasil
El derecho de marca es territorial. Un registro en España, México o Argentina no le da, por sí solo, la exclusividad del nombre en Brasil. El sistema brasileño favorece a quien presenta primero la solicitud en el INPI, con excepciones para las marcas de alto reconocimiento y para el uso anterior de buena fe.

Brasil forma parte del Protocolo de Madrid desde 2019, así que una solicitud internacional puede incluirlo. También es posible presentarla directamente en el INPI. El solicitante del exterior necesita un apoderado en Brasil con facultades para recibir notificaciones.

## La cuenta de llegar tarde
Una cadena abre dos tiendas en Brasil y descubre que el nombre es de otra empresa. Cambiarlo significa:

| Concepto | Estimación |
| Carteles de las dos tiendas | R$ 16.000 |
| Envases y uniformes | R$ 9.000 |
| Sitio web, dominio e identidad visual | R$ 8.000 |
| Publicidad para avisar a los clientes | R$ 12.000 |
| Total, sin contar ventas perdidas | R$ 45.000 |

Son valores supuestos por nosotros, para dar la dimensión. La disputa por el nombre puede costar más que el cambio.

## La marca registrada puede dar ingresos
Una vez registrada, la marca se puede vender, licenciar y dar en garantía. Si la licencia a cuatro tiendas que facturan R$ 60.000 al mes cada una, una regalía del 5% rinde R$ 12.000 mensuales, o R$ 144.000 al año. Si el paquete incluye método y capacitación, probablemente es una franquicia, y la ley brasileña exige entregar una circular de oferta antes de firmar.

## Lo que la historia de Bass enseña sobre la solicitud
- **Un nombre que describe el producto recibe poca protección.** Las palabras comunes del ramo no quedan reservadas a una sola empresa.
- **El símbolo ayuda.** Cuando el nombre es común, una figura registrada junto a él le da fuerza.
- **El uso cuenta.** En Brasil, una marca sin uso por cinco años puede perderse a pedido de un interesado. Guarde facturas, fotos y anuncios con fecha.
- **El registro vence.** Dura diez años y se renueva sin límite. Así llegó hasta hoy la número 1.

## Antes de presentar la solicitud en Brasil
1. **Busque en el INPI** El nombre exacto, la pronunciación parecida en portugués y la traducción.
2. **Defina la clase** La marca protege el ramo que usted indica.
3. **Elija al titular** Matriz, filial brasileña u holding. Eso influye en licencias, regalías y una futura venta.
4. **Siga las publicaciones** Quien pierde el plazo de respuesta ve archivada la solicitud.
""",
 pitch="Buscamos el nombre, definimos clase y titular, presentamos la solicitud en el INPI y seguimos cada publicación hasta el certificado, con informes en español.",
 msg="¡Hola! Leí el artículo sobre la primera marca registrada y quiero registrar nuestra marca en Brasil.",
 chamada="¿Su marca todavía no está registrada en Brasil? Envíenos el nombre y el ramo. La primera conversación es gratuita.",
 faq=[("¿Cuál fue la primera marca registrada del Reino Unido?", "El triángulo rojo de la cervecería Bass, registrado el 1 de enero de 1876. El registro sigue vigente."),
      ("¿Un registro extranjero protege la marca en Brasil?", "Como regla, no. Hace falta una solicitud en Brasil o una solicitud internacional por el Protocolo de Madrid que incluya el país."),
      ("¿Cuánto dura el registro en Brasil?", "Diez años desde la concesión, renovables por períodos iguales.")]),

dict(pt="controle-de-aluguel-sao-francisco-efeitos", slug="control-de-alquileres-san-francisco-efectos", area="Inmobiliario", crumb="Control de alquileres",
 title="Control de alquileres: lo que mostró San Francisco",
 h1="Control de alquileres en San Francisco: quién ganó y quién pagó la cuenta",
 desc="Una ley de 1994 protegió a inquilinos en San Francisco y redujo un 15% la oferta de esos inmuebles. Vea el estudio y cómo funcionan los alquileres en Brasil.",
 curta="la ley protegió a quien ya vivía en el edificio, que ganó estabilidad. Los dueños reaccionaron vendiendo o reformando, la oferta de esos alquileres cayó un 15% y el precio en la ciudad subió un 5,1%. En Brasil el alquiler inicial es libre, y las dos partes dependen del contrato.",
 corpo="""
En 1994, los votantes de San Francisco ampliaron el control de alquileres a los edificios pequeños, de hasta cuatro unidades. Había una fecha de corte. La regla valía para los construidos hasta 1979. El vecino, construido en 1980, quedó afuera.

FOTO|sao-francisco

Para un economista eso es un regalo. Viviendas casi iguales, en la misma calle, con reglas diferentes. Rebecca Diamond, Tim McQuade y Franklin Qian, de Stanford, siguieron a los dos grupos durante años.

GRAF|Qué cambió con la ley|Efecto medido en los edificios alcanzados y en la ciudad|Diamond, McQuade y Qian
: Inquilinos con más probabilidad de quedarse = 20 | 20% | *
: Caída en la oferta de esos alquileres = 15 | 15%
: Alza del alquiler en la ciudad = 5.1 | 5,1%

FICHA
: Autores = Rebecca Diamond, Tim McQuade y Franklin Qian, Universidad de Stanford
: Método = Edificios pequeños construidos hasta 1979 comparados con los construidos justo después
: Dónde = San Francisco, Estados Unidos, con el cambio de 1994
: Límites = Ciudad con poco terreno e ingresos altos; el efecto puede ser menor en otros lugares

## La ley funcionó para quien ya estaba dentro
El inquilino protegido tenía cerca de un 20% más de probabilidad de seguir en la misma dirección. Para una familia con hijos en la escuela del barrio, o para una persona mayor, eso tiene un valor que la estadística capta mal. Los autores calculan ese beneficio en unos US$ 2.900 millones.

La cuenta apareció en otro lado. Parte de los dueños convirtió el edificio en condominio, vendió a quien iba a vivir allí o reconstruyó, porque el edificio nuevo escapaba de la regla. Con menos inmuebles, el alquiler de toda la ciudad subió un 5,1%. El costo para los inquilinos que llegaron después quedó cerca de la ganancia de los primeros, también unos US$ 2.900 millones.

Por eso el estudio nos parece honesto. No dice que proteger al inquilino esté mal. Dice quién pagó, y fue quien todavía buscaba casa.

CTAM|¡Hola! Leí el artículo sobre control de alquileres y quiero revisar un contrato en Brasil.|¿Tiene un inmueble en alquiler en Brasil, o alquila uno? Revisamos el contrato antes de la próxima renovación.

## Cómo funciona en Brasil
La Ley del Inquilinato deja libre el alquiler inicial y permite un reajuste anual por índice. La protección viene por otros caminos:

| Situación | Lo que prevé la ley |
| Alquiler alejado del mercado | Después de tres años, cualquiera de las partes puede pedir la revisión judicial |
| Vivienda con contrato de 30 meses o más | El dueño puede pedir el inmueble al final, sin dar motivo |
| Vivienda con contrato menor | La devolución se limita a los casos legales hasta completar cinco años |
| Local con contratos escritos que suman cinco años | El inquilino puede exigir la renovación tras tres años en el mismo ramo |
| Contrato registrado con cláusula de vigencia | Quien compra el inmueble debe respetar el plazo |

Mire la segunda y la tercera fila. El contrato de vivienda de 12 meses, que tanta gente firma por costumbre, ata al dueño por mucho más tiempo que el de 30.

## Si usted alquila un local
Una tienda paga R$ 8.000 de alquiler y gastó R$ 180.000 en la obra. Los contratos suman más de cinco años, así que el derecho a renovar existe. Pero la acción debe presentarse entre un año y seis meses antes del fin del contrato. Quien busca ayuda cinco meses antes ya perdió el plazo, y las mejoras quedan con el dueño. Las cadenas extranjeras pierden esa fecha cuando la matriz controla solo el día de vencimiento.

## Si usted es el dueño
Un alquiler un 25% por debajo del mercado, en un contrato de R$ 6.000, cuesta R$ 2.000 al mes, o R$ 24.000 en un año. Una propuesta con tres inmuebles comparables suele resolver antes de la demanda.

El dueño que vive en el exterior también debe prever un representante en Brasil, la retención de impuesto sobre el alquiler y un poder que incluya renovaciones y notificaciones.

### Cuando alguien sale antes
El inquilino puede devolver el inmueble antes del plazo pagando la multa en proporción al tiempo que falta. En un contrato de 30 meses con multa de tres alquileres, quien sale en el mes 12 paga tres por 18 dividido entre 30, o 1,8 alquileres. Con R$ 3.000 al mes, la multa baja de R$ 9.000 a R$ 5.400. Durante el plazo, el dueño en general no puede pedir el inmueble, salvo acuerdo, incumplimiento o falta de pago.

## Qué revisar antes de marzo de 2027
1. **Fechas** Fin del contrato, ventana para renovar y aniversario del reajuste.
2. **Registro** Un contrato comercial de valor alto merece quedar inscrito en la matrícula del inmueble.
3. **Garantía** Una sola modalidad por contrato. Exigir fiador y depósito a la vez está prohibido.
4. **Impuesto** La CBS comienza el 1 de marzo de 2027, y quien tiene varios inmuebles puede empezar a pagarla sobre el alquiler. Defina en el contrato quién absorbe qué. Vea nuestra página sobre la [reforma tributaria de Brasil](/es/consultoria-reforma-tributaria-brasil/).
""",
 pitch="Revisamos contratos de alquiler de dueños, inmobiliarias y comercios en Brasil, controlamos los plazos de renovación y calculamos el efecto de la reforma tributaria.",
 msg="¡Hola! Leí el artículo sobre control de alquileres y quiero hablar de un contrato en Brasil.",
 chamada="¿Está por vencer un contrato de alquiler en Brasil? Envíenos la fecha de inicio y el plazo. La primera conversación es gratuita.",
 faq=[("¿Existe control de alquileres en Brasil?", "Hoy no. La Ley del Inquilinato deja libre el valor inicial, permite el reajuste anual por índice y prevé la revisión judicial después de tres años."),
      ("¿Qué es la acción renovatoria?", "La demanda con la que el inquilino comercial exige la renovación. Pide contratos escritos que sumen cinco años y tres años en el mismo ramo, y se presenta entre un año y seis meses antes del fin."),
      ("¿El control de alquileres siempre sube los precios?", "El estudio vale para San Francisco. El efecto depende de cuánto terreno hay para construir y de cómo se escribe la regla.")]),

dict(pt="lei-de-falencias-justica-lenta-custo-do-credito", slug="ley-de-quiebras-justicia-lenta-costo-del-credito", area="Crédito", crumb="Justicia y crédito",
 title="¿La justicia lenta encarece el crédito? El caso Brasil",
 h1="La misma ley, dos ciudades: cómo la justicia lenta reduce el crédito en Brasil",
 desc="Un estudio con 13.000 industrias muestra que la ley de quiebras de 2005 aumentó crédito e inversión donde los juzgados funcionaban. Vea qué hacer.",
 curta="sí. Después de la ley de quiebras de 2005, las industrias de distritos judiciales menos congestionados obtuvieron más crédito con garantía e invirtieron más que las de distritos lentos. La ley era la misma. Para su empresa, la lección es trabajar con garantías que no dependan de la velocidad del juez.",
 corpo="""
En 2005 Brasil cambió su ley de quiebras. La recuperación judicial reemplazó al concordato, y los acreedores con garantía subieron en la fila. La expectativa era sencilla. Un banco que recupera más presta más.

La ley nueva valía en todo el país. Los jueces que la aplicarían no trabajaban al mismo ritmo, porque algunos juzgados tenían muchos más procesos por juez. Jacopo Ponticelli y Leonardo Alencar vieron ahí la ocasión de medir cuánto pesa la justicia en la economía.

GRAF|Cuánto recuperaba el acreedor con garantía|Centavos recibidos por cada dólar prestado, en quiebras en Brasil|Ponticelli y Alencar, Quarterly Journal of Economics, 2016
: Antes de la ley, como máximo = 0.4 | 0,4 centavos
: Después de la ley = 12.1 | 12,1 centavos | *

El salto es enorme y el número final sigue siendo bajo.

FICHA
: Autores = Jacopo Ponticelli y Leonardo Alencar, Quarterly Journal of Economics, 2016
: Datos = 13.129 industrias brasileñas, de 2003 a 2008
: Método = Distritos más y menos congestionados, antes y después de la ley
: Límites = Solo industrias, en un período de crecimiento de la economía; la ley fue reformada en 2020

## Donde el juzgado avanzaba, llegó el dinero
Los autores compararon industrias parecidas en distritos diferentes. Donde la congestión era un 28,3% menor, la reforma rindió más:

GRAF|El efecto de la misma ley en distritos menos congestionados|Aumento adicional después de 2005|Ponticelli y Alencar
: Préstamos con garantía = 5 | 5%
: Producción = 2.3 | 2,3%

La inversión también creció, 0,46 puntos porcentuales adicionales. Una buena ley en un juzgado saturado rinde poco.

CTAM|¡Hola! Leí el artículo sobre crédito y justicia y quiero revisar un préstamo o una garantía en Brasil.|¿Va a prestar, pedir un préstamo o vender a crédito a una empresa brasileña? Revisamos el contrato y la garantía antes de la firma.

## Qué calcula quien presta
El comité de crédito hace dos cuentas, la probabilidad de que usted no pague y cuánto queda si eso ocurre. La segunda depende de la garantía y del tiempo para alcanzarla.

Eso explica por qué la alienação fiduciária se volvió tan común en Brasil. El bien queda a nombre del acreedor hasta que se paga la deuda, y la recuperación es más corta. Como regla, también queda fuera de la recuperación judicial.

| Garantía | Para el acreedor | Para el deudor |
| Aval personal del socio | Alcanza el patrimonio personal | Mezcla la casa con la empresa |
| Alienação fiduciária de vehículo o máquina | Recuperación más rápida | Tasa menor, con riesgo de perder un bien que produce |
| Cobros de tarjeta o facturas | Cobra en el origen | Preserva los bienes, reduce la caja del día |
| Hipoteca | Depende más de la justicia | Suele tener peor tasa |

### Cuánto vale una garantía mejor
En un préstamo de R$ 300.000 a 36 meses, la cuota al 2,2% mensual ronda los R$ 12.150. Al 1,7%, baja a unos R$ 11.200. Son cerca de R$ 950 al mes, o R$ 34.000 al final. Compare el ahorro con lo que perdería si le quitaran el bien.

## Cuatro cláusulas para leer antes de firmar
- **Vencimiento cruzado.** Un atraso en un contrato permite al banco cobrar todos los demás. Pida un valor mínimo y aviso previo.
- **Garantía mayor que la deuda.** Un inmueble de R$ 900.000 para un préstamo de R$ 300.000 le impide usarlo en otra operación. Negocie la liberación parcial a medida que baja el saldo.
- **Bloqueo de cobros.** Si toda la venta con tarjeta pasa por el banco que prestó, la caja del día depende de él. Limite el bloqueo al valor de la cuota.
- **Aval sin plazo.** El socio que sale de la empresa sigue como garante hasta que lo reemplacen. Lleve el tema a la negociación de salida.

## Si usted vende a crédito a empresas brasileñas
Póngase en el lugar del banco. Con una factura abierta usted es acreedor sin garantía, casi al final de la fila. En montos altos, pida alienação fiduciária, cuentas por cobrar, seguro de crédito o un anticipo, y elija documentos que permitan la ejecución directa en Brasil.

## Si la deuda ya aprieta
Un acreedor que espera recuperar poco y tarde acepta negociar temprano. El mejor momento para proponer un acuerdo es antes de la primera cuota atrasada, con los números en la mano.

1. **Liste las deudas** Saldo, tasa, garantía y vencimiento.
2. **Muestre la caja** Una proyección de 13 semanas convence más que una promesa.
3. **Proponga un plazo de gracia con contrapartida** Más garantía o una entrada a cambio de tiempo.
4. **Compare el total** Una cuota menor por más tiempo puede duplicar la deuda.
5. **Conozca el límite** La recuperación judicial ayuda cuando la operación gana dinero y el problema es la deuda. Cuando la operación pierde, solo posterga el final.

Creemos que la garantía merece tanto tiempo de negociación como la tasa. La tasa pesa mientras la empresa paga. La garantía pesa el día en que no puede.
""",
 pitch="Revisamos deudas, garantías y caja, comparamos el costo total y conducimos la negociación con bancos, proveedores y clientes en Brasil, con propuesta por escrito.",
 msg="¡Hola! Leí el artículo sobre crédito y justicia y quiero hablar de una deuda o una garantía en Brasil.",
 chamada="¿Va a firmar un préstamo, una garantía o una renegociación en Brasil? Envíenos antes el contrato. La primera conversación es gratuita.",
 faq=[("¿Por qué el crédito es caro en Brasil?", "Hay varios motivos, y uno es la dificultad para recuperar el dinero. En el estudio, el acreedor con garantía recibía como máximo 0,4 centavos por dólar antes de 2005 y 12,1 centavos después."),
      ("¿La alienação fiduciária entra en la recuperación judicial?", "Como regla, no. El acreedor queda fuera del plan, aunque la recuperación de bienes esenciales puede suspenderse por un período."),
      ("¿Un acreedor extranjero puede tener garantías sobre bienes en Brasil?", "Sí, en muchos casos, con reglas que varían según el bien. La tierra rural tiene restricciones propias. Verifique el registro antes de confiar en la garantía.")]),

dict(pt="assumir-o-erro-reduz-processos-estudo-michigan", slug="admitir-el-error-reduce-demandas-michigan", area="Responsabilidad civil", crumb="Admitir el error",
 title="¿Admitir el error reduce las demandas?",
 h1="¿Admitir el error ante el cliente reduce las demandas? El caso Michigan",
 desc="Un hospital universitario pasó a contar sus fallas y a ofrecer acuerdo. Las demandas bajaron de 2,13 a 0,75 por 100.000 atenciones. Vea cuándo funciona.",
 curta="en Michigan, admitir la falla, explicarla y ofrecer un acuerdo vino acompañado de una caída del 65% en la tasa de demandas. Funcionó el conjunto. Solo pedir disculpas, sin investigar ni reparar, no tuvo el mismo efecto en otro estudio. Investigue en pocos días, diga hechos y ponga el acuerdo por escrito.",
 corpo="""
El consejo más antiguo de la defensa jurídica es no admitir nada. Un hospital universitario de Estados Unidos hizo lo contrario y publicó los números.

La Universidad de Michigan armó un programa de tres pasos. Cuando algo salía mal, el equipo investigaba de inmediato, contaba al paciente lo ocurrido y, si el error era del hospital, ofrecía una compensación sin esperar la demanda. Si concluía que la atención había sido correcta, explicaba el motivo y se defendía hasta el final.

GRAF|Demandas por cada 100.000 atenciones|Tasa mensual, antes y después del programa|Universidad de Michigan, Annals of Internal Medicine, 2010
: Antes = 2.13 | 2,13
: Después = 0.75 | 0,75 | *

Los reclamos formales también bajaron, de 7,03 a 4,52 por 100.000. El tiempo hasta la solución pasó de 1,36 a 0,95 años. El costo total de responsabilidad cayó al 41% de lo que era.

FICHA
: Autores = Investigadores vinculados al sistema de salud de la Universidad de Michigan
: Publicación = Annals of Internal Medicine, agosto de 2010
: Resultado = Menos reclamos y demandas, solución más rápida y costo menor
: Límites = Comparación de antes y después, sin grupo de control. Las demandas también bajaban en Michigan al final del período, y el hospital tiene seguro propio

## Pedir disculpas, solo, no alcanzó
Otro grupo, con autores de la Universidad de Vanderbilt, estudió los estados norteamericanos que aprobaron leyes para proteger al médico que se disculpa. Se esperaban menos demandas. No ocurrió. Entre médicos que no eran cirujanos, el riesgo de demanda incluso aumentó.

Una explicación posible es que la disculpa le cuenta al paciente un error que desconocía. Sin investigación ni oferta de reparación, se queda con el problema y con la prueba. Admitir funciona cuando viene con la solución.

CTAM|¡Hola! Leí el artículo sobre admitir el error y tenemos un reclamo de un cliente en Brasil.|¿Llegó esta semana un reclamo serio desde Brasil? Contáctenos antes de responder al cliente.

## La cuenta del orgullo
Una tienda de muebles entrega un armario con defecto. El cliente pide R$ 4.000. La empresa lo considera excesivo y deja que vaya a la justicia.

| | Acuerdo en 15 días | Juicio |
| Pago al cliente | R$ 4.000 | R$ 4.000 más R$ 3.000 de daño moral |
| Horas del equipo y del dueño | 4 horas | 30 horas |
| Costo de esas horas, a R$ 80 | R$ 320 | R$ 2.400 |
| Defensa y gastos | R$ 0 | R$ 2.500 |
| Total | R$ 4.320 | R$ 11.900 |

El ejemplo es nuestro, con derrota probable en la justicia. Si el reclamo no tiene fundamento, la cuenta cambia y la empresa debe defenderse. Michigan también se defendía.

## Cómo hacerlo con seguridad en Brasil
Una confesión escrita puede servir de prueba. Eso no lo obliga a callar. Lo obliga a seguir un orden.

1. **Responda el mismo día** Diga que recibió el mensaje, quién se ocupa y cuándo vuelve. Sin opinar sobre la culpa.
2. **Investigue en cinco días** Fotos, factura, mensajes, quién atendió.
3. **Avise a la aseguradora** Antes de cualquier oferta. Un acuerdo sin consulta puede costarle la cobertura.
4. **Cuente los hechos** "La pieza se montó con el tornillo equivocado" es un hecho. Deje la palabra culpa para el documento jurídico.
5. **Ofrezca una reparación con fecha** Según el Código del Consumidor brasileño, si el defecto no se resuelve en 30 días, la elección entre cambio, devolución y descuento es del consumidor.
6. **Firme el acuerdo** Valor, plazo y liberación sobre el tema tratado, en portugués.

### Una primera respuesta que puede adaptar
"Recibimos su mensaje sobre el armario entregado el 12 de diciembre. Lamentamos el inconveniente. Carla, de atención al cliente, va a verificar lo ocurrido y le llamará hasta el jueves a las 17 h. Si puede, envíe dos fotos de la pieza dañada y conserve el embalaje."

Muestra que alguien leyó, da un nombre, fija un plazo y pide la prueba. No dice de quién fue la falla ni promete un valor. Si prometió el jueves a las 17, llame a las 16, aunque sea para decir que todavía falta un dato.

## El volumen cambia el enfoque
Una empresa extranjera con cientos de reclamos pequeños en Brasil no puede tratar cada uno como si fuera nuevo. Clasifíquelos por causa, acuerde los que perdería y defienda los demás con un expediente de pruebas estándar. La causa que se repite es la que hay que corregir.

## Cuándo no admitir
Cuando aún no se conoce la causa, cuando hay una persona con lesiones graves o cuando la responsabilidad puede ser de un proveedor, hable poco e investigue más. Asista a la persona, registre todo y pida orientación antes de firmar.
""",
 pitch="Preparamos la guía de respuesta a reclamos, conducimos acuerdos en portugués y defendemos a la empresa cuando el reclamo no tiene fundamento. También revisamos contratos y pólizas.",
 msg="¡Hola! Leí el artículo sobre admitir el error y quiero organizar la respuesta a reclamos en Brasil.",
 chamada="¿Tiene un reclamo abierto en Brasil? Cuéntenos el caso antes de responder. La primera conversación es gratuita.",
 faq=[("¿Pedir disculpas puede usarse contra la empresa en Brasil?", "Sí, si el texto admite culpa. Informe hechos, muestre atención a la persona y deje valor, responsabilidad y liberación para el acuerdo escrito."),
      ("¿El programa de Michigan prueba que admitir el error reduce las demandas?", "Por sí solo, no. Compara antes y después, y las demandas ya bajaban en el estado. El resultado es coherente con la idea, con esa salvedad."),
      ("¿Se puede acordar sin avisar a la aseguradora?", "Es arriesgado. Muchas pólizas exigen aviso y consentimiento previo, y acordar sin consulta puede comprometer el reembolso.")]),

dict(pt="origem-da-sociedade-limitada-ltda-no-brasil", slug="origen-sociedad-limitada-ltda-brasil", area="Societario", crumb="Origen de la Ltda",
 title="Por qué las empresas de Brasil son Ltda: 1919",
 h1="Por qué casi toda empresa en Brasil es Ltda: la historia de un decreto",
 desc="La sociedad limitada llegó a Brasil en 1919 con un decreto corto. Vea de dónde vino, qué protege y cuándo el socio todavía paga con su patrimonio.",
 curta="la sociedad limitada nació en Alemania en 1892 y llegó a Brasil el 10 de enero de 1919, con el Decreto 3.708. Separa el patrimonio de los socios del de la empresa. La protección sigue vigente, pero termina cuando se mezclan las cuentas, cuando el capital prometido no se aportó o cuando el socio firma un aval personal.",
 corpo="""
Antes de 1919, quien abría una empresa pequeña con un socio en Brasil tenía dos malas opciones. Responder con todo su patrimonio por las deudas, o crear una sociedad anónima, cara y pensada para grandes emprendimientos.

Alemania ya tenía la solución. El 20 de abril de 1892 creó la GmbH, una sociedad menor en la que cada socio arriesga solo lo que se comprometió a aportar. Portugal adoptó el modelo en 1901.

FOTO|delfim-moreira

## Un decreto corto, firmado por un presidente interino
En Brasil, el jurista Inglês de Souza incluyó la idea en un proyecto de Código Comercial en 1912. El proyecto se estancó. En 1918, el diputado Joaquim Luis Osório separó la parte que importaba y presentó el Proyecto 287.

Fue rápido. El 10 de enero de 1919 salió el Decreto 3.708, firmado por Delfim Moreira, el vicepresidente, que ejercía el cargo porque el presidente electo, Rodrigues Alves, estaba enfermo. El texto tenía pocos artículos y dejaba casi todo al contrato entre los socios.

| Año | Qué pasó |
| 1892 | Alemania crea la GmbH |
| 1901 | Portugal adopta la sociedad por cuotas |
| 1912 | Inglês de Souza propone el modelo en Brasil |
| 1918 | Joaquim Luis Osório presenta el Proyecto 287 |
| 1919 | El Decreto 3.708 crea la limitada brasileña |
| 2002 | El nuevo Código Civil reemplaza el decreto |
| 2019 | La ley pasa a permitir la limitada de un solo socio |

FICHA
: Fuentes = Texto del Decreto 3.708/1919 y artículo académico en Quaestio Iuris, revista de la Universidad del Estado de Río de Janeiro
: Qué muestran = El origen extranjero del modelo y la aprobación rápida de un texto corto
: Límites = Historia legislativa; no mide cuánto aportó la limitada a la economía

## Cuatro letras que valían dinero
Una exigencia explica por qué todavía se escribe Ltda en el cartel. El nombre debía llevar la palabra limitada. Si faltaba, los socios que administraban respondían sin límite. Quien vendía a crédito tenía derecho a saber con quién trataba. La regla sigue en el Código Civil, así que revise contratos, propuestas y la firma de sus correos.

CTAM|¡Hola! Leí el artículo sobre la Ltda y quiero revisar o abrir una empresa en Brasil.|¿Va a abrir una empresa en Brasil o a entrar en una? Revisamos el contrato social antes de la firma.

## Dónde termina la protección
Cada socio responde por el valor de sus cuotas, y todos responden juntos por el capital que falta aportar. Las excepciones son más frecuentes de lo que parece.

- **Aval personal.** El banco lo pide, el socio firma y la Ltda deja de proteger en esa deuda. Es la excepción más común.
- **Capital prometido y no aportado.** Si el contrato dice R$ 100.000 y entraron R$ 20.000, faltan R$ 80.000. Se los pueden cobrar a cualquier socio.
- **Cuentas mezcladas.** El artículo 50 del Código Civil permite alcanzar los bienes de los socios por desvío de finalidad o confusión patrimonial.
- **Deudas laborales, tributarias y de consumo.** Tienen reglas propias, en general más duras con el socio que administra.

### Un ejemplo
Dos socios abren una distribuidora con capital de R$ 100.000, mitad cada uno. Ana aportó sus R$ 50.000. Bruno aportó R$ 10.000 y prometió el resto. La empresa cierra con R$ 90.000 de deuda con proveedores y sin bienes. Los acreedores pueden cobrar los R$ 40.000 que faltan a cualquiera de los dos, incluida Ana, que cumplió. Después ella tendrá que reclamárselos a Bruno.

## Qué tipo conviene al inversionista extranjero
| | Ltda con socios | Ltda unipersonal | Sociedad anónima cerrada |
| Quién la usa | La mayoría de las empresas | Quien quiere control total | Quien va a recibir inversionistas |
| Mantenimiento | Bajo | Bajo | Mayor, con libros y asambleas |
| Entrada de inversionista | Exige cambiar el contrato social | Deja de ser unipersonal | Más simple, con emisión de acciones |
| Conflicto | Depende de lo que diga el contrato | No aplica | Reglas más detalladas en la ley |

El socio residente en el exterior necesita un número de contribuyente brasileño y un apoderado en Brasil con facultades para recibir citaciones. El capital extranjero también tiene deberes de información ante el Banco Central.

## Lo que el contrato no dice
Los autores del decreto confiaban en el contrato entre los socios. Hoy ese es el punto débil. La mayoría usa el modelo de la junta comercial, que no dice cómo se resuelve un empate, cómo sale un socio ni cuánto vale su parte. En nuestra opinión, la cláusula de salida es la más importante de una Ltda, y la que más falta.

## Cinco preguntas para una revisión
1. **¿Se aportó todo el capital?** Guarde los comprobantes de depósito.
2. **¿Quién firma qué?** Por encima de un valor, dos firmas.
3. **¿Qué pasa en un empate?** Con 50/50, escriba quién decide o cómo uno le compra al otro.
4. **¿Y si un socio muere?** Los herederos entran o reciben dinero.
5. **¿Qué avales están activos?** Haga la lista. El socio que sale suele olvidar pedir la liberación.
""",
 pitch="Revisamos contrato social, capital, avales y reglas de salida, y redactamos el acuerdo de socios que el modelo estándar dejó afuera.",
 msg="¡Hola! Leí el artículo sobre el origen de la Ltda y quiero hablar de una empresa en Brasil.",
 chamada="¿Quiere saber si su Ltda en Brasil realmente limita la responsabilidad? Envíenos el contrato social. La primera conversación es gratuita.",
 faq=[("¿Qué significa Ltda?", "Es la abreviatura de limitada. Indica que la responsabilidad de los socios se limita, como regla, al valor de sus cuotas, y que todos responden por el capital no aportado."),
      ("¿Cuándo surgió la sociedad limitada en Brasil?", "El 10 de enero de 1919, con el Decreto 3.708. Desde 2003 el tema está en el Código Civil, artículos 1.052 a 1.087."),
      ("¿Un extranjero puede tener el 100% de una Ltda?", "En la mayoría de los sectores, sí, y desde 2019 basta un solo socio. Algunas actividades tienen restricciones; verifique la suya antes del registro.")]),

dict(pt="trabalho-hibrido-estudo-1612-funcionarios", slug="trabajo-hibrido-estudio-1612-empleados", area="Laboral", crumb="Trabajo híbrido",
 title="¿El trabajo híbrido funciona? Prueba con 1.612 personas",
 h1="¿El trabajo híbrido funciona? Lo que mostró la prueba con 1.612 empleados",
 desc="Dos días por semana en casa redujeron un tercio las salidas, sin efecto en el desempeño. Vea el estudio de Nature y qué exige la ley laboral de Brasil.",
 curta="en la prueba de Trip.com, publicada en Nature, dos días por semana en casa redujeron las salidas en un tercio, del 7,20% al 4,80%, sin perjudicar evaluaciones ni ascensos. En Brasil el arreglo debe constar en el contrato de trabajo y, en la mayoría de los casos, usted todavía debe controlar la jornada.",
 corpo="""
En 2021, la agencia de viajes china Trip.com tenía una duda que comparten muchas empresas. ¿Dejar que el equipo trabaje en casa parte de la semana perjudica el resultado?

En lugar de discutir, sorteó. De los 1.612 empleados de la prueba, los nacidos en día impar pudieron trabajar en casa los miércoles y viernes. Los nacidos en día par siguieron en la oficina todos los días. Duró seis meses, y las evaluaciones se siguieron por hasta dos años.

GRAF|Un tercio menos de salidas|Porcentaje de empleados que dejó la empresa en seis meses|Bloom, Han y Liang, Nature, 2024
: Presencial = 7.2 | 7,20%
: Híbrido = 4.8 | 4,80% | *

En evaluación de desempeño y ascensos no apareció diferencia. La satisfacción subió de 7,84 a 8,19, en una escala de hasta 10.

FICHA
: Autores = Nicholas Bloom, Ruobing Han y James Liang, Nature, 2024
: Método = Sorteo por fecha de nacimiento, 1.612 empleados, seis meses
: Resultado = Un tercio menos de salidas y desempeño igual
: Límites = Una empresa de tecnología y viajes de China, con empleados de formación superior. Uno de los autores es cofundador de Trip.com

## Quién ganó más
Entre las mujeres, las salidas bajaron del 9,19% al 4,18%. El efecto también fue mayor en quien no era jefe y en quien vivía lejos. Entre gerentes no hubo cambio.

GRAF|Entre las mujeres, las salidas cayeron más de la mitad|Porcentaje que dejó la empresa en seis meses|Bloom, Han y Liang
: Mujeres, presencial = 9.19 | 9,19%
: Mujeres, híbrido = 4.18 | 4,18% | *

Los jefes también cambiaron de opinión. Antes de la prueba esperaban perder un 2,6% de productividad. Al final, estimaron ganar un 1,0%.

CTAM|¡Hola! Leí el artículo sobre trabajo híbrido y quiero definir reglas para nuestro equipo en Brasil.|¿Su equipo en Brasil ya trabaja en casa sin nada firmado? Lo regularizamos con anexo al contrato y política interna.

## Cuánto vale conservar a una persona
Una empresa tiene 40 empleados y pierde 8 al año. Cambiar a cada uno cuesta liquidación, selección y tres meses hasta que la persona rinde. A R$ 9.000 por salida, son R$ 72.000 al año. Con un tercio menos, ahorraría unos R$ 24.000. Cambie los números por los suyos y descuente la ayuda para internet y equipos.

La prueba vale para trabajo de computadora. En Brasil, el 7,9% de los ocupados trabajaba en casa en 2025, según el IBGE, el instituto de estadística. Es una parte pequeña, concentrada en servicios.

## Lo que exige la ley brasileña
La ley laboral (CLT) trata el híbrido como teletrabajo, aunque la persona vaya a la oficina algunos días.

| Punto | Regla |
| Contrato | El teletrabajo debe constar en el contrato individual o en un anexo |
| Pasar a casa | Por mutuo acuerdo, con anexo |
| Volver a la oficina | La empresa puede determinarlo, con transición mínima de 15 días |
| Equipos y gastos | El contrato dice quién los provee y qué se reembolsa |
| Jornada | Solo quien cobra por producción o tarea queda fuera del control de horario |
| Salud | La empresa orienta por escrito y el empleado firma |

La fila de la jornada es la que más juicios genera. Muchos creen que el teletrabajo elimina el control de horario. Lo elimina solo cuando el pago es por producción o tarea. Quien fue contratado por hora debe ser registrado, y un mensaje a las diez de la noche puede volverse hora extra.

### La hora que nadie anotó
Una analista gana R$ 4.200 al mes. Con el divisor 210, vigente desde el 16 de diciembre de 2026, la hora vale R$ 20, y la hora extra, con el mínimo del 50%, R$ 30. Responder mensajes 30 minutos después del horario, en 22 días, suma 11 horas y R$ 330 al mes. En cinco años, R$ 19.800, sin contar el efecto en vacaciones, aguinaldo y FGTS. Con ocho personas en la misma rutina, más de R$ 158.000.

Una matriz con otro huso horario empeora el problema. Fije una hora límite para mensajes, en horario de Brasil, y use el registro por celular.

## Una prueba de 90 días en su empresa
1. **Elija las funciones** Las que tienen entrega medible. Empiece con un grupo pequeño.
2. **Fije los días** Dos en casa, los mismos para el equipo.
3. **Firme el anexo** Días, horario, equipos, confidencialidad y regla de retorno.
4. **Mida** Entregas en plazo, faltas y renuncias. Registre los 90 días anteriores para comparar.
5. **Decida en una fecha fija** Mantener, ajustar o terminar. Diga desde el inicio que es una prueba.

El trabajo en casa también debe entrar en la evaluación de riesgos de la norma NR-1, que ahora incluye los psicosociales. Si contrata en Brasil sin empresa local, defina primero quién es el empleador y quién firma.
""",
 pitch="Preparamos el anexo, la política de trabajo híbrido, el control de jornada y el documento de salud, y orientamos a sus jefes antes de empezar.",
 msg="¡Hola! Leí el artículo sobre trabajo híbrido y quiero implementarlo con seguridad en Brasil.",
 chamada="¿Quiere probar el trabajo híbrido en Brasil sin crear un pasivo laboral? La primera conversación es gratuita.",
 faq=[("¿El trabajo híbrido reduce la productividad?", "En la prueba de Trip.com, no. Evaluaciones y ascensos fueron iguales en los dos grupos, con un tercio menos de salidas en el híbrido."),
      ("¿Quien trabaja en casa en Brasil debe registrar su horario?", "Sí, si el contrato es por jornada. La ley dispensa solo el teletrabajo por producción o tarea."),
      ("¿La empresa puede ordenar el regreso a la oficina?", "Sí, con aviso y una transición mínima de 15 días, registrada en un anexo. Revise antes el convenio colectivo.")]),
]
