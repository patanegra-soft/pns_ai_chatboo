# Registro de cambios

Qué cambia para quien usa este módulo, una sección por versión publicada, la más reciente primero. El encabezado es la etiqueta de git. Traducción de `CHANGELOG.md`; si difieren, manda el inglés.

## owl1-2.1.622_owl2-2.1.622_owl3-2.1.622 (2027-01-01)

- Quién lo ha hecho: los años llegan hasta el actual, en vez de pararse en 2026.

## owl1-2.1.621_owl2-2.1.621_owl3-2.1.621 (2026-12-30)

- Crear un skill desde un turno acepta los códigos nuevos de seis caracteres y los de cuatro de antes. Necesita pns_ai_mcp 3.1.1126.

## owl1-2.1.620_owl2-2.1.620_owl3-2.1.620 (2026-12-30)

- La ficha de un skill recién creado, cambiado o renombrado sale en el idioma de la persona. Necesita pns_ai_mcp 3.1.1121.

## owl1-2.1.619_owl2-2.1.619_owl3-2.1.619 (2026-12-30)

- Cuando el proveedor principal no contesta y lo hace uno de respaldo, una línea discreta bajo la respuesta lo dice. Necesita pns_ai_mcp 3.1.1117.

## owl1-2.1.618_owl2-2.1.618_owl3-2.1.618 (2026-12-27)

- Chatboo tiene veinte rondas por pregunta en vez de diez: una pregunta de varias partes ya no se queda a medias. Al actualizar, el agente pasa del valor de siempre a veinte; un número puesto a mano en IA → Agentes se queda.

## owl1-2.1.617_owl2-2.1.617_owl3-2.1.617 (2026-12-27)

- Cuando la IA pide cambiar algo, Chatboo enseña una tira con el botón Revisar. Revisar abre el mismo diálogo Revisar y confirmar de Autorizaciones, con el plan entero y el paso a paso; Confirmar y Rechazar están ahí. Al cerrarlo, el chat dice cómo acabó y la IA sigue, como antes. Si se cierra sin decidir, la tira se queda.
- Necesita pns_ai_mcp 3.1.1104.

## owl1-2.1.616_owl2-2.1.616_owl3-2.1.616 (2026-12-20)

- Versión de mantenimiento; el comportamiento no cambia.

## owl1-2.1.615_owl2-2.1.615_owl3-2.1.615 (2026-12-20)

- Se quitan los chips de expertos. Un paquete de conocimiento entra en el turno por la pregunta, como cualquier otro; para empezar limpio, abre una sesión nueva.
- Una página hecha con el botón Lienzo es un turno propio en el AI Log, enlazado a la respuesta que maqueta, y lo que cuesta ya cuenta en los totales de gasto.

## owl1-2.1.611_owl2-2.1.611_owl3-2.1.611 (2026-12-10)

- Chips de expertos junto al proveedor: eliges un experto declarado en los contextos que ves, y se queda en la sesión hasta que lo quitas. Una frase que nombra a un experto puede encenderlo o apagarlo. De momento, solo para administradores de IA.
- Una respuesta con comas en varias líneas ya no se dibuja como tabla.
- Con una página abierta, una pregunta que no pide cambiarla se contesta en el chat.
- Un administrador de IA puede leer las conversaciones de todos los usuarios, para revisar un turno junto a su AI Log. Solo el dueño escribe en ellas.

## owl1-2.1.602_owl2-2.1.602_owl3-2.1.602 (2026-11-24)

- Historial: una sesión se llama como su primera pregunta hasta que la renombras. Antes, las sesiones en español se quedaban con el nombre por defecto.
- Historial: al pasar por encima del nombre de una sesión se ve la primera pregunta entera, también después de renombrarla; la fecha de inicio sale debajo del nombre.
- El historial lista todas las sesiones del usuario, no solo las últimas 50, y se abre sin leer todas las conversaciones.

## owl1-2.1.598_owl2-2.1.598_owl3-2.1.598 (2026-11-24)

- Crear un skill desde un turno del chat que solo redibujaba la respuesta anterior trae ahora también la consulta de ese turno anterior, así que el skill muestra las mismas filas al ejecutarlo.
- Si esa consulta no se encuentra, no se deja guardar el skill y se explica por qué. Antes se guardaba un skill que solo mostraba la fila del total.

## owl1-2.1.597_owl2-2.1.597_owl3-2.1.597 (2026-11-19)

- El selector de proveedor ofrece los proveedores que el chat usa de verdad: la cadena de conversación del agente o, sin cadena, todos los proveedores de conversación activos. Antes, sin cadena, no se podía elegir un segundo proveedor.
- Odoo 15: el elefante de la barra superior está centrado.
- Español: los ajustes, las páginas de canvas compartidas y los textos de exportación están traducidos, y Odoo 16 ya carga el catálogo en español.

## owl1-2.1.594_owl2-2.1.594_owl3-2.1.594 (2026-11-15)

- El elefante de la barra superior dice ahora «Pregunta a Chatboo» al pasar por encima, y los lectores de pantalla lo leen en el idioma del usuario.

## owl1-2.1.593_owl2-2.1.593_owl3-2.1.593 (2026-11-12)

- Odoo 17: el icono de Chatboo en la barra superior vuelve a cargar («methods is not iterable»).
- Odoo 16: el chat, su icono y su ventana flotante vuelven a cargar; ahí faltaban sus plantillas de pantalla.
- README y página de Apps: la puesta en marcha se basta sola (administrador de IA, clave de API, proveedor), y cada versión de Odoo enlaza a su página en www.patanegra.com.

## owl1-2.1.591_owl2-2.1.591_owl3-2.1.591 (2026-11-10)

Solo la ficha de la tienda; el código del módulo es el de 2.1.590.

- Portada nueva en Odoo Apps: icono, titular y una línea de datos (gratis, Apache 2.0, Odoo Community 14.0 a 20.0). La portada anterior llevaba un párrafo y las etiquetas de las series, ilegibles al tamaño de la cuadrícula de la tienda.

## owl1-2.1.590_owl2-2.1.590_owl3-2.1.590 (2026-11-10)

- Más formas de pedir una página. Además de «página», «canvas» o «en una pestaña», ahora se abre una página cuando pides un informe profesional, ejecutivo o visual, un panel o cuadro de mando, una presentación, una infografía o un resumen visual (en inglés y en español). La palabra «dashboard» queda para los skills que ya responden a ella.

## owl1-2.1.589_owl2-2.1.589_owl3-2.1.589 (2026-11-09)

- Chatboo lee los ficheros adjuntos a un registro (una tarea, una factura, un contacto), no solo los que se sueltan en el chat. La lectura es la misma: el texto impreso página a página, y un escaneo o una foto transcritos una sola vez por el proveedor de Visión. Lee como tú: el fichero de un registro que no puedes abrir sigue cerrado. El texto se guarda en la conversación, así que una pregunta posterior no lo vuelve a transcribir.

## owl1-2.1.588_owl2-2.1.588_owl3-2.1.588 (2026-11-09)

- El límite de subida de Ajustes manda ahora también en el navegador. El chat rechazaba cualquier fichero de más de 10 MB con su propio número fijo, dijera lo que dijera Ajustes; ahora lee el límite configurado y lo nombra en el mensaje. Un 0 en Ajustes quita el límite por fichero (un mensaje sigue llevando como mucho 50 MB en total); antes, 0 significaba 15 MB.

## owl1-2.1.587_owl2-2.1.587_owl3-2.1.587 (2026-11-09)

- Los banners (tienda de Apps, README y web) muestran las siete series soportadas, de 14.0 a 20.0; los antiguos aún decían 14 y 19. Solo imágenes.

## owl1-2.1.586_owl2-2.1.586_owl3-2.1.586 (2026-11-09)

- Solo el README: la sección de facturas de proveedor describe lo que hace Chatboo en Odoo Community 14.0 a 20.0 con tu propio proveedor, sin compararse con otros productos.

## owl1-2.1.585_owl2-2.1.585_owl3-2.1.585 (2026-11-09)

- Pega una foto o una captura con Ctrl+V, como si soltaras un fichero: va con tu pregunta, y una factura pegada se registra igual.
- La tarjeta de confirmación ya no entra en bucle: si el servidor rechaza la tarjeta (token viejo, demasiado pronto), toma un token nuevo y confirma una vez más por su cuenta, sin volver a preguntar a la IA. La nota del resultado tras Confirmar o Cancelar se guarda para la IA, pero no se muestra como mensaje tuyo.
- La puesta en marcha dice qué proveedores configurar: un modelo multimodal para probarlo, un proveedor por rol (Conversación, Visión, Diseño, Parser, Decisión) para el mejor resultado, y cómo un intermediario como OpenRouter te los da todos con una sola clave.
- Facturas de proveedor desde un documento, también fuera de Europa: impuestos combinados sobre una misma base, retenciones, la moneda del documento, y facturas o tiques sin el identificador fiscal del emisor.

- Tiques de caja y comprobantes del datáfono: un tique se prepara como factura de proveedor en borrador (la base sale del tipo impreso, o se pregunta); un comprobante de tarjeta nunca se contabiliza, Chatboo te dice si la factura que pagó ya está registrada.

- Odoo 20 está soportado (pila nueva `owl3`); ramas planas de 14.0 a 20.0.
- Facturas de proveedor desde un documento: suelta en el chat el PDF, la hoja de cálculo, la foto o el escaneo del proveedor y di «regístrala». El plan crea el proveedor si falta, prepara el borrador de la factura con sus líneas y avisa de duplicados; confirmas documento a documento y el borrador espera al contable. `/bill-draft` se queda como atajo para proveedores que ya están en Contactos, y lo dice.
- Chatboo trabaja en las compañías marcadas en el selector de compañías de Odoo, como cualquier otra pantalla, y no reutiliza filas leídas en otras compañías.
- Skills de fábrica nuevos: `/sales-board` (tarjetas movibles con cifras de ventas, gráficos y tablas en el chat) y `/bill-draft` (abre el formulario de factura de proveedor relleno a partir de una factura adjunta, para un proveedor que ya tienes; no se guarda nada hasta que pulsas Guardar).
- Los nombres de los tipos de gráfico, la línea «Fuente» y la nota «sin información del modelo» ahora se traducen, en vez de salir siempre en español.

## owl1-2.1.554_owl2-2.1.554 (2026-11-07)

- El subtítulo de Apps dice lo que la gente busca: código abierto, Odoo Community 14 y 19, chatbot, y los modelos con los que habla (OpenAI, Claude, Ollama).

## owl1-2.1.553_owl2-2.1.553 (2026-11-06)

- La marca de contenido generado por IA va también en los PDF guardados como adjuntos y en las exportaciones HTML. Texto y Markdown no tienen propiedades y se quedan sin marca.

## owl1-2.1.552_owl2-2.1.552 (2026-11-06)

- La caja de pregunta dice ahora «Pregunta a Chatboo IA...», para que quede claro que responde una IA.
- Las respuestas, y los PDF y Word que se exportan de ellas, llevan una marca legible por máquina de que las hizo un sistema de IA (Ley de IA de la UE, artículo 50). En pantalla no cambia nada más.

## owl1-2.1.551_owl2-2.1.551 (2026-11-06)

- La descripción del skill `/financial-health` ya no acaba con un código de referencia interno que no significaba nada fuera de la base original.

## owl1-2.1.550_owl2-2.1.550 (2026-11-06)

- La web del módulo apunta ahora a la página del producto en www.patanegra.com. La ficha de Apps sigue saliendo como descripción del módulo dentro de Odoo.
- README: la línea de idiomas también enlaza a la página del producto.

## owl1-2.1.549_owl2-2.1.549 (2026-11-05)

- README: secciones nuevas «Lo que no hace» y «Preguntas», en inglés y en español (quién puede usarlo, quién puede confirmar cambios, adónde van las preguntas, cómo funciona la voz).

## owl1-2.1.548_owl2-2.1.548 (2026-11-05)

- Página de la tienda: la pestaña EN sale ahora como seleccionada, así que el cambio de idioma parece un interruptor.

## owl1-2.1.547_owl2-2.1.547 (2026-11-05)

- Página de la tienda: el texto en español quedaba oculto del todo y la pestaña ES no hacía nada. Ahora se ven los dos idiomas, uno detrás de otro, y ES salta a la parte en español.
- Ficha de Apps: las pestañas de idioma se quedan arriba al desplazarse.

## owl1-2.1.546_owl2-2.1.546 (2026-11-04)

- El módulo se llama ahora «Chatboo — AI Chat Assistant», para que el listado de la tienda diga lo que es.

## owl1-2.1.545_owl2-2.1.545 (2026-11-04)

- El módulo pasa a la categoría Productividad en Apps y en la tienda.
- Resumen nuevo de una línea: «AI chat assistant inside Odoo: ask about your records, with the permissions of whoever asks, and get tables, charts and PDF or Excel answers.»
- Página de la tienda: la miniatura ya no corta los lados del titular.

## owl1-2.1.543_owl2-2.1.543 (2026-11-04)

- README: la puesta en marcha explica las dos formas de instalar: desde la tienda de Odoo Apps, o clonando los tres repositorios en la misma serie. Instalar Chatboo trae consigo el Motor de IA y PNS Base.

## owl1-2.1.542_owl2-2.1.542 (2026-11-03)

- Primera versión pública, para Odoo 14.0 y 19.0. Un chat de IA se abre desde la barra superior sobre la pantalla actual, sabe qué registro o lista hay en ella, y responde con los permisos de la persona que pregunta.
- Las respuestas llegan como tablas cuyas celdas abren el registro, y como gráficos. Se pueden exportar a PDF, Excel o Word, o leer en voz alta. Puedes adjuntar una hoja de cálculo, un Word, un PDF, una imagen o texto plano y preguntar sobre ello.
- Escribe `/` para ejecutar un skill: un procedimiento escrito una vez que casi siempre se ejecuta sin llamar a la IA. Una buena respuesta se puede guardar como skill nuevo desde el chat.
- Los cambios son un plan con un botón Confirmar que solo pueden pulsar los usuarios autorizados. Las conversaciones se guardan por usuario. Funciona sobre el Motor de IA (`pns_ai_mcp`).
