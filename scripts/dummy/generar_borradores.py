"""Genera 300 borradores de ideas de prueba (datos dummy) con las mismas respuestas que pide el formulario.

Categorías (para probar el modelo; la etiqueta NO se envía al almacenamiento):
  normal (135) · similar (75: 25 grupos de 3 ideas casi iguales) · ambiciosa (60: alcance o cifras poco realistas)
  · inconsistente (30: respuestas que se contradicen entre sí o con el texto)

Cada idea parte de una semilla escrita a mano (título, problema, propuesta, objetivos y respuestas clave;
ver también semillas_extra.py); el resto de respuestas se elige al azar con una semilla fija, para que el
resultado sea reproducible. Las personas son ficticias. Salidas:
  borradores-dummy.json → lo convierte armar_ideas.sh en el JSON que envía el formulario real
  etiquetas-dummy.csv   → la respuesta correcta de cada idea (categoría, grupo y motivo), por título

Uso: python3 scripts/dummy/generar_borradores.py
"""
import json
import random
from pathlib import Path

random.seed(20261213)

# Opciones del formulario (mismo orden que en public/index.html)
ENT = ["Banco de Bogotá", "Banco de Occidente", "Banco Popular", "Banco AV Villas", "Porvenir", "Corficolombiana", "Grupo Aval (holding)", "Otra"]
AREAS = ["Oficinas", "Contact center", "Canales digitales", "Operaciones", "Producto y mercadeo", "Tecnología", "Otra"]
SN = ["Sí", "No", "No sé"]
CANAL = ["Oficina", "App móvil", "Web", "Contact center", "Chat o WhatsApp", "Cajero o corresponsal", "Todos", "Otro"]
SEG = ["Personas", "Pymes", "Empresas", "Todos"]
MEC = ["Tecnología", "Proceso", "Capacitación", "Comunicación"]
Q_CAUSA = ["Demoras en trámites o respuestas", "Cobros no reconocidos o errores en cobros", "Fallas en canales digitales", "Información incompleta o confusa", "Atención del asesor", "Condiciones del producto", "Fraude o seguridad", "Otra"]
Q_MOM = ["Vinculación", "Uso diario o transacciones", "Solicitud o trámite", "Cobro o facturación", "Reclamo en curso", "Cancelación"]
Q_ENF = ["Prevenir que ocurra el problema", "Resolver en el primer contacto", "Resolver más rápido", "Informar mejor al cliente"]
Q_FREC = ["Todos los días", "Cada semana", "Cada mes", "Ocasionalmente", "No sé"]
C_PROD = ["Cuenta de ahorros", "Cuenta corriente", "Tarjeta de crédito", "Crédito de consumo", "Crédito de vivienda", "Inversión o pensión", "Seguros", "Varios productos"]
C_MOT = ["Tasas o costos", "Mal servicio", "Mejor oferta de la competencia", "Experiencia digital deficiente", "Problema no resuelto", "Cambio en las necesidades del cliente", "Otro"]
C_MOM = ["Prevención, antes de señales de riesgo", "Al detectar señales de riesgo", "Cuando el cliente pide cancelar", "Después de cancelar (recuperación)"]
U_MOM = ["Conocer o elegir un producto", "Vinculación", "Uso diario", "Solicitud de un trámite", "Solución de un problema", "Renovación o cancelación"]
U_GANA = ["Menos pasos o menos tiempo", "Menos requisitos o documentos", "Información más clara", "Atención personalizada", "Disponibilidad 24/7", "Otra"]
U_IND = ["NPS", "Satisfacción (CSAT)", "Esfuerzo del cliente (CES)", "Abandono del proceso", "No sé"]
G_TIPO = ["Automatizar una tarea manual", "Evitar contactos o llamadas", "Migrar a autoservicio", "Eliminar reprocesos o errores", "Reducir papel o insumos", "Optimizar proveedores o terceros"]
G_VOL = ["Menos de 1.000 casos al mes", "1.000 a 10.000 al mes", "10.000 a 100.000 al mes", "Más de 100.000 al mes", "No sé"]
G_REC = ["Horas de asesores", "Horas de back office", "Costos de terceros", "Insumos físicos", "Varios"]
IMP = ["Bajo", "Medio", "Alto"]
EV = ["Sí, con fuente", "Sí, sin fuente", "No tengo una cifra"]
TIEMPO = ["Menos de 3 meses", "3–6 meses", "6–12 meses", "Más de 12 meses", "No sé"]

SEEDS = []


def S(titulo, problema, propuesta, canal, seg, mec, cat="normal", grupo="", detalle="", over=None, claim=None, **objs):
    """objs (en orden; el primero es el principal):
    q=(causa, momento, enfoque) · c=(producto, motivo, momento, señal|None)
    u=(momento, ganancia, antes|None, indicador) · g=(tipo, proceso, recurso)"""
    SEEDS.append(dict(titulo=titulo, problema=problema, propuesta=propuesta, canal=canal, seg=seg, mec=mec,
                      cat=cat, grupo=grupo, detalle=detalle, over=over or {}, claim=claim, objs=objs))


def SIM(n, objs, variantes):
    """Grupo de ideas que dicen lo mismo con otras palabras (las envían personas distintas)."""
    for t, p, pr, canal, seg, mec in variantes:
        S(t, p, pr, canal, seg, mec, cat="similar", grupo=f"G{n:02d}", detalle=f"Casi igual a las otras ideas del grupo G{n:02d}", **objs)


def A(titulo, problema, propuesta, canal, seg, mec, claim, **objs):
    """Idea demasiado ambiciosa o poco realista: alcance desmedido y cifras grandiosas sin fuente."""
    S(titulo, problema, propuesta, canal, seg, mec, cat="ambiciosa", claim=claim,
      detalle=f"Alcance o meta poco realista; promete: {claim.lower()}", **objs)


def I(titulo, problema, propuesta, canal, seg, mec, detalle, over, **objs):
    """Idea con respuestas que se contradicen entre sí o con el texto (`over` fuerza esas respuestas)."""
    S(titulo, problema, propuesta, canal, seg, mec, cat="inconsistente", detalle=detalle, over=over, **objs)


# ---------------------------------------------------------------- 100 semillas
S("Aviso proactivo de transferencias retenidas",
  "El cliente no sabe por qué su transferencia no ha llegado ni cuándo llegará, y llama varias veces al contact center.",
  "Enviar una notificación por app y SMS cuando una transferencia quede retenida, con el motivo y el tiempo estimado de solución.",
  1, 0, 0, q=(3, 1, 3), g=(1, "Atención de consultas por transferencias retenidas", 0))
S("Firma digital para abrir cuentas de empresa",
  "Abrir una cuenta empresarial exige ir a la oficina con documentos firmados a mano y tarda hasta dos semanas.",
  "Permitir la firma electrónica de los documentos de vinculación y la carga de soportes desde la web, con validación automática de identidad.",
  2, 2, 0, u=(1, 1, "Hoy: 2 visitas y 10 días → Propuesta: 1 día sin ir a oficina", 2), g=(4, "Vinculación de clientes empresariales", 1))
S("Alerta temprana de inactividad en tarjetas",
  "Muchos clientes dejan de usar la tarjeta de crédito meses antes de cancelarla y nadie lo nota a tiempo.",
  "Detectar tarjetas sin uso por 60 días y ofrecer un beneficio personalizado por app antes de que el cliente decida cancelar.",
  1, 0, 0, c=(2, 2, 1, "60 días sin compras con la tarjeta"))
S("Reverso automático de cobros duplicados",
  "Cuando un comercio cobra dos veces, el cliente debe llamar, radicar un reclamo y esperar hasta 15 días el reverso.",
  "Identificar cobros duplicados el mismo día y reversarlos automáticamente, avisando al cliente por la app.",
  1, 0, 0, q=(1, 1, 0), g=(0, "Gestión de reclamos por cobros duplicados", 1))
S("Turno virtual para oficinas",
  "Los clientes hacen filas largas en oficina sin saber cuánto van a esperar, sobre todo en quincena.",
  "Pedir turno desde la app, ver el tiempo de espera estimado y recibir aviso cuando falten cinco turnos.",
  0, 0, 0, u=(3, 0, "Hoy: 45 minutos en fila → Propuesta: 10 minutos en oficina", 1), q=(0, 2, 2))
S("Retención con oferta en la llamada de cancelación",
  "Cuando el cliente llama a cancelar, el asesor no tiene ofertas para retenerlo y solo procesa la cancelación.",
  "Mostrar al asesor una oferta de retención calculada para ese cliente (tasa, cuota de manejo o puntos) durante la llamada.",
  3, 0, 1, c=(2, 0, 2, None))
S("Chatbot para estado de solicitudes de crédito",
  "El cliente no sabe en qué va su solicitud de crédito y llama o va a la oficina para preguntar.",
  "Consultar el estado de la solicitud por WhatsApp con el número de cédula, las 24 horas.",
  4, 0, 0, g=(1, "Consultas sobre estado de solicitudes de crédito", 0), u=(3, 4, None, 2))
S("Lenguaje claro en extractos de tarjeta",
  "El extracto de la tarjeta es difícil de entender y el cliente no sabe cuánto pagar ni por qué le cobran intereses.",
  "Rediseñar el extracto con un resumen al inicio: pago mínimo, pago total, fecha límite e intereses explicados en palabras sencillas.",
  6, 0, 3, q=(3, 3, 3), u=(2, 2, None, 1))
S("Validación biométrica para desbloqueo de clave",
  "Cuando el cliente bloquea su clave debe ir a la oficina o esperar una llamada para desbloquearla.",
  "Permitir el desbloqueo desde la app con validación biométrica de rostro y cédula, sin intervención de un asesor.",
  1, 0, 0, g=(2, "Desbloqueo y cambio de claves", 0), u=(4, 0, "Hoy: ir a oficina → Propuesta: 2 minutos en la app", 2))
S("Plan de pagos para clientes en mora temprana",
  "Los clientes que se atrasan un mes reciben llamadas de cobro insistentes y terminan cancelando sus productos.",
  "Ofrecer un plan de pagos por app desde el primer atraso, con cuotas ajustadas y sin llamadas de cobro mientras cumpla.",
  1, 0, 1, c=(3, 1, 1, "Primer pago vencido de 1 a 30 días"), q=(4, 3, 0))
S("Prellenado de formularios con datos existentes",
  "Para pedir un nuevo producto el cliente vuelve a escribir datos que el banco ya tiene, como dirección e ingresos.",
  "Prellenar las solicitudes con los datos actualizados del cliente y pedir solo la confirmación o los datos nuevos.",
  2, 0, 0, u=(0, 0, "Hoy: 35 campos → Propuesta: 8 campos", 3))
S("Automatizar certificados bancarios",
  "Los certificados bancarios se piden en oficina y un funcionario los elabora a mano, con demoras de uno a tres días.",
  "Generar certificados bancarios y de retención en la web y la app al instante, con firma digital verificable.",
  2, 3, 0, g=(2, "Expedición de certificados bancarios", 1), u=(3, 0, "Hoy: 2 días → Propuesta: inmediato", 2))
S("Asesor dedicado para pymes en riesgo de fuga",
  "Las pymes sienten que nadie las conoce en el banco y se van cuando otro banco les ofrece un asesor.",
  "Asignar un asesor dedicado a las pymes con señales de fuga y darle un tablero con su historial y oportunidades.",
  0, 1, 1, c=(7, 2, 1, "Caída de más del 30 % en el saldo promedio en tres meses"))
S("Notificación antes del cobro de cuota de manejo",
  "Los clientes se quejan de cobros de cuota de manejo que no esperaban y piden la devolución.",
  "Avisar cinco días antes del cobro de la cuota de manejo, con el valor y las condiciones para quedar exento.",
  1, 0, 3, q=(1, 3, 0))
S("Escalamiento automático de reclamos vencidos",
  "Algunos reclamos superan el tiempo de respuesta y el cliente termina acudiendo a la Superintendencia.",
  "Escalar de forma automática los reclamos a punto de vencer a un equipo especializado y avisar al cliente del avance.",
  6, 3, 1, q=(0, 4, 2), g=(3, "Gestión de reclamos y PQR", 1))
S("Reemplazo de tarjeta sin ir a oficina",
  "Si la tarjeta se daña o se pierde, el cliente debe ir a una oficina para pedir el reemplazo.",
  "Pedir el reemplazo desde la app y recibir la tarjeta en casa, con tarjeta virtual activa mientras llega.",
  1, 0, 0, u=(4, 0, "Hoy: visita a oficina y 8 días → Propuesta: tarjeta virtual inmediata", 2), g=(2, "Reposición de tarjetas débito y crédito", 0))
S("Capacitación en empatía para el contact center",
  "Los clientes califican mal la atención telefónica porque sienten respuestas frías y de libreto.",
  "Programa de capacitación corta en escucha y empatía, con revisión de llamadas reales y retroalimentación semanal.",
  3, 0, 2, q=(4, 4, 1), u=(4, 3, None, 1))
S("Simulador de crédito con tasa personalizada",
  "El cliente no sabe qué tasa le darán hasta radicar la solicitud, y muchos abandonan el proceso.",
  "Mostrar en la web un simulador con la tasa preaprobada para el cliente según su perfil, antes de solicitar.",
  2, 0, 0, u=(0, 2, None, 3), c=(3, 2, 0, None))
S("Corresponsales con pago de servicios ampliado",
  "En municipios pequeños los clientes viajan a la cabecera para pagar servicios que el corresponsal no recibe.",
  "Ampliar el catálogo de pagos en corresponsales bancarios con los principales convenios regionales.",
  5, 0, 1, u=(2, 0, None, 1), g=(5, "Recaudo de servicios públicos y convenios", 2))
S("Alertas de fraude con confirmación en un toque",
  "Cuando se bloquea una compra por sospecha de fraude, el cliente se entera en el comercio y debe llamar.",
  "Enviar una notificación con botones «fui yo» / «no fui yo» para desbloquear o bloquear la tarjeta al instante.",
  1, 0, 0, q=(6, 1, 1), g=(1, "Atención de bloqueos preventivos por fraude", 0))
S("Retención de cesantías con educación financiera",
  "Muchos afiliados retiran sus cesantías y se trasladan sin conocer los beneficios de mantenerlas.",
  "Enviar contenido corto de educación financiera y una proyección personalizada antes de cada temporada de retiros.",
  1, 0, 3, c=(5, 5, 0, None))
S("Devolución de saldos a favor sin trámite",
  "Cuando el cliente paga de más su tarjeta, recuperar el saldo a favor exige una carta y varios días.",
  "Permitir trasladar el saldo a favor a la cuenta de ahorros desde la app con un clic.",
  1, 0, 0, u=(3, 1, None, 2), g=(0, "Devolución de saldos a favor", 1))
S("Agenda de citas para asesoría de vivienda",
  "El cliente que quiere un crédito de vivienda va a la oficina y no encuentra un asesor especializado disponible.",
  "Agendar citas con asesores de vivienda por web, presenciales o por videollamada, con recordatorios.",
  2, 0, 1, u=(0, 3, None, 0), c=(4, 1, 0, None))
S("Respuestas sugeridas para asesores de chat",
  "Los asesores de chat tardan en responder porque buscan la información en varios sistemas.",
  "Sugerir respuestas al asesor según la pregunta del cliente, a partir de la base de conocimiento.",
  4, 0, 0, g=(3, "Atención por chat", 0), q=(0, 1, 2))
S("Cancelación digital con encuesta de motivo",
  "El cliente que quiere cancelar una cuenta debe ir a la oficina, y el banco no sabe por qué se va.",
  "Permitir la cancelación por app con una encuesta corta de motivo y una oferta de retención según la respuesta.",
  1, 0, 0, c=(0, 5, 2, None), u=(5, 0, None, 3))
S("Débito automático con aviso previo",
  "Los clientes olvidan pagar el crédito y pagan intereses de mora, lo que genera quejas y reclamos.",
  "Ofrecer débito automático de la cuota con aviso tres días antes, y la opción de cambiar la fecha.",
  1, 0, 0, q=(5, 3, 0), c=(3, 4, 0, None))
S("Biblioteca de videos cortos sobre productos",
  "Los clientes no entienden las condiciones de productos como CDT o fondos y preguntan lo mismo una y otra vez.",
  "Crear videos de un minuto que expliquen cada producto y enlazarlos en la app y en los mensajes de bienvenida.",
  6, 0, 3, u=(0, 2, None, 1), g=(1, "Consultas sobre condiciones de productos", 0))
S("Digitalización de radicación de PQR en oficina",
  "Las PQR en oficina se reciben en papel y se transcriben después, con errores y retrasos.",
  "Radicar las PQR en una tableta en la oficina, con número de caso inmediato para el cliente.",
  0, 0, 0, g=(4, "Radicación de PQR en oficinas", 1), q=(0, 4, 2))
S("Reactivación de cuentas inactivas con beneficio",
  "Hay miles de cuentas de ahorro sin movimientos que el cliente abandonó sin cancelar.",
  "Campaña de reactivación con un beneficio por la primera transacción y un mensaje personalizado.",
  6, 0, 3, c=(0, 5, 3, "Cuenta sin movimientos por 6 meses"))
S("Pagos PSE sin redirecciones confusas",
  "En los pagos PSE el cliente se pierde entre páginas y muchos abandonan el pago a mitad del proceso.",
  "Simplificar el flujo de pago PSE del banco con menos pantallas y mensajes claros de cada paso.",
  2, 0, 0, u=(2, 0, "Hoy: 7 pantallas → Propuesta: 3 pantallas", 3), q=(2, 1, 0))
S("Mesa única para clientes empresariales",
  "Las empresas deben llamar a áreas distintas para cada producto y nadie tiene la visión completa.",
  "Crear un punto único de contacto para clientes empresariales, con un responsable que coordine las solicitudes.",
  3, 2, 1, u=(4, 3, None, 0), c=(7, 1, 0, None))
S("Validación automática de soportes de ingresos",
  "Los analistas revisan a mano los certificados de ingresos de cada solicitud de crédito.",
  "Leer y validar automáticamente los soportes de ingresos con reconocimiento de documentos y reglas de negocio.",
  2, 0, 0, g=(0, "Análisis de solicitudes de crédito de consumo", 1), u=(3, 1, None, 3))
S("Seguimiento del crédito de vivienda paso a paso",
  "El proceso de crédito de vivienda tiene muchos pasos y el cliente no sabe qué sigue ni qué le falta.",
  "Mostrar en la app una línea de tiempo del crédito de vivienda con los pasos, los documentos pendientes y los responsables.",
  1, 0, 0, u=(3, 2, None, 2), q=(0, 2, 3))
S("Bono de permanencia para nómina",
  "Los clientes de nómina se cambian de banco cuando cambian de empleo o les ofrecen otra cuenta.",
  "Dar un bono de permanencia a los clientes de nómina que mantengan la cuenta 12 meses, y facilitar la portabilidad.",
  6, 0, 3, c=(0, 2, 0, None))
S("Pagos de crédito por WhatsApp",
  "Los clientes que no usan la app tienen dificultades para pagar su crédito sin ir a la oficina.",
  "Permitir pagar la cuota del crédito desde WhatsApp con un enlace seguro de pago.",
  4, 0, 0, u=(2, 0, None, 1), g=(2, "Recaudo de cuotas de crédito en caja", 0))
S("Asesoría en pensión antes de los 50",
  "Los afiliados se trasladan de fondo a última hora sin asesoría y luego se quejan de la decisión.",
  "Ofrecer una asesoría personalizada sobre pensión a los afiliados de 45 a 50 años, por videollamada.",
  6, 0, 1, c=(5, 5, 0, None), q=(3, 2, 0))
S("Unificar la clave de todos los canales",
  "El cliente maneja claves distintas para app, web y cajero, las olvida y las bloquea con frecuencia.",
  "Usar una sola clave y la biometría del celular para todos los canales digitales.",
  6, 0, 0, u=(2, 0, None, 2), g=(1, "Atención de bloqueos y olvido de claves", 0))
S("Explicación del rechazo de crédito",
  "Cuando se rechaza una solicitud de crédito el cliente no sabe por qué y se siente maltratado.",
  "Informar el motivo general del rechazo y qué puede hacer para mejorar su perfil, con un plan de acción.",
  6, 0, 3, q=(3, 2, 3), c=(3, 1, 3, None))
S("Robots para conciliaciones de cuentas",
  "Las conciliaciones diarias de cuentas se hacen a mano en hojas de cálculo y toman horas.",
  "Automatizar las conciliaciones con robots de software y dejar al equipo solo las excepciones.",
  7, 3, 0, g=(0, "Conciliación diaria de cuentas", 1))
S("Encuesta de un clic después de cada atención",
  "No sabemos qué tan satisfecho queda el cliente después de cada contacto y nos enteramos solo por las quejas.",
  "Enviar una encuesta de un clic tras cada atención y alertar al líder cuando la calificación sea baja.",
  6, 3, 1, q=(4, 4, 1), u=(4, 2, None, 1))
S("Ampliación de cupo sin papeleo",
  "Pedir un aumento de cupo de la tarjeta exige documentos y varios días de espera.",
  "Ofrecer aumentos de cupo preaprobados en la app, aceptables con un clic.",
  1, 0, 0, c=(2, 2, 0, None), u=(3, 1, "Hoy: 5 días y documentos → Propuesta: inmediato", 3))
S("Seguimiento de devolución de dinero en reclamos",
  "Cuando un reclamo sale a favor, el cliente no sabe cuándo le devuelven el dinero y vuelve a llamar.",
  "Notificar el estado de la devolución y la fecha exacta de abono del dinero.",
  1, 0, 0, q=(0, 4, 3), g=(1, "Consultas de seguimiento a reclamos", 0))
S("Extracto en video para inversiones",
  "Los clientes de inversión no entienden la rentabilidad de su portafolio en el extracto mensual.",
  "Enviar un video corto personalizado que explique la rentabilidad del mes y el comportamiento del portafolio.",
  6, 0, 3, c=(5, 5, 0, None), u=(2, 2, None, 0))
S("Kioscos de autoservicio en oficinas",
  "Trámites simples como actualizar datos ocupan a los asesores de oficina y alargan las filas.",
  "Instalar kioscos de autoservicio para actualizar datos, imprimir certificados y pedir turnos.",
  0, 0, 0, g=(2, "Trámites simples en oficina", 0), u=(3, 0, None, 2))
S("Gestor de quejas para redes sociales",
  "Las quejas en redes sociales se atienden tarde y se vuelven virales antes de resolverse.",
  "Monitorear redes sociales y enrutar las quejas a un equipo con respuesta en menos de una hora.",
  7, 0, 0, q=(4, 4, 2))
S("Crédito de libranza 100 % digital",
  "El crédito de libranza exige ir a la oficina y que la empresa firme formatos en papel.",
  "Solicitar y aprobar la libranza en línea, con validación digital de la empresa pagadora.",
  2, 0, 0, u=(3, 1, "Hoy: 3 semanas → Propuesta: 3 días", 3), g=(4, "Originación de créditos de libranza", 1))
S("Recordatorio de vencimiento de CDT",
  "Muchos CDT se renuevan automáticamente sin que el cliente lo sepa y luego reclama por la nueva tasa.",
  "Avisar 10 días antes del vencimiento del CDT con las opciones: renovar, cambiar plazo o retirar.",
  1, 0, 3, q=(3, 1, 0), c=(5, 0, 0, None))
S("Historial de interacciones para el asesor",
  "El cliente tiene que repetir su caso cada vez que habla con un asesor distinto.",
  "Mostrar al asesor el historial de contactos y casos abiertos del cliente en una sola pantalla.",
  6, 0, 0, q=(4, 4, 1), u=(4, 0, None, 2))
S("Tarjeta virtual inmediata al aprobar",
  "Después de aprobada la tarjeta, el cliente espera hasta 10 días para poder usarla.",
  "Entregar una tarjeta virtual en la app al momento de la aprobación para compras en línea.",
  1, 0, 0, u=(1, 0, "Hoy: 10 días → Propuesta: inmediato", 3), c=(2, 2, 0, None))
S("Reducción de llamadas por clave dinámica",
  "Los clientes llaman porque no les llega el código de verificación o les llega tarde.",
  "Mover la clave dinámica a la app con notificación segura y dejar el SMS como respaldo.",
  1, 0, 0, g=(1, "Soporte por clave dinámica y token", 0), q=(2, 1, 0))
S("Programa de reconocimiento para clientes antiguos",
  "Los clientes con muchos años en el banco sienten que reciben menos beneficios que los nuevos.",
  "Crear beneficios por antigüedad, como cuota de manejo reducida y atención preferencial.",
  6, 0, 3, c=(7, 2, 0, None))
S("Formulario único de actualización de datos",
  "Actualizar datos exige formularios distintos por producto y el cliente debe repetirlo.",
  "Un formulario único en la app que actualice los datos en todos los productos del cliente.",
  1, 0, 0, u=(2, 0, None, 2), g=(3, "Actualización de datos de clientes", 1))
S("Diagnóstico financiero para pymes",
  "Las pymes no reciben asesoría y solo ven al banco como el lugar donde piden crédito.",
  "Ofrecer un diagnóstico financiero gratuito con recomendaciones y productos sugeridos.",
  2, 1, 1, c=(7, 5, 0, None), u=(0, 3, None, 0))
S("Bloqueo temporal de tarjeta desde la app",
  "Cuando el cliente no encuentra su tarjeta la cancela por miedo, aunque luego aparezca.",
  "Permitir apagar y encender la tarjeta desde la app, sin cancelarla.",
  1, 0, 0, u=(4, 0, None, 1), g=(1, "Bloqueo y cancelación de tarjetas", 0), q=(6, 1, 0))
S("Lectura automática de cheques en oficina",
  "La consignación de cheques se digita a mano y hay errores en los valores y cuentas.",
  "Leer los cheques con escáneres y reconocimiento de caracteres para eliminar la digitación.",
  0, 2, 0, g=(3, "Consignación de cheques", 1))
S("Precancelación de créditos sin llamadas",
  "Para saber cuánto debe para pagar su crédito el cliente debe llamar y esperar un correo.",
  "Mostrar en la app el valor para pagar el crédito hoy y permitir el pago total en línea.",
  1, 0, 0, u=(5, 0, None, 2), g=(1, "Consultas de saldo para precancelación", 0))
S("Alertas de consumo inusual",
  "Los clientes se enteran de cargos extraños cuando llega el extracto, semanas después.",
  "Notificar compras inusuales por monto, ciudad o comercio en el momento en que ocurren.",
  1, 0, 0, q=(6, 1, 0))
S("Guía de documentos antes de ir a la oficina",
  "Muchos clientes van a la oficina y no pueden hacer su trámite porque les falta un documento.",
  "Publicar una lista de documentos por trámite y enviarla por WhatsApp cuando el cliente agenda su visita.",
  4, 0, 3, q=(3, 2, 0), u=(3, 2, None, 2))
S("Pago de impuestos desde la app",
  "Los clientes pagan sus impuestos en otras entidades porque el banco no ofrece el servicio en la app.",
  "Habilitar el pago de impuestos nacionales y municipales desde la app con recordatorios de fechas.",
  1, 0, 0, c=(0, 2, 0, None), u=(2, 0, None, 1))
S("Cobranza preventiva con mensajes amables",
  "Los mensajes de cobro son agresivos y generan quejas incluso de clientes que solo olvidaron pagar.",
  "Cambiar el tono de los mensajes preventivos y ofrecer el enlace de pago en el mismo mensaje.",
  6, 0, 3, q=(4, 3, 0), c=(3, 1, 1, "Cuota con fecha de pago en los próximos 3 días"))
S("Onboarding guiado para nuevos clientes",
  "Los clientes nuevos no activan la app ni sus productos en el primer mes y terminan sin usarlos.",
  "Acompañar el primer mes con mensajes guiados y retos simples para activar los productos.",
  1, 0, 3, c=(7, 5, 0, None), u=(1, 2, None, 3))
S("Desembolso inmediato de crédito preaprobado",
  "Aunque el crédito está preaprobado, el desembolso tarda dos días por revisiones manuales.",
  "Desembolsar al instante los créditos preaprobados aceptados en la app.",
  1, 0, 0, u=(3, 0, "Hoy: 2 días → Propuesta: 5 minutos", 3), g=(0, "Desembolso de créditos preaprobados", 1))
S("Mesa de ayuda digital para adultos mayores",
  "Los adultos mayores no saben usar la app y dependen de familiares o de ir a la oficina.",
  "Línea de ayuda con asesores especializados que guían paso a paso por videollamada.",
  3, 0, 2, u=(2, 3, None, 1), q=(2, 1, 1))
S("Cero papel en contratos de productos",
  "Cada producto genera contratos impresos que se archivan en bodegas.",
  "Firmar y archivar todos los contratos en formato digital, con copia enviada al correo del cliente.",
  6, 3, 0, g=(4, "Archivo de contratos y documentos", 3))
S("Explicación clara de seguros incluidos",
  "Los clientes reclaman cobros de seguros que no recuerdan haber aceptado.",
  "Confirmar en un mensaje sencillo cada seguro contratado, con su valor y cómo cancelarlo.",
  6, 0, 3, q=(1, 0, 0), c=(6, 0, 0, None))
S("Priorizar llamadas según urgencia",
  "Casos urgentes como fraude esperan en la misma cola que consultas simples.",
  "Clasificar las llamadas al inicio según el motivo y dar prioridad a fraude y bloqueos.",
  3, 0, 1, q=(6, 4, 2), g=(3, "Enrutamiento de llamadas", 0))
S("Portal de proveedores con autogestión",
  "Los proveedores llaman para saber el estado de sus pagos y ocupan al área de cuentas por pagar.",
  "Portal web para que los proveedores consulten facturas, pagos y certificados.",
  2, 2, 0, g=(2, "Consultas de proveedores sobre pagos", 1))
S("Respuesta en primer contacto para reclamos simples",
  "Reclamos simples como un cobro de cuota de manejo se escalan aunque el asesor podría resolverlos.",
  "Dar al asesor facultades para resolver en la llamada reclamos de bajo valor con reglas claras.",
  3, 0, 1, q=(1, 4, 1), g=(3, "Escalamiento de reclamos de bajo valor", 0))
S("Comparador de productos en la web",
  "El cliente no puede comparar fácilmente tarjetas o cuentas y termina eligiendo mal.",
  "Comparador en la web que recomiende el producto según los hábitos que indique el cliente.",
  2, 0, 0, u=(0, 2, None, 3))
S("Llamada de bienvenida a clientes empresariales",
  "Las empresas nuevas no conocen a su ejecutivo ni los servicios disponibles y usan pocos productos.",
  "Llamada de bienvenida del ejecutivo en la primera semana, con un plan de uso de productos.",
  3, 2, 1, c=(1, 5, 0, None))
S("Automatizar la atención de embargos",
  "Los oficios de embargo llegan en papel y se aplican a mano, con errores y retrasos.",
  "Recibir los oficios en digital, leerlos automáticamente y aplicar los embargos con validación humana final.",
  7, 3, 0, g=(0, "Aplicación de embargos judiciales", 1), q=(1, 1, 0))
S("Mensajes de estado en caídas de la app",
  "Cuando la app falla, los clientes no saben si es su celular o el banco y llaman en masa.",
  "Publicar un aviso de estado en la app y en redes cuando haya fallas, con hora estimada de solución.",
  1, 0, 3, q=(2, 1, 3), g=(1, "Atención de llamadas durante incidentes", 0))
S("Puntos que no se vencen",
  "Los clientes pierden sus puntos de la tarjeta porque se vencen sin aviso y se molestan.",
  "Eliminar el vencimiento de puntos o avisar con 30 días de anticipación y sugerir cómo usarlos.",
  1, 0, 3, c=(2, 0, 0, None), q=(5, 1, 0))
S("Firma de pagarés en la app",
  "Para desembolsar un crédito el cliente debe firmar pagarés en papel en la oficina.",
  "Firma electrónica de pagarés desde la app con validación biométrica.",
  1, 0, 0, u=(3, 0, None, 3), g=(4, "Firma y custodia de pagarés", 1))
S("Ruta de atención para víctimas de fraude",
  "Las víctimas de fraude pasan por varias áreas y repiten su historia muchas veces.",
  "Un acompañante único para cada caso de fraude, desde el reporte hasta la respuesta final.",
  6, 0, 1, q=(6, 4, 1), c=(7, 1, 3, None))
S("Pago con código QR en comercios",
  "Los clientes sin tarjeta física no pueden pagar en comercios pequeños.",
  "Pago con código QR desde la app en comercios afiliados, con abono inmediato al comercio.",
  1, 3, 0, u=(2, 0, None, 1), c=(0, 2, 0, None))
S("Cita previa para trámites de pensión",
  "Los afiliados esperan horas en las oficinas para trámites de pensión que requieren un especialista.",
  "Agendar cita con un especialista de pensión, con lista de documentos y recordatorio.",
  2, 0, 1, u=(3, 3, "Hoy: 3 horas de espera → Propuesta: cita a la hora exacta", 1), q=(0, 2, 2))
S("Tablero de quejas para líderes",
  "Los líderes de cada área no ven a tiempo las quejas que generan sus procesos.",
  "Tablero semanal con las quejas por proceso y su causa, con metas de reducción por área.",
  7, 3, 1, q=(0, 4, 0))
S("Paquete de bienvenida para jóvenes",
  "Los jóvenes abren la cuenta por una promoción y la abandonan pocos meses después.",
  "Paquete para jóvenes con cuenta sin cuota de manejo, metas de ahorro y beneficios en entretenimiento.",
  1, 0, 3, c=(0, 2, 0, None), u=(0, 2, None, 0))
S("Recaudo empresarial con conciliación automática",
  "Las empresas concilian a mano los pagos de sus clientes porque el reporte del banco no trae la referencia.",
  "Entregar el reporte de recaudo con referencias y conciliación automática en el portal empresarial.",
  2, 2, 0, g=(3, "Conciliación de recaudos empresariales", 1), c=(1, 3, 0, None))
S("Validación de identidad sin fotocopia de cédula",
  "En varios trámites aún se pide fotocopia de la cédula, que el cliente debe sacar por su cuenta.",
  "Validar la identidad con la cédula digital o biometría y eliminar las fotocopias.",
  0, 0, 1, u=(3, 1, None, 2), g=(4, "Gestión documental de trámites", 3))
S("Seguimiento de envío de tarjetas",
  "El cliente no sabe dónde está su tarjeta nueva y llama varias veces para preguntar.",
  "Mostrar en la app el seguimiento del envío de la tarjeta con la empresa de mensajería.",
  1, 0, 0, g=(1, "Consultas por entrega de tarjetas", 0), q=(0, 0, 3))
S("Ofertas personalizadas según el momento de vida",
  "Las ofertas que recibe el cliente no tienen relación con su situación, y las ignora.",
  "Usar los datos del cliente para ofrecer productos según su momento de vida: primer empleo, vivienda, hijos o retiro.",
  6, 0, 0, c=(7, 5, 0, None), u=(0, 2, None, 0))
S("Consolidar comunicaciones al cliente",
  "El cliente recibe muchos mensajes del banco por distintos canales y deja de leerlos.",
  "Unificar las comunicaciones en un buzón dentro de la app y limitar el número de mensajes por semana.",
  1, 0, 3, u=(2, 2, None, 1), q=(3, 1, 0))
S("Reducir reprocesos en la apertura de cuentas",
  "El 20 % de las aperturas de cuenta se devuelven por errores de diligenciamiento.",
  "Validar los datos en línea mientras se diligencia la apertura para evitar devoluciones.",
  0, 0, 0, g=(3, "Apertura de cuentas de ahorro", 1), u=(1, 0, None, 3))
S("Atención por videollamada en zonas rurales",
  "En zonas rurales no hay asesores especializados y el cliente debe viajar a la ciudad.",
  "Habilitar videollamadas con asesores especializados desde corresponsales y oficinas pequeñas.",
  5, 0, 0, u=(3, 3, None, 1), c=(7, 1, 0, None))
S("Compras a cuotas desde la app",
  "El cliente quiere cambiar el número de cuotas de una compra y debe llamar a la línea.",
  "Permitir cambiar las cuotas de una compra desde la app, mostrando el efecto en intereses.",
  1, 0, 0, u=(2, 0, None, 2), g=(2, "Cambio de cuotas de compras con tarjeta", 0))
S("Protocolo para devoluciones de dinero a herederos",
  "Los herederos de un cliente fallecido enfrentan trámites largos y confusos para reclamar los recursos.",
  "Un protocolo claro con un asesor único, lista de documentos y tiempos de respuesta conocidos.",
  0, 0, 1, q=(0, 2, 3), u=(3, 3, None, 2))
S("Mantenimiento predictivo de cajeros",
  "Los cajeros fuera de servicio generan quejas y obligan a los clientes a buscar otro punto.",
  "Predecir fallas de los cajeros con sus datos de operación y programar el mantenimiento antes de que fallen.",
  5, 0, 0, q=(2, 1, 0), g=(5, "Mantenimiento de la red de cajeros", 2))
S("Programa de referidos con beneficio para ambos",
  "Captamos pocos clientes nuevos por recomendación aunque los clientes actuales están satisfechos.",
  "Programa de referidos con un beneficio para quien recomienda y para el nuevo cliente.",
  1, 0, 3, c=(7, 2, 0, None))
S("Aviso de cambios en tasas y tarifas",
  "Los clientes se enteran de cambios en tasas y tarifas cuando ya les cobraron.",
  "Notificar con anticipación los cambios de tasas o tarifas, explicando el efecto en su caso.",
  6, 0, 3, q=(3, 3, 0), c=(7, 0, 0, None))
S("Solicitud de crédito empresarial en línea",
  "Las empresas entregan carpetas físicas de documentos para solicitar crédito y esperan semanas.",
  "Solicitud en línea con carga de estados financieros y respuesta preliminar en 48 horas.",
  2, 2, 0, u=(3, 1, "Hoy: 3 semanas → Propuesta: 48 horas", 3), g=(4, "Radicación de créditos empresariales", 1))
S("Formación de asesores en productos de inversión",
  "Los asesores de oficina no explican bien los productos de inversión y los clientes los rechazan.",
  "Certificar a los asesores en productos de inversión con un programa corto y práctico.",
  0, 0, 2, c=(5, 1, 0, None), u=(0, 3, None, 0))
S("Devolución automática de comisiones por fallas",
  "Cuando una transacción falla igual se cobra la comisión y el cliente debe reclamarla.",
  "Detectar transacciones fallidas y devolver la comisión automáticamente.",
  6, 0, 0, q=(1, 1, 0), g=(3, "Reclamos por comisiones de transacciones fallidas", 1))
S("Botón de ayuda contextual en la app",
  "Cuando el cliente se atasca en la app no encuentra ayuda y abandona o llama.",
  "Botón de ayuda en cada pantalla que explique el paso o conecte con un asesor por chat.",
  1, 0, 0, u=(2, 2, None, 3), g=(1, "Soporte de uso de la app", 0))
S("Cuenta de ahorro programado para metas",
  "Los clientes retiran su ahorro con facilidad y no logran sus metas.",
  "Cuenta de ahorro programado por metas, con débito automático y beneficio por cumplir.",
  1, 0, 0, c=(0, 5, 0, None), u=(0, 2, None, 0))
S("Gestión de quejas por correspondencia certificada",
  "Las respuestas a quejas se envían por correo certificado y muchas se devuelven por dirección errada.",
  "Enviar las respuestas por canales digitales verificados y dejar el físico solo cuando el cliente lo pida.",
  7, 0, 1, g=(4, "Envío de respuestas a PQR", 2), q=(0, 4, 2))
S("Renovación digital de seguros",
  "La renovación de seguros exige llamadas y formularios, y muchos clientes dejan vencer la póliza.",
  "Renovar los seguros desde la app con un clic, con aviso previo y comparación de coberturas.",
  1, 0, 0, c=(6, 3, 0, None), u=(5, 0, None, 3))
S("Detección de quejas repetidas",
  "Un mismo cliente se queja varias veces por el mismo problema sin que se resuelva de fondo.",
  "Identificar quejas repetidas y asignarlas a un responsable que resuelva la causa raíz.",
  7, 0, 1, q=(4, 4, 1), c=(7, 4, 1, "Más de dos quejas del mismo cliente en 90 días"))
S("Traslado de recursos entre entidades del Grupo",
  "Mover dinero entre entidades del Grupo tarda como si fueran bancos distintos.",
  "Transferencias inmediatas y sin costo entre las entidades del Grupo.",
  1, 0, 0, u=(2, 0, None, 1), c=(7, 2, 0, None))

from semillas_extra import cargar  # noqa: E402
cargar(S, SIM, A, I)

CUENTA = {"normal": 135, "similar": 75, "ambiciosa": 60, "inconsistente": 30}
assert {c: sum(s["cat"] == c for s in SEEDS) for c in CUENTA} == CUENTA, {c: sum(s["cat"] == c for s in SEEDS) for c in CUENTA}
assert len({s["titulo"] for s in SEEDS}) == len(SEEDS), "Hay títulos repetidos"

NOMBRES = ["Ana", "Carlos", "Diana", "Andrés", "Laura", "Juan", "Paola", "Felipe", "Catalina", "Santiago", "Valentina", "Sebastián", "Marcela", "Camilo", "Natalia", "Julián", "Carolina", "Mauricio", "Daniela", "Alejandro", "Luisa", "Óscar", "Juliana", "Ricardo", "Mónica", "Esteban", "Adriana", "Hernán", "Lorena", "David"]
APELLIDOS = ["Gómez", "Rodríguez", "Martínez", "López", "García", "Hernández", "Pérez", "Sánchez", "Ramírez", "Torres", "Díaz", "Vargas", "Moreno", "Rojas", "Castro", "Ortiz", "Jiménez", "Suárez", "Mejía", "Cárdenas", "Restrepo", "Ospina", "Quintero", "Salazar"]
AREA_POR_CANAL = {0: 0, 1: 2, 2: 2, 3: 1, 4: 1, 5: 3, 6: 4, 7: 3}
HERRAMIENTAS = ["App del banco", "Banca web", "Plataforma de notificaciones", "CRM de servicio", "Sistema de gestión de PQR", "Plataforma de firma electrónica", "Motor de reglas de crédito", "Plataforma de chat y WhatsApp", "Core bancario", "Robots de automatización de procesos"]
CARGOS = {
    "Oficinas": ["Asesor comercial", "Director de oficina", "Gerente de oficina", "Cajero principal"],
    "Contact center": ["Asesor de servicio", "Supervisor de contact center", "Coordinador de calidad", "Analista de experiencia del cliente"],
    "Canales digitales": ["Product owner", "Diseñador de experiencia", "Analista de canales digitales", "Gerente de canales digitales"],
    "Operaciones": ["Analista de operaciones", "Coordinador de back office", "Jefe de procesos", "Especialista en automatización"],
    "Producto y mercadeo": ["Gerente de producto", "Analista de mercadeo", "Especialista en fidelización", "Director de segmento"],
    "Tecnología": ["Arquitecto de soluciones", "Ingeniero de desarrollo", "Líder técnico", "Analista de datos"],
    "Otra": ["Analista de riesgos", "Abogado", "Analista financiero", "Profesional de talento humano"],
}
TODOS_CARGOS = [c for cs in CARGOS.values() for c in cs]
REC = ["No aplica", "Única vez", "Mensual", "Trimestral", "Semestral", "Anual"]
FUENTES = ["el reporte de PQR del último trimestre", "el tablero del contact center", "la analítica de la app", "el informe de gestión del área", "la encuesta de satisfacción de 2026", "el sistema de gestión de casos"]


def w(options, weights):
    return random.choices(options, weights=weights)[0]


def evidencia(k, imp):
    ev = w(EV, [25, 35, 40] if imp == "Alto" else [15, 30, 55])
    out = {f"{k}_imp": imp, f"{k}_ev": ev}
    if ev.startswith("Sí"):
        n = random.choice([300, 800, 1500, 2500, 4000, 7000, 12000, 20000])
        pct = random.choice([5, 8, 10, 12, 15, 20, 25, 30])
        txt = random.choice([
            f"Cerca de {n:,} casos al mes".replace(",", "."),
            f"Alrededor del {pct} % de los contactos del área",
            f"Unos {n:,} clientes afectados al trimestre".replace(",", "."),
        ])
        out[f"{k}_evt"] = f"{txt}, según {random.choice(FUENTES)}" if ev == "Sí, con fuente" else f"{txt} (estimación del equipo)"
    return out


ENT_GRUPO = {}  # entidades ya usadas en cada grupo de ideas similares


def borrador(i, s):
    canal = s["canal"]
    entidad = w(ENT, [22, 18, 14, 14, 12, 6, 8, 6])
    if s["grupo"]:  # las ideas de un mismo grupo vienen de entidades distintas
        usadas = ENT_GRUPO.setdefault(s["grupo"], set())
        while entidad in usadas:
            entidad = w(ENT, [22, 18, 14, 14, 12, 6, 8, 6])
        usadas.add(entidad)
    area = AREAS[AREA_POR_CANAL[canal]] if random.random() < 0.7 else random.choice(AREAS)
    v = {
        "nombre": f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)} {random.choice(APELLIDOS)}",
        "entidad": entidad, "area": area,
        "titulo": s["titulo"], "problema": s["problema"], "propuesta": s["propuesta"],
        "canal": CANAL[canal], "segmento": SEG[s["seg"]],
    }
    keys = {"q": "quejas", "c": "churn", "u": "ux", "g": "gastos"}
    v["objetivos"] = [keys[k] for k in ("q", "c", "u", "g") if k in s["objs"]]
    if len(v["objetivos"]) > 1:
        v["principal"] = keys[next(iter(s["objs"]))]
    principal = keys[next(iter(s["objs"]))]
    for k, vals in s["objs"].items():
        obj = keys[k]
        imp = w(IMP, [10, 35, 55] if obj == principal else [30, 45, 25])
        if k == "q":
            v.update(q_causa=Q_CAUSA[vals[0]], q_momento=Q_MOM[vals[1]], q_enfoque=Q_ENF[vals[2]], q_frec=w(Q_FREC, [30, 30, 20, 12, 8]))
        elif k == "c":
            v.update(c_prod=C_PROD[vals[0]], c_motivo=C_MOT[vals[1]], c_mom=C_MOM[vals[2]], c_senal=vals[3] or "")
        elif k == "u":
            v.update(u_mom=U_MOM[vals[0]], u_gana=U_GANA[vals[1]], u_antes=vals[2] or "", u_ind=U_IND[vals[3]])
        elif k == "g":
            v.update(g_tipo=G_TIPO[vals[0]], g_proc=vals[1], g_vol=w(G_VOL, [15, 30, 30, 15, 10]), g_rec=G_REC[vals[2]])
        v.update(evidencia(obj, imp))
    mec = s["mec"]
    montos(v, s, area)
    v["mecanismo"] = MEC[mec]
    v["herramienta"] = w(SN, [55, 30, 15])
    if v["herramienta"] == "Sí":
        v["herr_cual"] = random.choice(HERRAMIENTAS)
    tech = mec == 0
    v["sistemas"] = w(["Ninguno", "Uno", "Varios", "No sé"], [5, 45, 40, 10] if tech else [55, 25, 5, 15])
    v["areas"] = w(["Una", "2 o 3", "Más de 3", "No sé"], [20, 50, 20, 10])
    v["tercero"] = w(SN, [30, 55, 15] if tech else [10, 80, 10])
    v["tiempo"] = w(TIEMPO, [10, 35, 35, 12, 8] if tech else [40, 40, 12, 3, 5])
    v["regulatorio"] = w(SN, [8, 75, 17])
    v["similar"] = w(SN, [15, 45, 40])
    v["lider"] = w([*AREAS, "No sé", ""], [10, 10, 18, 14, 12, 14, 2, 10, 10])
    if random.random() < 0.55:
        v["inn_mercado"] = w(["Sí, en otros bancos", "Sí, en otras industrias", "No que yo sepa"], [50, 20, 30])
        v["inn_tipo"] = w(["Mejora de algo que ya tenemos", "Adaptación de algo que existe afuera", "Algo nuevo"], [50, 35, 15])
    if random.random() < 0.45:
        v["col_multi"] = w(["Sí", "No"], [35, 65])
        if v["col_multi"] == "Sí":
            otras = [e for e in ENT[:6] if e != entidad]
            v["col_ent"] = sorted(random.sample(otras, random.randint(1, 3)), key=ENT.index)
    if s["cat"] == "ambiciosa":
        ambiciosa(v, s, principal)
    if s["over"]:
        v.update(s["over"])
    limpiar(v)
    return v


def millones(lo, hi):
    """Monto en pesos, redondeado a un número «de presupuesto» (millones)."""
    m = random.uniform(lo, hi)
    paso = 1 if m < 20 else 5 if m < 200 else 50 if m < 2000 else 500
    return int(round(m / paso) * paso) * 1_000_000


def montos(v, s, area):
    """Participantes, presupuesto y ahorro (preguntas agregadas al formulario)."""
    n = w([1, 2, 3, 4, 5], [35, 30, 20, 10, 5])
    v["n_part"] = str(n)
    gente = [{"nombre": v["nombre"], "cargo": random.choice(CARGOS[area])}]
    while len(gente) < n:
        gente.append({"nombre": f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)} {random.choice(APELLIDOS)}", "cargo": random.choice(TODOS_CARGOS)})
    v["participantes"] = gente
    rango = {0: (50, 1500), 1: (10, 300), 2: (20, 200), 3: (10, 150)}[s["mec"]]
    v["presupuesto"] = millones(*rango) if random.random() < 0.55 else ""
    if random.random() < (0.75 if "g" in s["objs"] else 0.2):
        v["ahorro_rec"] = w(REC[1:], [10, 45, 10, 10, 25])
        tope = {"Única vez": 400, "Mensual": 80, "Trimestral": 200, "Semestral": 300, "Anual": 900}[v["ahorro_rec"]]
        v["ahorro"] = millones(tope / 40, tope)
    else:
        v["ahorro"], v["ahorro_rec"] = "", w(["No aplica", ""], [50, 50])


def ambiciosa(v, s, principal):
    """Impacto alto en todo, la cifra grandiosa como evidencia sin fuente y un plan optimista."""
    for obj in v["objetivos"]:
        v[f"{obj}_imp"] = "Alto"
        if obj == principal:
            v[f"{obj}_ev"], v[f"{obj}_evt"] = "Sí, sin fuente", f"{s['claim']} (estimación propia)"
        else:
            v[f"{obj}_ev"] = w(["Sí, sin fuente", "No tengo una cifra"], [50, 50])
            if v[f"{obj}_ev"].startswith("Sí"):
                v[f"{obj}_evt"] = random.choice(["Impacto enorme en todo el Grupo (estimación propia)",
                                                 "Mejoraría este indicador en más del 90 % (estimación propia)",
                                                 "Beneficiaría a todos los clientes desde el primer mes (estimación propia)"])
    v["tiempo"] = w(TIEMPO[:4], [45, 35, 15, 5])
    v["areas"] = w(["Una", "2 o 3", "Más de 3", "No sé"], [15, 25, 50, 10])
    v["sistemas"] = w(["Uno", "Varios", "No sé"], [15, 55, 30])
    v["regulatorio"] = w(SN, [30, 30, 40])
    v["tercero"] = w(SN, [40, 30, 30])
    v["inn_mercado"] = w(["Sí, en otros bancos", "Sí, en otras industrias", "No que yo sepa"], [10, 25, 65])
    v["inn_tipo"] = "Algo nuevo"
    # Montos irreales: presupuesto ínfimo para el alcance, astronómico o ausente; ahorro desmedido.
    v["presupuesto"] = w([millones(5, 30), millones(50_000, 500_000), ""], [40, 30, 30])
    v["ahorro"], v["ahorro_rec"] = millones(10_000, 200_000), w(["Mensual", "Anual"], [60, 40])


def limpiar(v):
    """Quita respuestas que el formulario oculta según otras respuestas (y completa las que exige)."""
    for obj in ("quejas", "churn", "ux", "gastos"):
        ev = v.get(f"{obj}_ev", "")
        if not ev.startswith("Sí"):
            v.pop(f"{obj}_evt", None)
        elif not v.get(f"{obj}_evt"):
            v[f"{obj}_evt"] = "Estimación del equipo"
    if v.get("herramienta") != "Sí":
        v.pop("herr_cual", None)
    if v.get("col_multi") != "Sí":
        v.pop("col_ent", None)


pares = [(borrador(i, s), s) for i, s in enumerate(SEEDS)]
random.shuffle(pares)  # que el orden de carga no delate la categoría
borradores = [b for b, _ in pares]
out = Path(__file__).with_name("borradores-dummy.json")
out.write_text(json.dumps(borradores, ensure_ascii=False, indent=1), encoding="utf-8")

import csv  # noqa: E402
etq = Path(__file__).with_name("etiquetas-dummy.csv")
with etq.open("w", encoding="utf-8-sig", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["n", "titulo", "categoria", "grupo_similar", "detalle", "entidad", "nombre"])
    for n, (b, s) in enumerate(pares, 1):
        wr.writerow([n, b["titulo"], s["cat"], s["grupo"], s["detalle"], b["entidad"], b["nombre"]])
print(f"{len(borradores)} borradores → {out}\netiquetas → {etq}")
