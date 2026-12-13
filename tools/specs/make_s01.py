import json
CTA = {"text": "¿Problemas con el móvil o el ordenador? Te ayudan técnicos de Valencia en trabajillos punto civicloud punto es.",
       "cap": "¿Problemas con el móvil o el ordenador? Te ayudan técnicos de València en trabajillos.civicloud.es",
       "scene": {"type": "cta"}}
POLL = {"pause": 3, "scene": {"type": "poll"}}
R, T = "#3a0d14", "#3a240d"
def L(kick, items):
    return {"type": "list", "kick": kick, "items": [{"mark": m, "text": t, "at": a} for m, t, a in items]}
V = [
 {"id": "c01_correos_quiz", "badge": "¿ESTAFA O REAL? #1", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega este SMS.", "scene": {"type": "msg", "from": "Correos", "text": "Tu paquete está retenido. Paga 1,99 € de gastos de envío aquí: [correos-envio.info/pago]"}},
   POLL,
   {"text": "Es una estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Correos no cobra por SMS, el enlace no es su web, y te meten prisa.", "scene": L("Las pistas", [("1", "Te piden pagar por SMS", .1), ("2", "El enlace no es *correos.es*", 1.3), ("3", "Te meten prisa", 2.6)])},
   {"text": "Si ya pagaste, llama a tu banco y bloquea la tarjeta.", "scene": {"type": "say", "kick": "¿Ya pagaste?", "text": "Llama al banco y *bloquea la tarjeta*", "emoji": "📞"}},
   CTA]},
 {"id": "c02_famosos_falsos", "badge": "🚨 ALERTA ESTAFA", "color": R, "say": [
   {"text": "¿Has visto a un famoso de la tele recomendando invertir para ganar miles de euros?", "scene": {"type": "hook", "emoji": "📺💸", "text": "Un famoso te dice que *inviertas*…"}},
   {"text": "Es falso. Copian su cara y su voz con inteligencia artificial.", "scene": {"type": "say", "kick": "Es falso", "text": "Cara y voz copiadas con *IA*", "emoji": "🤖"}},
   {"text": "Te llevan a una web que parece un periódico, y te piden un primer pago de doscientos cincuenta euros.", "cap": "Te llevan a una web que parece un periódico, y te piden un primer pago de 250 €.", "scene": L("Cómo funciona", [("1", "Anuncio con un famoso", .1), ("2", "Web que imita un periódico", 1.6), ("3", "Te piden *250 €* para empezar", 3.4)])},
   {"text": "Luego te llama un asesor, y el dinero no vuelve nunca.", "scene": {"type": "say", "text": "Te llama un *asesor*… y el dinero no vuelve", "emoji": "📞"}},
   {"text": "Ningún famoso te va a hacer rico por un anuncio.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Ningún famoso te hará rico por un anuncio"}},
   CTA]},
 {"id": "c03_loteria", "badge": "🎄 ESTAFA DE NAVIDAD", "color": R, "say": [
   {"text": "Te llega un mensaje: ¡enhorabuena, tu décimo ha sido premiado!", "scene": {"type": "msg", "from": "Lotería de Navidad", "text": "¡Enhorabuena! Tu décimo ha sido premiado con 5.000 €. Para cobrarlo paga la tasa de gestión aquí: [premios-loteria.top]"}},
   {"text": "Para cobrar, te piden pagar una tasa. Es una estafa.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Para cobrar *nunca* se paga"}},
   {"text": "Los premios se cobran en el banco o en la administración, y nunca hay que pagar para cobrarlos.", "scene": L("Cómo se cobra de verdad", [("ok", "En el banco o la administración", .1), ("ok", "Sin pagar nada para cobrar", 2.4)])},
   {"text": "Comprueba tu número en la web oficial de Loterías, y no compres décimos en webs que no conoces.", "scene": {"type": "say", "text": "Comprueba el número en *la web oficial*", "emoji": "🎟️"}},
   CTA]},
 {"id": "c04_amazon_quiz", "badge": "¿ESTAFA O REAL? #2", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega este mensaje.", "scene": {"type": "msg", "from": "Amazon", "text": "Pedido confirmado: iPhone 16 Pro, 1.299 €. Si no lo has pedido tú, llama ya al [+34 9XX XXX XXX]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Quieren que llames tú. Al otro lado, un falso empleado te pide instalar un programa, o los datos del banco.", "scene": L("La trampa", [("1", "Un pedido caro que no hiciste", .1), ("2", "Te piden que *llames tú*", 1.2), ("3", "Programa o datos del banco", 3.0)])},
   {"text": "Mira tus pedidos tú mismo en la app, y nunca llames al número del mensaje.", "scene": {"type": "say", "kick": "Qué hacer", "text": "Mira tus pedidos *en la app*", "emoji": "📱"}},
   CTA]},
 {"id": "c05_trabajo_likes", "badge": "🚨 ALERTA ESTAFA", "color": R, "say": [
   {"text": "Te escriben por WhatsApp: gana dinero desde casa dando likes a vídeos.", "scene": {"type": "msg", "app": "WhatsApp", "from": "+44 7XXX XXXXXX", "text": "Hola 😊 Buscamos personas para dar like a vídeos de YouTube. Ganas 50-200 € al día desde casa. ¿Te interesa?"}},
   {"text": "Al principio te pagan unos euros de verdad, para que confíes.", "scene": {"type": "say", "text": "Al principio *te pagan* de verdad…", "emoji": "💶"}},
   {"text": "Luego te piden invertir para tareas mejor pagadas. Y ahí lo pierdes todo.", "scene": {"type": "say", "text": "…luego te piden *invertir*. Y lo pierdes todo", "emoji": "📉"}},
   {"text": "Nadie paga por dar likes.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Nadie paga por dar likes"}},
   {"text": "No contestes, bloquea y denuncia el número.", "scene": L("Qué hacer", [("no", "No contestes", .1), ("ok", "Bloquea y denuncia", 1.0)])},
   CTA]},
 {"id": "c06_movil_abuelos", "badge": "🎁 TRUCO DE NAVIDAD", "color": T, "say": [
   {"text": "¿Le regalas un móvil a tus abuelos estas Navidades? Déjaselo así.", "scene": {"type": "hook", "emoji": "🎁👵", "text": "El móvil de los abuelos, *bien configurado*"}},
   {"text": "Uno: letra grande, en Ajustes, Pantalla, Tamaño de letra.", "scene": {"type": "say", "kick": "Paso 1", "text": "Letra *grande*", "emoji": "🔠"}},
   {"text": "Dos: los contactos de la familia, con foto, en la pantalla de inicio.", "scene": {"type": "say", "kick": "Paso 2", "text": "La familia con foto *en el inicio*", "emoji": "👨‍👩‍👧"}},
   {"text": "Tres: comparte su ubicación con la familia, por si se pierden.", "scene": {"type": "say", "kick": "Paso 3", "text": "Ubicación *compartida*", "emoji": "📍"}},
   {"text": "Y cuatro: tu número como contacto de emergencia.", "scene": {"type": "say", "kick": "Paso 4", "text": "Tu número como *contacto de emergencia*", "emoji": "🆘"}},
   CTA]},
 {"id": "c07_hacienda_quiz", "badge": "¿ESTAFA O REAL? #3", "color": R, "say": [
   {"text": "¿Estafa o real? Mensaje de Hacienda.", "scene": {"type": "msg", "from": "AEAT", "text": "Tiene una devolución pendiente de 312,45 €. Confirme sus datos bancarios antes de 24 h: [aeat-devolucion.com]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "Hacienda no te pide los datos del banco por SMS, no te mete prisa, y su web es agenciatributaria punto gob punto es.", "cap": "Hacienda no te pide los datos del banco por SMS, no te mete prisa, y su web es agenciatributaria.gob.es", "scene": L("Las pistas", [("1", "Te piden datos del banco", .1), ("2", "Prisa: *24 horas*", 2.0), ("3", "No es *agenciatributaria.gob.es*", 3.3)])},
   {"text": "Pásaselo a quien haga la renta en tu casa.", "scene": {"type": "say", "text": "Pásaselo a quien *haga la renta*", "emoji": "🧾"}},
   CTA]},
 {"id": "c08_regalos_online", "badge": "🎁 COMPRAS DE NAVIDAD", "color": R, "say": [
   {"text": "¿Compras los regalos por internet? Mira esto antes de pagar.", "scene": {"type": "hook", "emoji": "🛍️🎁", "text": "Antes de pagar un regalo *online*…"}},
   {"text": "Desconfía si el precio es demasiado bueno, si solo te dejan pagar por transferencia o Bizum, o si la tienda no tiene opiniones ni dirección.", "scene": L("Tienda falsa si…", [("1", "Precio *demasiado bueno*", .1), ("2", "Solo transferencia o Bizum", 2.0), ("3", "Sin opiniones ni dirección", 4.2)])},
   {"text": "Paga con tarjeta o PayPal: si es una estafa, puedes reclamar.", "scene": {"type": "say", "text": "Paga con *tarjeta o PayPal*", "emoji": "💳"}},
   {"text": "Guárdalo para cuando compres.", "scene": {"type": "say", "text": "*Guárdalo* para cuando compres", "emoji": "🔖"}},
   CTA]},
 {"id": "c09_netflix_quiz", "badge": "¿ESTAFA O REAL? #4", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega este correo.", "scene": {"type": "msg", "app": "Correo", "from": "Netflix", "text": "Tu suscripción se ha suspendido por un problema con el pago. Actualiza tu tarjeta en 48 h: [netflix-cuenta-pago.com]"}},
   POLL,
   {"text": "Estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
   {"text": "No pinches el enlace. Abre tú la app de Netflix, y mira si de verdad hay algún aviso.", "scene": L("Qué hacer", [("no", "No pinches el enlace", .1), ("ok", "Abre *tú* la app", 1.4), ("ok", "¿Sin aviso? Era falso", 3.0)])},
   {"text": "Esto vale para cualquier suscripción: Netflix, Spotify o Disney.", "scene": {"type": "say", "text": "Vale para *cualquier* suscripción", "emoji": "📺"}},
   CTA]},
 {"id": "c10_google_quiz", "badge": "¿ESTAFA O REAL? #5", "color": R, "say": [
   {"text": "¿Estafa o real? Te llega este aviso de Google.", "scene": {"type": "msg", "app": "Correo", "from": "Google", "text": "Alerta de seguridad: nuevo inicio de sesión en un dispositivo Windows. Si no has sido tú, revisa la actividad."}},
   POLL,
   {"text": "Ojo, puede ser real.", "scene": {"type": "verdict", "word": "¿REAL?", "kind": "warn", "text": "Puede ser real… o una copia"}},
   {"text": "Google sí manda estos avisos. Pero los estafadores los copian.", "scene": {"type": "say", "text": "Google *sí* los manda… y los estafadores *los copian*", "emoji": "🎭"}},
   {"text": "Así que no pinches: entra tú en tu cuenta de Google, en Seguridad, y mira la actividad reciente.", "scene": L("Lo seguro", [("no", "No pinches el aviso", .1), ("ok", "Entra *tú* en tu cuenta", 1.3), ("ok", "Seguridad › Actividad reciente", 3.0)])},
   CTA]},
 {"id": "c11_falso_tecnico_casa", "badge": "🚨 ALERTA ESTAFA", "color": R, "say": [
   {"text": "Llaman a tu puerta: vengo de la compañía a revisar el router.", "scene": {"type": "hook", "emoji": "🚪🔧", "text": "\"Vengo a revisar *el router*\""}},
   {"text": "Si no lo has pedido tú, no abras.", "scene": {"type": "say", "kick": "Cuidado", "text": "Si no lo has pedido, *no abras*", "emoji": "✋"}},
   {"text": "Las compañías avisan antes, y el técnico lleva identificación. Si dudas, llama tú al número oficial de tu compañía.", "scene": L("Antes de abrir", [("1", "Las compañías avisan antes", .1), ("2", "Pide su identificación", 1.8), ("3", "Llama *tú* a tu compañía", 3.4)])},
   {"text": "Pásaselo a tus abuelos: son los que más visitas falsas reciben.", "scene": {"type": "say", "text": "Pásaselo a *tus abuelos*", "emoji": "👵👴"}},
   CTA]},
 {"id": "c12_google_fotos", "badge": "📸 TRUCO DE NAVIDAD", "color": T, "say": [
   {"text": "¿Móvil lleno justo antes de las fotos de Navidad?", "scene": {"type": "hook", "emoji": "📸📱", "text": "¿Móvil *lleno* antes de Navidad?"}},
   {"text": "Si usas Google Fotos, hay un botón que casi nadie usa.", "scene": {"type": "say", "text": "Un botón que *casi nadie usa*", "emoji": "✨"}},
   {"text": "Abre Google Fotos, toca tu foto de perfil, y pulsa Liberar espacio.", "scene": L("Así", [("1", "Google Fotos › tu foto de perfil", .1), ("2", "*Liberar espacio*", 2.2)])},
   {"text": "Borra del móvil las fotos que ya tienen copia en la nube. No pierdes ninguna.", "scene": {"type": "say", "text": "Siguen en la nube: *no pierdes ninguna*", "emoji": "☁️"}},
   CTA]},
 {"id": "c13_voz_clonada_quiz", "badge": "¿ESTAFA O REAL? #6", "color": R, "say": [
   {"text": "¿Estafa o real? Te llama tu hijo llorando: he tenido un accidente, necesito dinero ya.", "scene": {"type": "hook", "emoji": "📞😢", "text": "\"Mamá, he tenido un accidente… necesito dinero *ya*\""}},
   POLL,
   {"text": "Puede ser una estafa, con su voz clonada por inteligencia artificial.", "scene": {"type": "verdict", "word": "ESTAFA", "text": "Su voz, *clonada con IA*"}},
   {"text": "Les bastan unos segundos de un vídeo suyo para copiar la voz.", "scene": {"type": "say", "text": "Bastan *unos segundos* de vídeo", "emoji": "🤖"}},
   {"text": "Cuelga, y llámale tú a su número. Y pactad una palabra secreta en la familia.", "scene": L("Qué hacer", [("1", "Cuelga y *llámale tú*", .1), ("2", "Palabra secreta de familia", 1.8)])},
   CTA]},
 {"id": "c14_movil_segunda_mano", "badge": "🎁 TRUCO DE NAVIDAD", "color": T, "say": [
   {"text": "¿Vas a comprar un móvil de segunda mano para regalar? Comprueba esto.", "scene": {"type": "hook", "emoji": "📱🔍", "text": "Móvil de segunda mano: *mira esto*"}},
   {"text": "Pide que marque asterisco, almohadilla, cero, seis, almohadilla. Sale el IMEI.", "cap": "Pide que marque ✱#06#. Sale el IMEI.", "scene": {"type": "say", "kick": "Paso 1", "text": "Marca *✱#06#* y sale el IMEI", "emoji": "☎️"}},
   {"text": "Que la caja o la factura tengan el mismo IMEI, y que no tenga ninguna cuenta de Google o Apple puesta. Si no, se queda bloqueado.", "scene": L("Antes de pagar", [("ok", "Mismo IMEI en caja o factura", .1), ("ok", "Sin cuenta Google/Apple puesta", 2.4)])},
   {"text": "Pruébalo en persona antes de pagar.", "scene": {"type": "say", "text": "Pruébalo *en persona*", "emoji": "🤝"}},
   CTA]},
 {"id": "c15_multa_qr_quiz", "badge": "¿ESTAFA O REAL? #7", "color": R, "say": [
   {"text": "¿Estafa o real? Encuentras una multa en el parabrisas, con un código QR para pagar.", "scene": {"type": "hook", "emoji": "🚗🧾", "text": "Una *multa* con QR en el parabrisas"}},
   POLL,
   {"text": "Ojo: hay multas falsas con QR, que llevan a webs para robarte la tarjeta.", "scene": {"type": "verdict", "word": "OJO", "kind": "warn", "text": "Hay multas *falsas* con QR"}},
   {"text": "No pagues desde el QR. Entra tú en la web oficial de tu ayuntamiento, y busca la multa por su número.", "scene": L("Lo seguro", [("no", "No pagues desde el QR", .1), ("ok", "Entra *tú* en la web oficial", 1.5), ("ok", "Busca la multa por su número", 3.4)])},
   {"text": "Pásaselo a quien conduzca.", "scene": {"type": "say", "text": "Pásaselo a *quien conduzca*", "emoji": "🚗"}},
   CTA]},
 {"id": "c16_top5_navidad", "badge": "🎄 GUÁRDALO", "color": R, "say": [
   {"text": "Las cinco estafas de estas Navidades. Guárdalo.", "scene": {"type": "hook", "emoji": "🎄🚨", "text": "Las *5 estafas* de esta Navidad"}},
   {"text": "El paquete retenido por SMS. El premio de lotería que hay que pagar. El famoso que te hace invertir. El pedido caro que no hiciste. Y la voz clonada de un familiar.", "scene": L("Top 5", [("1", "Paquete retenido por SMS", .1), ("2", "Premio de lotería con tasa", 2.0), ("3", "Famosos que invierten", 4.0), ("4", "Pedido caro que no hiciste", 5.8), ("5", "Voz clonada de un familiar", 7.8)])},
   {"text": "La regla de oro: nunca pagues ni des datos desde un mensaje. Entra tú.", "scene": {"type": "say", "kick": "La regla de oro", "text": "Nunca pagues desde *un mensaje*", "emoji": "🥇"}},
   {"text": "Pásaselo a tu familia.", "scene": {"type": "say", "text": "Pásaselo a *tu familia*", "emoji": "👨‍👩‍👧‍👦"}},
   CTA]},
]
json.dump(V, open('specs/semana_2026-12-13.json', 'w'), ensure_ascii=False, indent=1)
print(len(V))
