import json
# Semana del 21 al 27 de diciembre de 2026: más «¿Estafa o real?» (el formato que mejor funciona), Navidad, Reyes y Año Nuevo.
CTA = {"text": "¿Problemas con el móvil o el ordenador? Te ayudan técnicos de Valencia en trabajillos punto civicloud punto es.",
       "cap": "¿Problemas con el móvil o el ordenador? Te ayudan técnicos de València en trabajillos.civicloud.es",
       "scene": {"type": "cta"}}
POLL = {"pause": 3, "scene": {"type": "poll"}}
R, T = "#3a0d14", "#3a240d"
def L(kick, items):
    return {"type": "list", "kick": kick, "items": [{"mark": m, "text": t, "at": a} for m, t, a in items]}
V = [
 {"id": "c17_bizum_quiz", "badge": "¿ESTAFA O REAL? #8", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega esto por WhatsApp, y a la vez un aviso de Bizum.", "scene": {"type": "msg", "app": "WhatsApp", "from": "+34 6XX XXX XXX", "text": "Perdona, te he enviado 50 € por Bizum sin querer 🙏 ¿Me los devuelves? Te acabo de mandar la solicitud"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "No te han enviado nada. Lo que te llega es una solicitud de dinero, y si la aceptas, pagas tú.", "scene": L("La trampa", [("1", "No te han enviado nada", .1), ("2", "Te llega una *solicitud*", 1.6), ("3", "Si aceptas, *pagas tú*", 3.4)])},
   {"text": "Mira tus movimientos en la app del banco. Si no hay ingreso, rechaza la solicitud y bloquea el número.", "scene": {"type": "say", "kick": "Qué hacer", "text": "Mira tus movimientos y *rechaza*", "emoji": "🏦"}},
   CTA]},
 {"id": "c18_hola_mama_quiz", "badge": "¿ESTAFA O REAL? #9", "color": R, "say": [
   {"text": "¿Estafa o real? Un número que no tienes te escribe esto.", "scene": {"type": "msg", "app": "WhatsApp", "from": "+34 7XX XXX XXX", "text": "Hola mamá 😘 se me ha roto el móvil, este es mi número nuevo. Necesito pagar una factura urgente hoy, ¿me ayudas?"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Número nuevo, prisa y dinero. Siempre son las mismas tres pistas.", "scene": L("Las pistas", [("1", "Número *nuevo*", .1), ("2", "Prisa: *hoy*", 1.0), ("3", "Te piden dinero", 1.8)])},
   {"text": "Llama a tu hijo a su número de siempre, o hazle una pregunta que solo él sepa.", "scene": {"type": "say", "kick": "Qué hacer", "text": "Llámale a su *número de siempre*", "emoji": "📞"}},
   CTA]},
 {"id": "c19_comprobar_decimo_quiz", "badge": "¿ESTAFA O REAL? #10", "color": R, "say": [
   {"text": "¿Estafa o real? Hoy es el sorteo, y te llega esto.", "scene": {"type": "msg", "from": "Lotería Navidad", "text": "¿Tu décimo tiene premio? Compruébalo al momento: descarga la app aquí e introduce tus datos [comprueba-loteria.app]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Para comprobar un décimo no hace falta dar datos, ni descargar nada desde un enlace.", "scene": L("Las pistas", [("1", "Te piden tus datos", .1), ("2", "App desde un *enlace*", 1.6)])},
   {"text": "Compruébalo en la web o la app oficial de Loterías y Apuestas del Estado, o en tu administración.", "scene": {"type": "say", "text": "Compruébalo en la *web oficial* o en la administración", "emoji": "🎟️"}},
   CTA]},
 {"id": "c20_control_parental", "badge": "🎁 TRUCO DE NAVIDAD", "color": T, "say": [
   {"text": "¿Le regalas un móvil o una tablet a un niño? Haz esto antes de dárselo.", "scene": {"type": "hook", "emoji": "🎁🧒", "text": "Móvil para un niño: *antes de dárselo*"}},
   {"text": "En Android, instala Family Link de Google. En iPhone, ve a Ajustes, Tiempo de uso.", "scene": L("Control parental", [("1", "Android: *Family Link*", .1), ("2", "iPhone: Ajustes › *Tiempo de uso*", 2.0)])},
   {"text": "Pon horario, filtra el contenido por edad, y que te pida permiso antes de descargar apps.", "scene": L("Actívale", [("ok", "Horario de uso", .1), ("ok", "Contenido por edad", 1.1), ("ok", "Permiso para descargar apps", 2.4)])},
   {"text": "Y quita la tarjeta de la tienda de apps, para evitar sustos.", "scene": {"type": "say", "text": "Quita *la tarjeta* de la tienda de apps", "emoji": "💳"}},
   CTA]},
 {"id": "c21_cesta_navidad_quiz", "badge": "¿ESTAFA O REAL? #11", "color": R, "say": [
   {"text": "¿Estafa o real? Te pasan esto en un grupo de WhatsApp.", "scene": {"type": "msg", "app": "WhatsApp", "from": "Grupo Familia", "text": "🎄 Mercadona regala 1.000 cestas de Navidad. Responde la encuesta y compártelo con 5 grupos: [mercadona-cestas.club]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Los sorteos falsos piden que lo compartas para llegar a más gente, y al final te piden datos o la tarjeta para el envío.", "scene": L("Cómo funciona", [("1", "Encuesta muy fácil", .1), ("2", "Compártelo con *5 grupos*", 1.4), ("3", "Te piden datos o tarjeta", 3.6)])},
   {"text": "Los sorteos de verdad están en la web o las redes oficiales de la marca. No lo reenvíes.", "scene": {"type": "say", "text": "No lo reenvíes: *avisa al grupo*", "emoji": "🚫"}},
   CTA]},
 {"id": "c22_codigo_whatsapp_quiz", "badge": "¿ESTAFA O REAL? #12", "color": R, "say": [
   {"text": "¿Estafa o real? Un amigo te escribe esto.", "scene": {"type": "msg", "app": "WhatsApp", "from": "Carlos", "text": "Ey, te he mandado un código de 6 cifras por SMS sin querer, ¿me lo pasas? Es urgente 🙏"}},
   POLL,
   {"text": "Estafa. Y si se lo das, te roban el WhatsApp.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Con ese código *te roban el WhatsApp*"}},
   {"text": "Ese código sirve para abrir tu WhatsApp en otro móvil. Seguramente a tu amigo ya se lo han robado.", "scene": L("Lo que pasa", [("1", "El código abre *tu* WhatsApp", .1), ("2", "A tu amigo ya se lo robaron", 2.4)])},
   {"text": "Nunca pases ese código a nadie. Y activa la verificación en dos pasos.", "scene": {"type": "say", "kick": "Regla de oro", "text": "Ese código *no se pasa nunca*", "emoji": "🔐"}},
   CTA]},
 {"id": "c23_felicitacion_quiz", "badge": "¿ESTAFA O REAL? #13", "color": R, "say": [
   {"text": "¿Estafa o real? Nochebuena, y te llega esta felicitación.", "scene": {"type": "msg", "app": "WhatsApp", "from": "+34 6XX XXX XXX", "text": "🎅 Alguien te ha dedicado una felicitación animada. Descárgala para verla: [felicitacion-navidad.apk]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Una felicitación de verdad es una foto o un vídeo. Si te pide descargar una app o meter datos, es un virus.", "scene": L("Las pistas", [("1", "Remitente desconocido", .1), ("2", "Te pide *descargar* algo", 1.6), ("3", "Termina en *.apk*", 3.2)])},
   {"text": "No la abras, bórrala, y avisa a quien te la haya reenviado.", "scene": {"type": "say", "text": "No la abras: *bórrala*", "emoji": "🗑️"}},
   CTA]},
 {"id": "c24_enlace_falso", "badge": "🔍 TRUCO", "color": T, "say": [
   {"text": "Cómo saber si un enlace es falso en cinco segundos.", "scene": {"type": "hook", "emoji": "🔗🔍", "text": "¿Enlace falso? Míralo en *5 segundos*"}},
   {"text": "Mantén el dedo encima del enlace, sin soltar, y mira la dirección completa.", "scene": {"type": "say", "kick": "Paso 1", "text": "Mantén el dedo *sin abrirlo*", "emoji": "👆"}},
   {"text": "Fíjate en lo que va justo antes de la primera barra. Correos punto es es real. Correos guion envío punto info, no.", "cap": "Fíjate en lo que va justo antes de la primera barra. correos.es es real. correos-envio.info, no.", "scene": L("Paso 2: el dominio", [("ok", "*correos.es*/envios", .1), ("no", "correos-envio.*info*/pago", 3.2)])},
   {"text": "Y ojo con letras cambiadas, como un cero en vez de una o.", "scene": {"type": "say", "text": "Ojo con *letras cambiadas*", "emoji": "👀"}},
   CTA]},
 {"id": "c25_juguete_reyes_quiz", "badge": "¿ESTAFA O REAL? #14", "color": R, "say": [
   {"text": "¿Estafa o real? Te sale este anuncio buscando los regalos de Reyes.", "scene": {"type": "hook", "emoji": "👑🧸", "text": "El juguete de moda, *al 80 % de descuento*"}},
   POLL,
   {"text": "Casi siempre, estafa.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Casi siempre es una *tienda falsa*"}},
   {"text": "Son tiendas creadas hace unos días, con fotos copiadas, cuenta atrás y solo pago por transferencia.", "scene": L("Las pistas", [("1", "Descuento *exagerado*", .1), ("2", "Cuenta atrás para meter prisa", 1.8), ("3", "Tienda nueva, sin opiniones", 3.6)])},
   {"text": "Busca el nombre de la tienda y la palabra opiniones antes de pagar, y paga siempre con tarjeta.", "scene": {"type": "say", "text": "Busca *«nombre + opiniones»*", "emoji": "🔎"}},
   CTA]},
 {"id": "c26_wallapop_quiz", "badge": "¿ESTAFA O REAL? #15", "color": R, "say": [
   {"text": "¿Estafa o real? Vendes algo en Wallapop y el comprador te escribe esto.", "scene": {"type": "msg", "app": "WhatsApp", "from": "Comprador", "text": "Ya lo he pagado 👍 Para recibir el dinero, confirma tu tarjeta en este enlace de Wallapop: [wallapop-pago.eu]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Te sacan de la app a WhatsApp, y el enlace no es de Wallapop. Para cobrar nunca hay que meter la tarjeta.", "scene": L("Las pistas", [("1", "Te saca de la app", .1), ("2", "El enlace no es *wallapop.com*", 1.6), ("3", "Para cobrar no se da la tarjeta", 3.4)])},
   {"text": "Habla y cobra siempre dentro de la app.", "scene": {"type": "say", "text": "Todo *dentro de la app*", "emoji": "📦"}},
   CTA]},
 {"id": "c27_banco_llamada_quiz", "badge": "¿ESTAFA O REAL? #16", "color": R, "say": [
   {"text": "¿Estafa o real? Te llaman y en la pantalla sale el número de tu banco. Hemos visto un cargo raro, díganos el código que le llega.", "scene": {"type": "hook", "emoji": "📞🏦", "text": "Llama *tu banco*… y te pide un código"}},
   POLL,
   {"text": "Estafa. Pueden falsear el número que ves en la pantalla.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "El número de la pantalla *se puede falsear*"}},
   {"text": "Tu banco nunca te va a pedir por teléfono un código, una clave, ni que hagas una transferencia.", "scene": L("Tu banco nunca", [("no", "Te pide códigos", .1), ("no", "Te pide claves", 1.4), ("no", "Te pide transferencias", 2.3)])},
   {"text": "Cuelga, y llama tú al número de la tarjeta o de la app.", "scene": {"type": "say", "kick": "Qué hacer", "text": "Cuelga y *llama tú*", "emoji": "☎️"}},
   CTA]},
 {"id": "c28_luz_devolucion_quiz", "badge": "¿ESTAFA O REAL? #17", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega este SMS.", "scene": {"type": "msg", "from": "Tu eléctrica", "text": "Le hemos cobrado dos veces la factura de la luz. Solicite su devolución de 86,20 € aquí: [devolucion-luz.net]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Una devolución de verdad te llega a la misma cuenta, sin que metas la tarjeta en ninguna web.", "scene": L("Las pistas", [("1", "Dinero fácil de vuelta", .1), ("2", "Enlace que no es la web oficial", 1.4), ("3", "Te piden la tarjeta", 3.2)])},
   {"text": "Si tienes dudas, mira tu factura en la app de tu compañía.", "scene": {"type": "say", "text": "Mira tu factura *en la app*", "emoji": "💡"}},
   CTA]},
 {"id": "c29_whatsapp_dos_pasos", "badge": "🎆 PROPÓSITO 2027", "color": T, "say": [
   {"text": "Propósito de Año Nuevo que te lleva un minuto: que no te roben el WhatsApp.", "scene": {"type": "hook", "emoji": "🎆🔐", "text": "Propósito 2027: *WhatsApp blindado*"}},
   {"text": "Ve a Ajustes, Cuenta, Verificación en dos pasos, y pulsa Activar.", "scene": L("Así", [("1", "Ajustes › Cuenta", .1), ("2", "*Verificación en dos pasos*", 1.5), ("3", "Activar", 3.0)])},
   {"text": "Elige un PIN de seis cifras y añade tu correo, por si lo olvidas.", "scene": {"type": "say", "text": "PIN de *6 cifras* + tu correo", "emoji": "🔢"}},
   {"text": "Así, aunque alguien consiga tu código por SMS, no puede entrar. Hazlo también en el móvil de tus padres.", "scene": {"type": "say", "text": "Hazlo también en el de *tus padres*", "emoji": "👨‍👩‍👧"}},
   CTA]},
 {"id": "c30_top5_ano", "badge": "📅 GUÁRDALO", "color": R, "say": [
   {"text": "Las cinco estafas que más han pillado a la gente este año. Guárdalo.", "scene": {"type": "hook", "emoji": "📅🚨", "text": "Las *5 estafas* del año"}},
   {"text": "El hola mamá con número nuevo. El paquete retenido por SMS. La llamada falsa del banco. El Bizum que en realidad es una solicitud. Y la voz clonada de un familiar.", "scene": L("Top 5", [("1", "«Hola mamá», número nuevo", .1), ("2", "Paquete retenido por SMS", 2.2), ("3", "Llamada falsa del banco", 4.0), ("4", "Bizum que es una solicitud", 5.8), ("5", "Voz clonada de un familiar", 8.2)])},
   {"text": "Todas se paran igual: no pagues ni des códigos desde un mensaje o una llamada. Entra o llama tú.", "scene": {"type": "say", "kick": "La regla de oro", "text": "Entra o llama *tú*", "emoji": "🥇"}},
   {"text": "Pásaselo a tu familia, y feliz año.", "scene": {"type": "say", "text": "Pásaselo a tu familia. *¡Feliz 2027!*", "emoji": "🎆"}},
   CTA]},
]
json.dump(V, open('specs/semana_2026-12-21.json', 'w'), ensure_ascii=False, indent=1)
print(len(V))
