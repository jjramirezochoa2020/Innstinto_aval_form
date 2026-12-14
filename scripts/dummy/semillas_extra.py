"""Semillas adicionales para el lote dummy de 300 ideas: normales, muy similares, ambiciosas e inconsistentes.

Índices de opciones (ver generar_borradores.py):
canal 0 Oficina · 1 App · 2 Web · 3 Contact center · 4 Chat/WhatsApp · 5 Cajero/corresponsal · 6 Todos · 7 Otro
seg 0 Personas · 1 Pymes · 2 Empresas · 3 Todos         mec 0 Tecnología · 1 Proceso · 2 Capacitación · 3 Comunicación
q=(causa, momento, enfoque) · c=(producto, motivo, momento, señal|None) · u=(momento, ganancia, antes|None, indicador) · g=(tipo, proceso, recurso)
"""


def cargar(S, SIM, A, I):
    # ============================================================ 35 normales
    S("Aviso de abono de nómina",
      "El cliente revisa varias veces la app o llama para saber si ya le consignaron el salario.",
      "Enviar una notificación en el momento en que entra el abono de nómina, con el valor recibido.",
      1, 0, 0, g=(1, "Consultas de saldo en días de pago", 0), u=(2, 2, None, 1))
    S("Cambio de fecha de pago de la tarjeta",
      "La fecha de pago de la tarjeta no coincide con la fecha en que el cliente recibe su salario y se atrasa.",
      "Permitir que el cliente elija la fecha de pago de la tarjeta desde la app, una vez al año.",
      1, 0, 0, q=(5, 3, 0), c=(2, 5, 0, None))
    S("Asistente de voz para consultas simples en la línea",
      "Consultas simples como saldo o fecha de pago esperan en la misma cola que los casos complejos.",
      "Un asistente de voz que resuelva saldo, fecha de pago y estado de solicitudes sin pasar a un asesor.",
      3, 0, 0, g=(1, "Atención de consultas simples en la línea", 0), u=(4, 4, None, 2))
    S("Mapa de cajeros con efectivo disponible",
      "El cliente llega al cajero y no tiene efectivo o está fuera de servicio.",
      "Mostrar en la app los cajeros cercanos con su estado y disponibilidad de efectivo.",
      1, 0, 0, q=(2, 1, 0), u=(2, 2, None, 1))
    S("Retiro sin tarjeta con código",
      "Quien olvida la tarjeta no puede retirar dinero aunque tenga el celular.",
      "Generar en la app un código temporal para retirar en cajeros y corresponsales sin tarjeta.",
      5, 0, 0, u=(2, 0, None, 1))
    S("Extractos solo digitales",
      "Miles de extractos físicos se devuelven por dirección desactualizada y generan reclamos.",
      "Enviar los extractos solo por correo y app, y dejar el papel únicamente a quien lo pida.",
      6, 0, 1, g=(4, "Envío de extractos físicos", 3), q=(3, 3, 3))
    S("Paz y salvo automático al terminar el crédito",
      "Al pagar la última cuota, el cliente debe pedir el paz y salvo y esperar varios días.",
      "Enviar el paz y salvo automáticamente cuando se pague la última cuota.",
      6, 0, 0, u=(5, 0, None, 2), g=(0, "Expedición de paz y salvos", 1))
    S("Levantamiento de prenda de vehículo en línea",
      "Levantar la prenda del vehículo pagado exige ir a la oficina y llevar documentos.",
      "Gestionar el levantamiento de la prenda en línea, con el documento firmado digitalmente.",
      2, 0, 0, u=(5, 1, None, 2), g=(4, "Levantamiento de prendas de vehículo", 1))
    S("Afiliación digital a pensión voluntaria",
      "Afiliarse a pensión voluntaria requiere formularios en papel y una cita con un asesor.",
      "Afiliación 100 % digital con perfil de riesgo y elección del portafolio en la app.",
      1, 0, 0, u=(1, 1, None, 3), c=(5, 3, 0, None))
    S("Alerta de saldo bajo",
      "Al cliente le rechazan pagos o débitos automáticos por saldo insuficiente sin aviso previo.",
      "Avisar cuando el saldo baje de un valor que el cliente elige.",
      1, 0, 0, q=(1, 1, 0))
    S("Campaña contra la suplantación por llamadas",
      "Muchos clientes entregan sus claves a delincuentes que se hacen pasar por el banco.",
      "Campaña educativa con ejemplos reales de suplantación y un mensaje claro: el banco nunca pide claves.",
      6, 0, 3, q=(6, 1, 0))
    S("Gestión de disputas de compras internacionales",
      "Disputar una compra internacional no reconocida toma semanas y el cliente no sabe cómo va.",
      "Formulario de disputa en la app con seguimiento en línea y abono provisional mientras se resuelve.",
      1, 0, 1, q=(1, 4, 2), g=(3, "Gestión de disputas con franquicias", 1))
    S("Comprobante de transferencia con código de verificación",
      "Los comercios no aceptan los pantallazos de transferencias porque pueden ser falsos.",
      "Comprobante descargable con un código que cualquier persona puede verificar en la web del banco.",
      1, 0, 0, u=(2, 2, None, 1), q=(6, 1, 0))
    S("Alivio de cuotas en emergencias",
      "Ante una calamidad, el cliente no sabe a quién pedir un periodo de gracia y termina en mora.",
      "Solicitud de alivio de cuotas en la app, con requisitos y respuesta en 48 horas.",
      1, 0, 1, c=(3, 4, 1, "Reporte de calamidad o incapacidad del cliente"), q=(5, 3, 0))
    S("Actualización de datos con fuentes oficiales",
      "Los datos de contacto de muchos clientes están desactualizados y no reciben avisos importantes.",
      "Validar y actualizar los datos con fuentes oficiales autorizadas por el cliente.",
      6, 0, 0, g=(3, "Gestión de datos de contacto de clientes", 1))
    S("Capacitación a corresponsales bancarios",
      "En los corresponsales no saben resolver dudas básicas y mandan al cliente a la oficina.",
      "Capacitación corta y material de consulta rápida para los operadores de corresponsales.",
      5, 0, 2, u=(2, 2, None, 1), q=(4, 1, 1))
    S("Panel de gastos por categoría",
      "El cliente no sabe en qué se le va el dinero y le cuesta ahorrar.",
      "Clasificar los gastos por categoría en la app con un resumen mensual.",
      1, 0, 0, u=(2, 2, None, 0), c=(0, 5, 0, None))
    S("Pago de nómina para pymes en el portal",
      "Las pymes pagan la nómina con archivos manuales que generan errores y devoluciones.",
      "Módulo de nómina en el portal empresarial con validación de cuentas antes de pagar.",
      2, 1, 0, g=(3, "Pago de nómina de pymes", 1), u=(2, 0, None, 2))
    S("Inscripción inmediata de cuentas destino",
      "Al inscribir una cuenta nueva el cliente debe esperar 24 horas para transferir.",
      "Inscripción inmediata con validación biométrica en lugar de la espera.",
      1, 0, 0, u=(2, 0, "Hoy: 24 horas → Propuesta: inmediato", 2), q=(0, 1, 2))
    S("Plantillas de respuesta a reclamos en lenguaje claro",
      "Las respuestas a reclamos son largas y técnicas, y el cliente vuelve a reclamar porque no las entiende.",
      "Plantillas de respuesta en lenguaje claro, revisadas por jurídica.",
      7, 0, 3, q=(3, 4, 3))
    S("Proyección del crédito de vivienda",
      "El cliente no entiende cuánto le falta por pagar del crédito de vivienda ni el efecto de abonar.",
      "Mostrar en la app la proyección del crédito y simular abonos a capital.",
      1, 0, 0, u=(2, 2, None, 1), c=(4, 2, 0, None))
    S("Tasa preferencial para renovar CDT",
      "Al vencer el CDT, muchos clientes se llevan el dinero a otro banco con mejor tasa.",
      "Ofrecer una tasa preferencial de renovación a clientes con buen historial.",
      6, 0, 1, c=(5, 0, 2, "CDT a 15 días del vencimiento"))
    S("Abono más rápido de cheques",
      "Los cheques de otros bancos tardan días en hacerse efectivos y el cliente reclama.",
      "Canje digital de cheques para reducir el tiempo de abono.",
      0, 2, 0, q=(0, 1, 2), g=(0, "Canje de cheques", 1))
    S("Atención prioritaria para personas con discapacidad",
      "Las personas con discapacidad esperan igual que todos y no encuentran ayudas en los canales.",
      "Turno prioritario, intérprete de lengua de señas por video y app compatible con lectores de pantalla.",
      6, 0, 1, u=(3, 3, None, 1))
    S("Simulador de compra de cartera",
      "Los clientes con deudas en otros bancos no saben cuánto ahorrarían trasladándolas.",
      "Simulador que muestre el ahorro de trasladar la deuda y permita solicitarlo en línea.",
      2, 0, 0, c=(3, 2, 0, None), u=(0, 2, None, 3))
    S("Oferta de regreso a clientes que cancelaron la tarjeta",
      "Los clientes que cancelan la tarjeta no vuelven a ser contactados.",
      "Oferta de regreso a los tres meses, ajustada al motivo de cancelación.",
      6, 0, 3, c=(2, 0, 3, None))
    S("Encuesta de salida en cancelaciones en oficina",
      "No sabemos por qué cancelan los clientes que lo hacen en la oficina.",
      "Encuesta corta en tableta antes de cerrar el producto, con alerta al líder comercial.",
      0, 0, 1, c=(7, 6, 2, None))
    S("Solicitud de chequeras en línea",
      "Para pedir una chequera la empresa debe enviar una carta firmada a la oficina.",
      "Solicitud de chequeras en el portal empresarial con entrega en la dirección registrada.",
      2, 2, 0, g=(2, "Solicitud de chequeras", 1))
    S("Cartas de saldo para auditorías automáticas",
      "Las empresas piden cartas de saldo para sus auditorías y se elaboran a mano.",
      "Generar las cartas de saldo en el portal con firma digital.",
      2, 2, 0, g=(0, "Certificaciones de saldo para auditorías", 1))
    S("Un solo número de atención",
      "Hay muchos números de atención y el cliente no sabe a cuál llamar.",
      "Un único número con menú claro que dirige a la línea correcta.",
      3, 0, 1, u=(4, 2, None, 2), q=(3, 1, 1))
    S("Confirmación de transacciones por WhatsApp",
      "Los clientes no ven las notificaciones de la app y se enteran tarde de sus transacciones.",
      "Enviar la confirmación de transacciones por WhatsApp a quien lo autorice.",
      4, 0, 0, u=(2, 2, None, 1), q=(6, 1, 0))
    S("Crédito rotativo con renovación automática para pymes",
      "Las pymes deben repetir todo el estudio de crédito cada año para renovar su cupo.",
      "Renovar automáticamente el cupo rotativo a pymes con buen comportamiento.",
      2, 1, 1, c=(3, 2, 0, None), g=(0, "Renovación de cupos de crédito pyme", 1))
    S("Remesas internacionales en la app",
      "Quien recibe dinero del exterior debe ir a una casa de cambios a cobrarlo.",
      "Recibir remesas directamente en la cuenta y verlas en la app.",
      1, 0, 0, u=(2, 0, None, 1), c=(0, 2, 0, None))
    S("Cita virtual con el gerente de la oficina",
      "Los clientes con casos complejos no logran hablar con el gerente de la oficina.",
      "Agendar una cita virtual con el gerente para casos que no se resolvieron en primer contacto.",
      2, 0, 1, q=(4, 4, 1))
    S("Biblioteca de respuestas para asesores de oficina",
      "Cada asesor responde distinto la misma pregunta y el cliente recibe información contradictoria.",
      "Base de respuestas oficial y actualizada, consultable desde el puesto del asesor.",
      0, 0, 2, q=(3, 2, 1), g=(3, "Atención de consultas en oficina", 0))

    # ============================================================ 25 grupos × 3 ideas muy similares
    SIM(1, dict(u=(4, 4, None, 2), g=(1, "Consultas frecuentes en la línea", 0)), [
        ("Asistente virtual con IA en la app",
         "Los clientes no encuentran respuesta a sus dudas en la app y terminan llamando.",
         "Incluir en la app un asistente con inteligencia artificial que responda las preguntas frecuentes.", 1, 0, 0),
        ("Chat inteligente para resolver dudas",
         "Las dudas simples de los clientes terminan en llamadas al contact center.",
         "Un chat con inteligencia artificial dentro de la app que responda las dudas más comunes.", 1, 0, 0),
        ("Bot de preguntas frecuentes en la aplicación",
         "Los usuarios de la app llaman para preguntas que podrían resolverse solos.",
         "Bot conversacional en la aplicación entrenado con las preguntas frecuentes del banco.", 1, 3, 0)])
    SIM(2, dict(u=(2, 0, None, 2)), [
        ("Pago de facturas con foto",
         "Pagar facturas en la app obliga a digitar referencias largas y hay errores.",
         "Pagar facturas tomando una foto del código de barras desde la app.", 1, 0, 0),
        ("Escanear facturas para pagarlas",
         "Digitar la referencia de pago de cada factura es lento y se presta para errores.",
         "Usar la cámara del celular para leer el código de la factura y pagarla.", 1, 0, 0),
        ("Lectura de código de barras para pagos",
         "Los clientes se equivocan al escribir la referencia de las facturas que pagan.",
         "Función en la app que lee el código de barras de la factura y llena los datos del pago.", 1, 0, 0)])
    SIM(3, dict(c=(0, 5, 0, None), u=(2, 2, None, 0)), [
        ("Bolsillos de ahorro dentro de la cuenta",
         "Los clientes mezclan su ahorro con el dinero del mes y no logran ahorrar.",
         "Crear bolsillos dentro de la cuenta para separar dinero por meta.", 1, 0, 0),
        ("Sobres virtuales para metas de ahorro",
         "El dinero para ahorrar se gasta porque está en la misma cuenta del día a día.",
         "Permitir sobres virtuales en la cuenta para apartar dinero por objetivo.", 1, 0, 0),
        ("Separar el dinero por metas en la cuenta",
         "Los clientes jóvenes no logran ahorrar porque todo su dinero está junto.",
         "Opción en la app para dividir el saldo en metas con nombre y valor objetivo.", 1, 0, 0)])
    SIM(4, dict(c=(0, 2, 0, None)), [
        ("Adelanto de nómina",
         "Los clientes de nómina recurren a préstamos informales cuando el dinero no les alcanza a fin de mes.",
         "Ofrecer un adelanto de hasta el 30 % del salario, descontado en el siguiente pago.", 1, 0, 1),
        ("Anticipo de salario desde la app",
         "A fin de mes muchos clientes se quedan sin liquidez y acuden a prestamistas informales.",
         "Anticipo de una parte del salario desde la app, que se paga con el siguiente abono de nómina.", 1, 0, 1),
        ("Préstamo pequeño para fin de mes",
         "Los empleados con cuenta de nómina piden dinero prestado a terceros antes del día de pago.",
         "Crédito pequeño a corto plazo que se descuenta automáticamente del próximo salario.", 1, 0, 1)])
    SIM(5, dict(q=(6, 1, 1)), [
        ("Línea exclusiva para reportar fraude",
         "Quien es víctima de fraude espera en la línea general mientras le siguen robando.",
         "Una línea exclusiva para fraude, atendida de inmediato las 24 horas.", 3, 0, 1),
        ("Atención inmediata a víctimas de fraude",
         "Los reportes de fraude esperan turno como cualquier otra llamada.",
         "Canal telefónico dedicado al fraude con atención sin espera.", 3, 0, 1),
        ("Número directo para casos de robo",
         "Cuando le roban la tarjeta, el cliente tarda en comunicarse y aumenta la pérdida.",
         "Número directo y corto solo para robos y fraudes, con bloqueo inmediato de productos.", 3, 3, 1)])
    SIM(6, dict(q=(4, 4, 1), u=(4, 3, None, 0)), [
        ("Llamada de seguimiento después del reclamo",
         "Después de cerrar un reclamo nadie confirma si el cliente quedó satisfecho.",
         "Llamar al cliente una semana después de cerrar su reclamo para confirmar la solución.", 3, 0, 1),
        ("Confirmar con el cliente la solución del reclamo",
         "Cerramos reclamos sin saber si el problema realmente se resolvió.",
         "Contacto de verificación con el cliente antes de dar por cerrado el reclamo.", 3, 0, 1),
        ("Seguimiento posterior a la atención de quejas",
         "Los clientes sienten que su queja se archiva sin que nadie revise si quedaron bien.",
         "Llamada o mensaje de seguimiento días después de resolver cada queja.", 6, 0, 1)])
    SIM(7, dict(u=(3, 0, None, 1), q=(0, 2, 2)), [
        ("Citas en oficina por WhatsApp",
         "Para ser atendido en oficina hay que ir y esperar sin cita.",
         "Agendar citas en la oficina desde WhatsApp, eligiendo día y hora.", 4, 0, 0),
        ("Agendamiento de visitas por chat",
         "Los clientes pierden mañanas enteras esperando turno en la oficina.",
         "Reservar la visita a la oficina por chat de WhatsApp con recordatorio.", 4, 0, 0),
        ("Reserva de turno en oficina vía WhatsApp",
         "No hay forma de reservar atención en oficina y las esperas son largas.",
         "Bot de WhatsApp para reservar turno en la oficina más cercana.", 4, 0, 0)])
    SIM(8, dict(c=(3, 5, 0, None), u=(2, 2, None, 1)), [
        ("Recordatorio de SOAT para clientes con crédito de vehículo",
         "Los clientes con crédito de vehículo olvidan renovar el SOAT y tienen problemas.",
         "Avisar antes del vencimiento del SOAT y ofrecer comprarlo desde la app.", 1, 0, 0),
        ("Alertas de vencimientos del vehículo",
         "Los dueños de vehículos financiados olvidan el SOAT y la revisión técnico-mecánica.",
         "Alertas en la app de vencimientos del vehículo con opción de pago.", 1, 0, 0),
        ("Avisos de SOAT e impuestos vehiculares",
         "Clientes con crédito de vehículo pagan multas por olvidar el SOAT o el impuesto.",
         "Notificaciones previas al vencimiento del SOAT y el impuesto vehicular con enlace de pago.", 1, 0, 0)])
    SIM(9, dict(c=(0, 2, 3, None), u=(1, 0, None, 3)), [
        ("Traslado de nómina en línea",
         "Traer la nómina desde otro banco exige cartas y trámites con la empresa.",
         "Permitir que el cliente traslade su nómina en línea y el banco gestione el cambio con la empresa.", 2, 0, 0),
        ("Portabilidad de nómina digital",
         "Cambiar la cuenta de nómina es tan engorroso que los clientes desisten.",
         "Portabilidad de nómina con un formulario digital y gestión directa con el empleador.", 2, 0, 0),
        ("Cambio de cuenta de nómina sin trámites",
         "El cliente que quiere recibir su salario en el banco debe hacer gestiones con recursos humanos.",
         "Servicio para que el banco haga el cambio de cuenta de nómina por el cliente, en línea.", 1, 0, 1)])
    SIM(10, dict(c=(2, 2, 0, None), u=(1, 1, None, 3)), [
        ("Tarjeta de crédito para independientes",
         "Los trabajadores independientes no pueden certificar ingresos y les niegan la tarjeta.",
         "Aprobar tarjetas a independientes usando sus movimientos de cuenta como prueba de ingresos.", 2, 0, 0),
        ("Crédito para trabajadores informales",
         "Los independientes quedan por fuera porque no tienen certificado laboral.",
         "Usar el historial de movimientos y pagos para dar tarjeta de crédito a independientes.", 2, 0, 0),
        ("Ingresos alternativos para aprobar tarjetas",
         "Muchos clientes con buenos ingresos no califican por no tener empleo formal.",
         "Modelo de aprobación con datos alternativos para independientes.", 2, 0, 0)])
    SIM(11, dict(u=(1, 0, None, 3), g=(4, "Originación de créditos de vehículo", 1)), [
        ("Crédito de vehículo firmado en el concesionario",
         "La compra del carro se demora porque el crédito exige ir a la oficina a firmar.",
         "Firmar todos los documentos del crédito de vehículo de forma digital en el concesionario.", 7, 0, 0),
        ("Firma digital en concesionarios",
         "Los clientes que compran carro deben ir al banco a firmar papeles.",
         "Firma electrónica de pagaré y prenda desde una tableta en el concesionario.", 7, 0, 0),
        ("Crédito de carro sin ir al banco",
         "El trámite del crédito de vehículo se alarga por las firmas en papel.",
         "Proceso digital de firma del crédito de vehículo en el punto de venta.", 7, 0, 0)])
    SIM(12, dict(c=(0, 5, 0, None)), [
        ("Juegos de educación financiera en la app",
         "Los clientes jóvenes no se interesan por aprender a manejar su dinero.",
         "Retos y juegos de educación financiera en la app con premios pequeños.", 1, 0, 3),
        ("Gamificación para aprender finanzas",
         "La educación financiera tradicional es aburrida y nadie la consume.",
         "Lecciones cortas con puntos y medallas dentro de la app del banco.", 1, 0, 3),
        ("Retos de ahorro con recompensas",
         "Los clientes saben que deben ahorrar pero no lo convierten en hábito.",
         "Retos semanales de ahorro y aprendizaje en la app con recompensas.", 1, 0, 3)])
    SIM(13, dict(g=(2, "Soporte de tokens empresariales", 0), q=(2, 1, 1)), [
        ("Desbloqueo de token empresarial en línea",
         "Cuando el token de la empresa se bloquea, deben llamar y esperar al soporte.",
         "Desbloqueo del token desde el portal con validación del administrador de la empresa.", 2, 2, 0),
        ("Autogestión del token para empresas",
         "Los bloqueos de token detienen los pagos de las empresas hasta que soporte responde.",
         "Permitir que el administrador de la empresa desbloquee y reasigne tokens en línea.", 2, 2, 0),
        ("Token empresarial sin llamadas al soporte",
         "El soporte de token empresarial recibe muchas llamadas por bloqueos simples.",
         "Opción de autogestión del token en el portal empresarial.", 2, 1, 0)])
    SIM(14, dict(q=(1, 1, 2), g=(0, "Reclamos por cajeros que no entregan dinero", 1)), [
        ("Reverso automático cuando el cajero no entrega dinero",
         "Si el cajero no entrega el dinero, el cliente debe reclamar y esperar días el reverso.",
         "Detectar con el registro del cajero los retiros fallidos y reversarlos automáticamente.", 5, 0, 0),
        ("Devolución inmediata en retiros fallidos",
         "Los retiros que no entregaron efectivo generan reclamos largos.",
         "Conciliar en línea el cajero y devolver el dinero el mismo día sin que el cliente reclame.", 5, 0, 0),
        ("Retiros fallidos sin reclamo",
         "Cuando el cajero se traba, el cliente pierde su dinero hasta que el reclamo se resuelve.",
         "Reverso automático de retiros no dispensados con aviso al cliente.", 5, 0, 0)])
    SIM(15, dict(u=(2, 2, None, 1)), [
        ("Aviso de cupo disponible después del pago",
         "Después de pagar la tarjeta, el cliente no sabe cuándo se libera el cupo.",
         "Notificar el cupo disponible actualizado cuando se aplica el pago.", 1, 0, 0),
        ("Notificación de cupo liberado",
         "Los clientes intentan comprar y les rechazan porque el pago aún no libera el cupo.",
         "Avisar por la app el momento en que el pago libera el cupo de la tarjeta.", 1, 0, 0),
        ("Cupo de la tarjeta en tiempo real",
         "El cupo disponible tarda en actualizarse y el cliente no sabe cuánto puede gastar.",
         "Mostrar y notificar el cupo actualizado en tiempo real después de cada pago.", 1, 0, 0)])
    SIM(16, dict(c=(5, 5, 0, None), u=(0, 2, None, 0)), [
        ("Proyección de mesada pensional",
         "Los afiliados no saben cuánto recibirán de pensión y se trasladan sin información.",
         "Simulador en la app que proyecta la mesada según los aportes actuales.", 1, 0, 0),
        ("Calculadora de pensión personalizada",
         "El afiliado no tiene idea de su pensión futura hasta que está cerca de retirarse.",
         "Calculadora que estima la pensión con los datos reales del afiliado.", 2, 0, 0),
        ("Simulador de pensión para afiliados",
         "La falta de información sobre la pensión hace que los afiliados tomen malas decisiones.",
         "Herramienta digital para proyectar la pensión y ver el efecto de aportes voluntarios.", 1, 0, 0)])
    SIM(17, dict(u=(5, 0, None, 2), q=(1, 3, 0)), [
        ("Cancelar débitos automáticos desde la app",
         "Para cancelar un débito automático hay que llamar o ir a la oficina.",
         "Ver y cancelar los débitos automáticos inscritos desde la app.", 1, 0, 0),
        ("Gestión de domiciliaciones en línea",
         "Los clientes siguen pagando servicios que ya no usan porque no saben cómo quitar el débito.",
         "Sección en la app para administrar y suspender pagos domiciliados.", 1, 0, 0),
        ("Desinscribir pagos automáticos",
         "Quitar un pago automático es un trámite largo y genera cobros no deseados.",
         "Botón para desinscribir pagos automáticos en la app con efecto inmediato.", 1, 0, 0)])
    SIM(18, dict(q=(5, 3, 0), c=(3, 4, 0, None)), [
        ("Recordatorio de pago por WhatsApp",
         "Los clientes olvidan la fecha de pago del crédito y caen en mora.",
         "Enviar un recordatorio por WhatsApp tres días antes del pago, con enlace para pagar.", 4, 0, 3),
        ("Aviso de fecha de pago en WhatsApp",
         "Muchas moras ocurren por olvido, no por falta de dinero.",
         "Mensaje de WhatsApp antes de la fecha de pago con el valor y el botón de pago.", 4, 0, 3),
        ("Mensajes previos al vencimiento de la cuota",
         "Los clientes no revisan el correo y no ven el aviso de pago.",
         "Recordatorio de cuota por WhatsApp con el valor exacto y opción de pago inmediato.", 4, 0, 3)])
    SIM(19, dict(u=(3, 0, None, 3), c=(3, 2, 0, None)), [
        ("Crédito educativo con pago directo a la universidad",
         "El crédito educativo exige llevar recibos y el desembolso tarda, poniendo en riesgo la matrícula.",
         "Desembolso digital directo a la universidad con el recibo de matrícula cargado en línea.", 2, 0, 0),
        ("Desembolso educativo en línea",
         "Los estudiantes pierden cupos porque el crédito no se desembolsa a tiempo.",
         "Solicitud y desembolso del crédito educativo en línea con giro directo a la institución.", 2, 0, 0),
        ("Matrícula financiada sin papeleo",
         "Financiar la matrícula requiere varios trámites presenciales.",
         "Crédito educativo digital con pago directo a la universidad.", 2, 0, 0)])
    SIM(20, dict(c=(1, 5, 0, None), u=(1, 2, None, 0)), [
        ("Kit de bienvenida digital para pymes",
         "Las pymes nuevas no conocen los servicios del banco y usan solo la cuenta.",
         "Kit digital con guías, videos y un plan de uso de productos para el primer mes.", 2, 1, 3),
        ("Acompañamiento a pymes recién vinculadas",
         "Las pymes recién vinculadas no aprovechan el portal ni los productos.",
         "Guía de bienvenida digital y sesiones cortas para aprender a usar el portal.", 2, 1, 3),
        ("Bienvenida guiada para empresas pequeñas",
         "Después de abrir la cuenta, la pyme queda sola y termina usando otro banco.",
         "Programa de bienvenida con contenidos y contacto de un asesor en las primeras semanas.", 2, 1, 1)])
    SIM(21, dict(g=(0, "Atención de correos de clientes empresariales", 0), q=(0, 2, 2)), [
        ("Clasificación automática de correos empresariales",
         "Los correos de empresas llegan a un buzón general y tardan días en responderse.",
         "Clasificar automáticamente los correos por tema y enrutarlos al equipo correcto.", 7, 2, 0),
        ("Enrutamiento inteligente del buzón empresarial",
         "El buzón de atención empresarial se acumula y los casos urgentes se pierden.",
         "Leer y priorizar automáticamente los correos según el tema y la urgencia.", 7, 2, 0),
        ("Priorizar correos de empresas con IA",
         "Las solicitudes de empresas por correo se atienden en orden de llegada sin importar la urgencia.",
         "Modelo que clasifica los correos por urgencia y tema y los asigna automáticamente.", 7, 2, 0)])
    SIM(22, dict(c=(4, 2, 2, "Solicitud de paz y salvo o de certificado de deuda"), u=(5, 3, None, 0)), [
        ("Retener a quien pide certificado de deuda hipotecaria",
         "El cliente que pide el certificado de deuda casi siempre se lleva el crédito de vivienda a otro banco.",
         "Contactar en 24 horas a quien pide el certificado con una oferta de mejor tasa.", 3, 0, 1),
        ("Contraoferta al trasladar el crédito de vivienda",
         "Perdemos créditos de vivienda porque no hacemos contraoferta cuando el cliente se quiere ir.",
         "Alerta al área comercial cuando se pide el certificado de deuda para hacer una contraoferta.", 3, 0, 1),
        ("Alerta de fuga en créditos hipotecarios",
         "La solicitud del certificado de deuda es una señal clara de traslado que no aprovechamos.",
         "Usar esa solicitud como alerta para ofrecer una mejora de condiciones.", 6, 0, 1)])
    SIM(23, dict(c=(2, 0, 0, None), u=(2, 0, None, 1)), [
        ("Canje de puntos en la app",
         "Para redimir los puntos de la tarjeta hay que llamar y los clientes nunca los usan.",
         "Catálogo de puntos en la app con canje inmediato.", 1, 0, 0),
        ("Redención de puntos digital",
         "Los clientes acumulan puntos que no saben cómo usar.",
         "Mostrar los puntos en la app y permitir redimirlos en compras o abonos.", 1, 0, 0),
        ("Usar los puntos desde el celular",
         "El canje de puntos es tan complicado que el beneficio de la tarjeta se pierde.",
         "Canje de puntos desde la app con opciones claras y sin llamadas.", 1, 0, 0)])
    SIM(24, dict(u=(2, 0, None, 2), q=(2, 1, 0)), [
        ("Modo sencillo de la app para adultos mayores",
         "La app tiene demasiadas opciones y los adultos mayores se confunden.",
         "Un modo simplificado con letra grande y solo las funciones básicas.", 1, 0, 0),
        ("App con letra grande y menos opciones",
         "Los clientes mayores no usan la app porque les parece complicada.",
         "Versión sencilla de la app con botones grandes y pocos pasos.", 1, 0, 0),
        ("Vista simplificada para clientes mayores",
         "Los adultos mayores dependen de sus hijos para usar la app.",
         "Opción de vista simplificada con las cinco operaciones más usadas.", 1, 0, 0)])
    SIM(25, dict(u=(2, 0, None, 2)), [
        ("Transferencias programadas recurrentes",
         "El cliente hace todos los meses las mismas transferencias a mano, como el arriendo.",
         "Programar transferencias recurrentes con fecha y valor desde la app.", 1, 0, 0),
        ("Pagos periódicos automáticos a terceros",
         "Pagar cada mes el arriendo o la mesada de los hijos obliga a repetir la transferencia.",
         "Transferencias automáticas periódicas a cuentas inscritas.", 1, 0, 0),
        ("Programar transferencias mensuales",
         "Los clientes olvidan transferencias que hacen cada mes y quedan mal con terceros.",
         "Función para programar transferencias mensuales con aviso previo.", 1, 0, 0)])

    # ============================================================ 60 ambiciosas / poco realistas
    A("Banco 100 % digital sin oficinas en seis meses",
      "Las oficinas son costosas y los clientes hacen filas.",
      "Cerrar todas las oficinas del Grupo en seis meses y atender solo por canales digitales.",
      6, 3, 0, "Ahorraría el 100 % del costo de oficinas", g=(2, "Atención en oficinas", 4), u=(3, 4, None, 0), q=(0, 2, 2))
    A("Inteligencia artificial que reemplace todos los asesores",
      "Los asesores tardan y se equivocan.",
      "Una IA que atienda el 100 % de las consultas en todos los canales, sin asesores humanos.",
      6, 3, 0, "Eliminaría todas las llamadas y quejas por atención", g=(1, "Toda la atención al cliente", 0), q=(4, 4, 1), u=(4, 4, None, 0))
    A("Nuevo core bancario para todo el Grupo en tres meses",
      "Los sistemas actuales son lentos y antiguos.",
      "Reemplazar el core bancario de todas las entidades del Grupo en un trimestre.",
      6, 3, 0, "Reduciría a cero las fallas tecnológicas", g=(3, "Todos los procesos del banco", 4), q=(2, 1, 0), u=(2, 0, None, 0))
    A("Cero quejas en un año",
      "Recibimos miles de quejas al mes.",
      "Programa de excelencia para llegar a cero quejas en todos los canales en 12 meses.",
      6, 3, 1, "Eliminaría el 100 % de las quejas", q=(7, 4, 0), u=(4, 3, None, 0))
    A("Oficinas en el metaverso",
      "Los jóvenes no van a las oficinas.",
      "Abrir oficinas virtuales en el metaverso donde los clientes sean atendidos por avatares.",
      7, 0, 0, "Atraería a millones de clientes jóvenes", c=(7, 2, 0, None), u=(0, 3, None, 0))
    A("Crédito aprobado en un segundo para todos",
      "Los créditos se demoran en aprobarse.",
      "Aprobar cualquier crédito en un segundo, sin estudio ni historial, a cualquier persona que lo pida.",
      1, 3, 0, "Triplicaría la colocación de crédito", u=(3, 1, "Hoy: 5 días → Propuesta: 1 segundo", 3), c=(3, 2, 0, None))
    A("Una sola app para todo el Grupo en dos meses",
      "Cada entidad tiene su propia app.",
      "Unificar en dos meses todas las apps de las entidades del Grupo en una sola.",
      1, 3, 0, "Duplicaría el uso digital", u=(2, 0, None, 0), g=(3, "Mantenimiento de apps", 4), c=(7, 3, 0, None))
    A("Eliminar todas las comisiones y cuotas de manejo",
      "Los clientes se quejan de las comisiones.",
      "Eliminar todas las comisiones y cuotas de manejo de todos los productos para todos los clientes.",
      6, 3, 1, "Acabaría con las quejas por cobros y con la fuga de clientes", q=(1, 3, 0), c=(7, 0, 0, None))
    A("Blockchain para todas las transacciones",
      "Las transacciones pueden ser manipuladas.",
      "Registrar todas las transacciones del banco en una blockchain propia.",
      6, 3, 0, "Eliminaría el 100 % del fraude", q=(6, 1, 0), g=(3, "Todas las transacciones", 4))
    A("Asesor a domicilio para todos los clientes",
      "A los clientes no les gusta ir a la oficina.",
      "Llevar un asesor a la casa de cualquier cliente que lo solicite, en todo el país.",
      7, 3, 1, "Subiría la satisfacción al 100 %", u=(3, 3, None, 1), c=(7, 1, 0, None))
    A("Predicción perfecta de clientes que se van",
      "No sabemos qué clientes se van a ir.",
      "Un modelo que prediga con 100 % de precisión qué clientes van a cancelar.",
      6, 3, 0, "Retendríamos a todos los clientes", c=(7, 2, 1, "Todas las señales posibles"))
    A("Tarjetas con tasa cero para siempre",
      "Los clientes se van por las tasas.",
      "Ofrecer tasa de interés cero permanente en todas las tarjetas de crédito.",
      6, 0, 1, "Ningún cliente volvería a cancelar su tarjeta", c=(2, 0, 2, None))
    A("Contact center con hologramas",
      "La atención telefónica es impersonal.",
      "Reemplazar el contact center por atención con hologramas en las casas de los clientes.",
      3, 0, 0, "Mejoraría el NPS en 80 puntos", u=(4, 3, None, 0), q=(4, 4, 1))
    A("Moneda digital propia del Grupo",
      "Los clientes pagan comisiones al usar otras redes de pago.",
      "Crear una moneda digital propia del Grupo Aval para todos los pagos.",
      6, 3, 0, "Eliminaría los costos de las redes de pago", g=(5, "Pagos con redes externas", 2), c=(7, 2, 0, None))
    A("Satélites propios para zonas rurales",
      "En zonas rurales no hay conexión.",
      "Lanzar satélites propios para llevar internet y banca a todas las zonas rurales.",
      7, 3, 0, "Bancarizaría a todo el país en un año", u=(0, 4, None, 0), c=(7, 1, 0, None))
    A("Asesor humano personal 24/7 para cada cliente",
      "Los clientes quieren atención personalizada.",
      "Asignar a cada cliente un asesor humano disponible las 24 horas.",
      6, 3, 1, "Satisfacción del 100 %", u=(4, 3, None, 1), c=(7, 1, 0, None), q=(4, 4, 1))
    A("Cero papel en todo el Grupo en un mes",
      "Usamos mucho papel.",
      "Eliminar todo el papel de todas las entidades del Grupo en un mes.",
      6, 3, 1, "Ahorro de miles de millones en un mes", g=(4, "Todos los procesos con papel", 3))
    A("Superapp que reemplace todas las apps del país",
      "Los clientes usan muchas apps distintas.",
      "Una superapp con banca, salud, transporte, comida y entretenimiento que reemplace a todas las demás.",
      1, 3, 0, "Todos los colombianos la usarían a diario", c=(7, 2, 0, None), u=(2, 0, None, 0))
    A("Reconocimiento facial en todo el país",
      "Las tarjetas se pierden y se clonan.",
      "Pagar con la cara en todas las oficinas, cajeros y comercios del país.",
      6, 3, 0, "Eliminaría el fraude con tarjetas", q=(6, 1, 0), u=(2, 0, None, 0))
    A("Duplicar el NPS en tres meses",
      "El NPS está bajo.",
      "Plan de choque para duplicar el NPS de todas las entidades en tres meses.",
      6, 3, 1, "NPS de 90 en tres meses", u=(4, 3, None, 0), q=(4, 4, 1))
    A("Back office automatizado al 100 % en un trimestre",
      "El back office es manual.",
      "Automatizar todos los procesos del back office en tres meses.",
      7, 3, 0, "Eliminaría el 100 % del trabajo manual", g=(0, "Todo el back office", 1))
    A("Respuesta a cualquier reclamo en cinco minutos",
      "Los reclamos tardan semanas.",
      "Garantizar la solución de cualquier reclamo en cinco minutos.",
      6, 3, 1, "Cero reclamos ante la Superintendencia", q=(0, 4, 2), u=(4, 0, None, 0))
    A("Robots humanoides en los cajeros",
      "Los cajeros no ayudan a los clientes.",
      "Poner robots humanoides en cada cajero para atender a los clientes.",
      5, 0, 0, "Atención perfecta en cajeros", u=(2, 3, None, 1))
    A("Un año gratis a quien quiera cancelar",
      "Los clientes cancelan sus productos.",
      "Regalar un año sin ningún costo a todo cliente que pida cancelar.",
      3, 3, 1, "Retención del 100 %", c=(7, 0, 2, None))
    A("Crédito automático con datos de todo el Estado",
      "Nos falta información de los clientes.",
      "Conectar los datos de todas las entidades públicas para ofrecer crédito automático a todo el país.",
      6, 3, 0, "Colocación de crédito diez veces mayor", c=(3, 2, 0, None), u=(0, 1, None, 3))
    A("Asistente que negocia todas las deudas del cliente",
      "Los clientes están sobreendeudados.",
      "Una IA que negocie automáticamente las deudas del cliente con todos sus acreedores del país.",
      1, 0, 0, "Eliminaría la mora en todo el sistema", c=(3, 4, 1, None), q=(5, 3, 0))
    A("Pagos con chip implantado",
      "Las tarjetas y celulares se pierden.",
      "Ofrecer un chip implantable en la mano para pagar.",
      7, 0, 0, "Cero pérdidas de tarjetas", u=(2, 0, None, 0), q=(6, 1, 0))
    A("Reducir a la mitad el gasto operativo con IA",
      "Los gastos operativos son muy altos.",
      "Implementar IA en todos los procesos para reducir el 50 % de los gastos operativos en seis meses.",
      7, 3, 0, "Ahorro del 50 % del gasto operativo", g=(0, "Todos los procesos operativos", 4))
    A("Oficina en todos los municipios en un año",
      "Hay municipios sin presencia del banco.",
      "Abrir una oficina en cada municipio del país en 12 meses.",
      0, 3, 1, "Bancarización total del país", u=(0, 3, None, 0), c=(7, 1, 0, None))
    A("Acabar con el fraude usando IA en tiempo real",
      "El fraude crece cada año.",
      "Una IA que detecte y bloquee el 100 % del fraude en tiempo real.",
      6, 3, 0, "Fraude cero", q=(6, 1, 0), g=(3, "Gestión del fraude", 4))
    A("Comprar una fintech por cada segmento",
      "Las fintech nos quitan clientes.",
      "Adquirir una fintech para cada segmento de clientes este año.",
      7, 3, 1, "Recuperaríamos a todos los clientes perdidos", c=(7, 2, 3, None))
    A("Criptomonedas para todos el próximo mes",
      "Los jóvenes invierten en criptomonedas en otras plataformas.",
      "Ofrecer compra y venta de criptomonedas a todos los clientes desde la app el próximo mes.",
      1, 0, 0, "Atraería a todos los inversionistas jóvenes", c=(5, 2, 0, None))
    A("Seguro gratis de todo para todos",
      "Los clientes no tienen seguros.",
      "Incluir sin costo seguros de vida, hogar, salud y vehículo para todos los clientes.",
      6, 3, 1, "Fidelidad total de los clientes", c=(6, 2, 0, None))
    A("Avatares de IA de cada asesor",
      "Los asesores no alcanzan a atender a todos.",
      "Crear un avatar de IA idéntico a cada asesor para que atienda por video las 24 horas.",
      6, 0, 0, "Capacidad de atención infinita", u=(4, 3, None, 0), g=(1, "Atención por asesores", 0))
    A("Lanzar un banco digital nuevo en 60 días",
      "Los neobancos crecen rápido.",
      "Crear y lanzar un banco digital nuevo del Grupo en 60 días.",
      1, 0, 0, "Un millón de clientes en el primer mes", c=(0, 2, 0, None), u=(1, 0, None, 0))
    A("Rediseñar todos los productos en tres meses",
      "Los productos no responden a lo que quieren los clientes.",
      "Rediseñar desde cero todos los productos del Grupo con los clientes en tres meses.",
      6, 3, 1, "Satisfacción total con los productos", u=(0, 2, None, 0), c=(7, 5, 0, None))
    A("Precios según el estado de ánimo del cliente",
      "Los precios no son personalizados.",
      "Ajustar en tiempo real las tasas de todos los productos según el estado de ánimo detectado por la cámara.",
      1, 0, 0, "Conversión del 100 % de las ofertas", c=(7, 0, 0, None))
    A("Retirar todos los cajeros y usar solo QR",
      "Los cajeros son costosos.",
      "Retirar todos los cajeros del país este año y que todos los pagos sean con QR.",
      5, 3, 0, "Ahorro total del costo de cajeros", g=(2, "Operación de la red de cajeros", 2))
    A("Crédito de vivienda en diez minutos",
      "El crédito de vivienda tarda semanas.",
      "Aprobar y desembolsar créditos de vivienda en diez minutos, el mismo día de la solicitud.",
      1, 0, 0, "Seríamos el primer banco hipotecario del país", u=(3, 1, "Hoy: 30 días → Propuesta: 10 minutos", 3), c=(4, 2, 0, None))
    A("Conectar la app con todos los bancos del mundo",
      "Los clientes tienen cuentas en otros bancos.",
      "Ver y mover el dinero de cualquier banco del mundo desde nuestra app.",
      1, 3, 0, "Todos los clientes concentrarían su dinero con nosotros", c=(7, 2, 0, None), u=(2, 0, None, 0))
    A("IA que invierte todo el dinero del cliente",
      "Los clientes no saben invertir.",
      "Un gestor con IA que invierta automáticamente todo el dinero de cada cliente.",
      1, 0, 0, "Rentabilidad garantizada para todos", c=(5, 2, 0, None))
    A("Contratar 5.000 asesores para eliminar filas",
      "Hay filas en las oficinas.",
      "Contratar 5.000 asesores nuevos para que nadie haga fila.",
      0, 3, 1, "Cero filas en todo el país", q=(0, 2, 2), u=(3, 3, None, 1))
    A("Diez segundos de espera máxima en todos los canales",
      "Los clientes esperan mucho.",
      "Garantizar que ningún cliente espere más de diez segundos en ningún canal.",
      6, 3, 1, "Satisfacción del 100 %", u=(4, 0, None, 0), q=(0, 1, 2))
    A("Asistente de voz en todos los electrodomésticos",
      "Los clientes quieren hacer todo por voz.",
      "Integrar la banca en todos los electrodomésticos inteligentes del mercado.",
      7, 0, 0, "Uso diario del banco en cada hogar", u=(2, 4, None, 0))
    A("Pensión adicional garantizada para todos",
      "Las pensiones son bajas.",
      "Garantizar una pensión adicional a todos los afiliados financiada por el fondo.",
      6, 0, 1, "Ningún afiliado se trasladaría", c=(5, 0, 0, None))
    A("Oficinas convertidas en coworking gratuito",
      "Las oficinas están vacías.",
      "Convertir todas las oficinas en espacios de coworking y cafeterías gratuitas.",
      0, 3, 1, "Visitas diarias de todos los clientes", c=(7, 5, 0, None), u=(0, 3, None, 0))
    A("Marketplace propio del Grupo",
      "Los clientes compran en otras plataformas.",
      "Crear un marketplace propio que compita con los grandes de comercio electrónico.",
      2, 3, 0, "Ventas comparables a los líderes del mercado", c=(7, 2, 0, None))
    A("App en 50 idiomas en un mes",
      "Hay clientes que no hablan español.",
      "Traducir la app a 50 idiomas, incluidas todas las lenguas indígenas, en un mes.",
      1, 0, 0, "Inclusión total", u=(2, 2, None, 0))
    A("Cero requisitos para todos los productos",
      "Los requisitos alejan a los clientes.",
      "Eliminar todos los documentos y requisitos para todos los productos.",
      6, 3, 1, "Vinculaciones diez veces mayores", u=(1, 1, None, 3), c=(7, 2, 0, None))
    A("Viajes gratis para todos los clientes",
      "Los programas de lealtad no emocionan.",
      "Programa de lealtad que regale viajes a todos los clientes cada año.",
      6, 3, 3, "Lealtad absoluta", c=(7, 2, 0, None))
    A("Usar las redes sociales de todos los clientes",
      "No conocemos las necesidades de los clientes.",
      "Analizar las redes sociales de todos los clientes para anticipar sus necesidades.",
      6, 3, 0, "Ventas cruzadas cinco veces mayores", c=(7, 5, 0, None))
    A("Red de pagos propia que reemplace a las del país",
      "Pagamos mucho a las redes de pago.",
      "Construir una red de pagos en tiempo real propia que reemplace a todas las del país.",
      6, 3, 0, "Ahorro total en costos de redes", g=(5, "Pagos interbancarios", 2))
    A("Atención con realidad aumentada en cada casa",
      "Los clientes necesitan ayuda presencial.",
      "Atender a cada cliente en su casa con lentes de realidad aumentada entregados por el banco.",
      7, 0, 0, "Experiencia perfecta", u=(4, 3, None, 0))
    A("Créditos sin intereses a pymes por cinco años",
      "Las pymes no tienen acceso a crédito barato.",
      "Prestar sin intereses a todas las pymes durante cinco años.",
      2, 1, 1, "Todas las pymes del país serían clientes", c=(3, 0, 0, None))
    A("Cero llamadas al contact center en tres meses",
      "Recibimos demasiadas llamadas.",
      "Eliminar todas las llamadas al contact center en tres meses.",
      3, 3, 0, "Ahorro del 100 % del contact center", g=(1, "Todo el contact center", 0))
    A("Gemelo digital de cada cliente",
      "No entendemos a cada cliente.",
      "Crear un gemelo digital de cada cliente que simule todas sus decisiones financieras.",
      6, 3, 0, "Predicción total del comportamiento", c=(7, 5, 1, None), u=(0, 3, None, 0))
    A("Drones para entregar tarjetas y efectivo",
      "Las entregas de tarjetas tardan.",
      "Entregar tarjetas y efectivo con drones en todo el país.",
      7, 0, 0, "Entregas en minutos", u=(2, 0, None, 0), g=(5, "Mensajería de tarjetas", 2))
    A("Cambiar la cultura del Grupo con un taller",
      "La cultura no está centrada en el cliente.",
      "Un taller de un día para cambiar la cultura de todo el Grupo.",
      7, 3, 2, "Transformación cultural total en un mes", u=(4, 3, None, 0), q=(4, 4, 1))
    A("Fusionar todos los contact centers en un mes",
      "Cada entidad tiene su propio contact center.",
      "Unir los contact centers de todas las entidades en uno solo en un mes.",
      3, 3, 1, "Ahorro del 60 % en un mes", g=(5, "Contact centers del Grupo", 4))
    A("App que lee las emociones del cliente",
      "No sabemos cómo se siente el cliente.",
      "Usar la cámara del celular para detectar emociones y adaptar la atención en tiempo real.",
      1, 0, 0, "Cero clientes molestos", u=(2, 3, None, 0), q=(4, 1, 0))

    # ============================================================ 30 inconsistentes
    I("Notificación push de pagos recibidos",
      "Los clientes no se enteran cuando reciben un pago y lo verifican varias veces en la app.",
      "Enviar una notificación push desde la app cada vez que el cliente recibe dinero.",
      1, 0, 0, "El texto describe una función de la app, pero el canal marcado es Oficina.",
      {"canal": "Oficina"}, u=(2, 2, None, 1))
    I("Asesoría tributaria para grandes empresas",
      "Las grandes empresas cometen errores tributarios en sus operaciones de comercio exterior.",
      "Ofrecer asesoría tributaria especializada a grandes empresas con operaciones internacionales.",
      0, 2, 1, "La idea es para grandes empresas, pero el segmento marcado es Personas.",
      {"segmento": "Personas"}, c=(1, 5, 0, None))
    I("Campaña sobre seguridad digital",
      "Los clientes caen en estafas por mensajes falsos.",
      "Campaña de comunicación con consejos de seguridad en redes y correos.",
      6, 0, 3, "Una campaña de comunicación marcada con varios sistemas, dependencia de un tercero y más de 12 meses; además declara un ahorro mensual de 500 millones sin objetivo de gastos.",
      {"sistemas": "Varios", "tercero": "Sí", "tiempo": "Más de 12 meses", "areas": "Más de 3", "ahorro": 500_000_000, "ahorro_rec": "Mensual"}, q=(6, 1, 0))
    I("Nuevo sistema de originación de crédito",
      "La originación de crédito usa tres sistemas distintos y requiere ajustes normativos.",
      "Construir un nuevo sistema de originación que reemplace los tres actuales, con los ajustes normativos necesarios.",
      2, 0, 0, "Marca menos de 3 meses con cambio regulatorio, varios sistemas y más de 3 áreas.",
      {"tiempo": "Menos de 3 meses", "regulatorio": "Sí", "sistemas": "Varios", "areas": "Más de 3"}, g=(0, "Originación de crédito", 1))
    I("Alertas de cobros recurrentes desconocidos",
      "Los clientes descubren tarde suscripciones que les cobran cada mes.",
      "Avisar cuando aparece un cobro recurrente nuevo en la tarjeta.",
      1, 0, 0, "Dice que el problema ocurre todos los días, pero la cifra de respaldo es de 2 casos al año.",
      {"q_frec": "Todos los días", "quejas_imp": "Alto", "quejas_ev": "Sí, con fuente", "quejas_evt": "Unos 2 casos al año, según el reporte de PQR"}, q=(1, 1, 0))
    I("Automatizar la validación de pagarés",
      "La validación de pagarés firmados se hace a mano.",
      "Validar automáticamente los pagarés firmados con reconocimiento de documentos.",
      7, 0, 0, "Marca menos de 1.000 casos al mes, pero la cifra dice 80.000 casos al mes.",
      {"g_vol": "Menos de 1.000 casos al mes", "gastos_ev": "Sí, con fuente", "gastos_evt": "Cerca de 80.000 casos al mes, según el tablero de operaciones"}, g=(0, "Validación de pagarés", 1))
    I("Solicitud de extractos históricos",
      "Pedir extractos de años anteriores es un trámite que se hace en la oficina.",
      "Permitir solicitar extractos históricos y recibirlos por correo.",
      2, 0, 1, "El antes y después muestra que la propuesta empeora el tiempo.",
      {"u_antes": "Hoy: 2 minutos en la app → Propuesta: 3 días en oficina"}, u=(3, 0, None, 2))
    I("Prevención de cancelación de cuentas de nómina",
      "Detectamos tarde a los clientes de nómina que se están yendo.",
      "Identificar señales tempranas antes de que el cliente pida cancelar y ofrecerle beneficios.",
      6, 0, 1, "El texto habla de prevención antes de cancelar, pero el momento marcado es después de cancelar.",
      {"c_mom": "Después de cancelar (recuperación)"}, c=(0, 2, 0, "Disminución de abonos de nómina"))
    I("Beneficios para tarjetahabientes de Porvenir",
      "Los clientes de tarjeta de crédito de Porvenir no usan sus beneficios.",
      "Campaña para activar los beneficios de la tarjeta de crédito entre los clientes de Porvenir.",
      6, 0, 3, "Porvenir es un fondo de pensiones y cesantías; no emite tarjetas de crédito.",
      {"entidad": "Porvenir"}, c=(2, 5, 0, None))
    I("Automatizar conciliaciones de tesorería",
      "Las conciliaciones de tesorería se hacen a mano y consumen muchas horas del back office.",
      "Robots de software para conciliar y dejar solo las excepciones al equipo.",
      7, 3, 0, "El texto es de ahorro operativo, pero solo marca el objetivo de reducción de churn.",
      {}, c=(7, 6, 0, None))
    I("Respuesta en línea a solicitudes de cupo",
      "Las solicitudes de aumento de cupo generan muchas quejas por la demora.",
      "Responder las solicitudes de aumento de cupo en línea en minutos.",
      1, 0, 0, "Marca impacto bajo, pero la cifra dice que reduciría el 60 % de las quejas del área.",
      {"quejas_imp": "Bajo", "quejas_ev": "Sí, sin fuente", "quejas_evt": "Reduciría el 60 % de las quejas del área (estimación del equipo)"}, q=(0, 2, 2))
    I("Atención por chat con la plataforma actual",
      "Los clientes esperan mucho en la línea para consultas que podrían resolverse por chat.",
      "Abrir atención por chat usando la plataforma de chat que ya tenemos contratada.",
      4, 0, 0, "El texto dice que usa la plataforma existente, pero marca que no usa una herramienta existente.",
      {"herramienta": "No"}, g=(1, "Atención de consultas en la línea", 0))
    I("Nueva función de pagos programados en la app",
      "Los clientes no pueden programar pagos a futuro en la app.",
      "Desarrollar en la app una función para programar pagos con fecha futura.",
      1, 0, 2, "Es un desarrollo de la app, pero el mecanismo marcado es Capacitación.",
      {"mecanismo": "Capacitación"}, u=(2, 0, None, 2))
    I("Ahorro voluntario para pensión de personas",
      "Las personas no ahorran para su pensión porque creen que es complicado.",
      "Plan de ahorro voluntario para pensión con aportes desde 50.000 pesos.",
      1, 0, 0, "La idea es para personas, pero el segmento marcado es Pymes.",
      {"segmento": "Pymes"}, c=(5, 5, 0, None))
    I("Ajustar el texto del SMS de compras",
      "El SMS de confirmación de compras es confuso y genera llamadas.",
      "Reescribir el texto del SMS para que sea claro.",
      6, 0, 3, "Un cambio de texto de un SMS marcado con más de 12 meses de implementación y un presupuesto de 2.500 millones.",
      {"tiempo": "Más de 12 meses", "sistemas": "Ninguno", "presupuesto": 2_500_000_000}, q=(3, 1, 3))
    I("Retención en la cancelación de cuentas",
      "Los clientes que cancelan su cuenta en la oficina se van sin ninguna oferta.",
      "Presentar una oferta de retención en el momento en que el cliente pide cancelar.",
      0, 0, 1, "El texto es sobre la cancelación, pero el momento marcado de la queja es la vinculación.",
      {"q_momento": "Vinculación"}, q=(5, 5, 1))
    I("Consultas de saldo por WhatsApp",
      "Muchos clientes preguntan su saldo por teléfono.",
      "Habilitar la consulta de saldo por WhatsApp.",
      4, 0, 0, "El texto es sobre WhatsApp, pero el canal marcado es Cajero o corresponsal.",
      {"canal": "Cajero o corresponsal"}, g=(1, "Consultas de saldo", 0))
    I("Operación tercerizada de la línea nocturna",
      "En la noche no hay asesores y los clientes no tienen a quién llamar.",
      "Contratar a un proveedor externo que opere la línea de atención en horario nocturno.",
      3, 0, 1, "El texto dice que contrata un proveedor externo, pero marca que no depende de un tercero.",
      {"tercero": "No"}, u=(4, 4, None, 1))
    I("Cambio del reglamento de la tarjeta",
      "El reglamento de la tarjeta tiene cláusulas que los clientes consideran injustas.",
      "Modificar el reglamento de la tarjeta, lo que requiere aprobación de la Superintendencia Financiera.",
      6, 0, 1, "El texto dice que requiere aprobación regulatoria, pero marca que no requiere cambio regulatorio.",
      {"regulatorio": "No"}, q=(5, 1, 0))
    I("Reducir llamadas por estado de trámites",
      "Recibimos miles de llamadas al mes preguntando por el estado de trámites.",
      "Mostrar el estado de los trámites en la app para evitar esas llamadas.",
      1, 0, 0, "Dice que evita llamadas, pero el recurso liberado marcado son insumos físicos.",
      {"g_rec": "Insumos físicos"}, g=(1, "Consultas por estado de trámites", 0))
    I("Autoservicio de certificados sin asesor",
      "Los clientes esperan a un asesor para pedir certificados simples.",
      "Autoservicio en la app para descargar certificados sin hablar con nadie.",
      1, 0, 0, "Es autoservicio sin asesor, pero marca como ganancia la atención personalizada.",
      {"u_gana": "Atención personalizada"}, u=(3, 3, None, 2))
    I("Detección de clientes en riesgo de irse",
      "No identificamos a tiempo a los clientes que se van a ir.",
      "Modelo de alertas tempranas de fuga para el equipo comercial.",
      6, 0, 0, "La señal de riesgo descrita (cliente leal y activo) no indica riesgo de fuga.",
      {"c_senal": "Cliente con más de 10 años, sin quejas y uso diario de la app"}, c=(7, 2, 1, "x"))
    I("Mesa de coordinación para clientes corporativos",
      "Las solicitudes corporativas requieren coordinar tecnología, riesgos, jurídica, operaciones y mercadeo.",
      "Una mesa semanal que coordine a todas esas áreas para responder más rápido.",
      7, 2, 1, "El texto involucra cinco áreas, pero marca que participa una sola.",
      {"areas": "Una"}, u=(4, 3, None, 0))
    I("Integración del core con el CRM y la app",
      "El asesor no ve en el CRM lo que el cliente hizo en la app.",
      "Integrar el core bancario, el CRM y la app para tener una vista única del cliente.",
      6, 0, 0, "El texto integra tres sistemas, pero marca que no hay que modificar ninguno.",
      {"sistemas": "Ninguno"}, u=(4, 3, None, 0), q=(4, 4, 1))
    I("Agilizar el desembolso de créditos",
      "Los desembolsos de crédito tardan días y los clientes se quejan.",
      "Automatizar las validaciones previas al desembolso.",
      6, 0, 0, "La queja es por demoras, pero la causa marcada es fraude o seguridad.",
      {"q_causa": "Fraude o seguridad"}, q=(0, 2, 2))
    I("Disminuir reclamos por débitos no autorizados",
      "Muchos reclamos son por débitos que el cliente no autorizó.",
      "Pedir confirmación en la app antes de inscribir un débito automático nuevo.",
      1, 0, 0, "Marca evidencia con fuente, pero el texto de la cifra dice que no la conoce.",
      {"quejas_ev": "Sí, con fuente", "quejas_evt": "No sé la cifra, pero creo que son muchas"}, q=(1, 1, 0))
    I("Oferta conjunta entre entidades",
      "Los clientes no conocen los productos de otras entidades del Grupo.",
      "Una oferta conjunta de productos de varias entidades del Grupo.",
      6, 0, 3, "Dice involucrar a más de una entidad, pero solo lista la propia.",
      {"entidad": "Banco Popular", "col_multi": "Sí", "col_ent": ["Banco Popular"]}, c=(7, 2, 0, None))
    I("Billetera digital del Grupo",
      "Los clientes usan billeteras digitales de otras empresas.",
      "Lanzar una billetera digital propia.",
      1, 0, 0, "Marca que es algo nuevo, pero también que ya existe en otros bancos y que hay una iniciativa similar en el Grupo.",
      {"inn_tipo": "Algo nuevo", "inn_mercado": "Sí, en otros bancos", "similar": "Sí"}, c=(0, 2, 0, None))
    I("Piloto de atención en oficinas móviles",
      "Las zonas apartadas no tienen oficina cercana.",
      "Piloto de 18 meses con oficinas móviles en camiones que recorran municipios.",
      0, 0, 1, "El texto describe un piloto de 18 meses, pero marca resultados en menos de 3 meses.",
      {"tiempo": "Menos de 3 meses"}, u=(0, 3, None, 0))
    I("Cuenta para estudiantes universitarios",
      "Los estudiantes universitarios no tienen una cuenta pensada para ellos.",
      "Cuenta sin cuota de manejo para estudiantes, con beneficios en matrícula.",
      1, 0, 0, "La idea es para estudiantes, pero el segmento marcado es Empresas.",
      {"segmento": "Empresas"}, c=(0, 2, 0, None))
