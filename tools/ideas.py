"""Guías de la sección "Ideas para tu fiesta" (/ideas/).

Cada guía es un dict. El cuerpo va en HTML sencillo (h2, p, ul, li, strong).
Para añadir una guía nueva, copia un bloque, cambia el slug y ejecuta: python tools/build.py
"""

FECHA = "2026-11-21"

ARTICLES = [
    {
        "slug": "organizar-cumpleanos-infantil",
        "card": "Cómo organizar un cumpleaños infantil",
        "card_text": "Paso a paso y con checklist para que no se te olvide nada.",
        "icon": "cake", "color": "#F25C54",
        "title": "Cómo organizar un cumpleaños infantil: guía paso a paso y checklist | Diver Lauro",
        "desc": "Guía práctica para organizar un cumpleaños infantil sin agobios: cuándo empezar, invitaciones, merienda, tarta, actividades y checklist del día. Con ideas para celebrarlo en Alhaurín de la Torre.",
        "h1": "Cómo organizar un cumpleaños infantil (sin volverte loco)",
        "intro": "Un cumpleaños infantil sale redondo cuando se prepara con un poco de tiempo. Aquí tienes los pasos que siguen las familias que lo celebran con nosotros, y una lista para repasar el mismo día.",
        "related": "cumpleanos-infantiles-alhaurin-de-la-torre",
        "body": """
<h2>1. Empieza con 3 o 4 semanas de margen</h2>
<p>Los fines de semana son lo primero que se llena, sobre todo en primavera y en los meses con muchos cumpleaños del cole. Con un mes de antelación tienes más fechas para elegir y tiempo para avisar a los invitados.</p>

<h2>2. Decide fecha, horario y sitio</h2>
<p>Lo más cómodo para niños pequeños es una <strong>merienda de tarde</strong> de unas 2 o 3 horas. Si lo celebras en un salón, pregunta qué incluye: zona de juegos, mesas y sillas, nevera para la tarta y las bebidas, música y climatización. Así sabes qué tienes que llevar tú.</p>

<h2>3. Haz la lista de invitados (niños… y adultos)</h2>
<p>Cuenta a los niños y también a los <strong>padres que se quedan</strong>: en los cumpleaños de pequeños casi siempre se quedan, y hay que prever sitio, sillas y algo de comer para ellos.</p>

<h2>4. Invitaciones con 2 o 3 semanas de antelación</h2>
<ul>
<li>Por WhatsApp es lo más rápido: una imagen con la fecha, la hora, la dirección y un teléfono para confirmar.</li>
<li>Pide que confirmen asistencia y si hay <strong>alergias o intolerancias</strong>.</li>
<li>Añade el enlace de Google Maps para que nadie se pierda.</li>
</ul>

<h2>5. Temática y decoración</h2>
<p>No hace falta gastar mucho: elige dos o tres colores y repítelos en globos, mantel y servilletas. Un cartel con el nombre y la edad, una mesa dulce sencilla y un rincón para fotos lucen mucho. Si lo celebras en un salón, pregunta qué se puede decorar: en muchos no se puede pegar nada en paredes ni techo, ni usar confeti.</p>

<h2>6. Merienda y tarta</h2>
<ul>
<li>Sándwiches pequeños, fruta cortada, palomitas y algo salado funcionan siempre.</li>
<li>Calcula un poco de más para los adultos.</li>
<li>Guarda la tarta en frío hasta el momento de las velas.</li>
</ul>

<h2>7. Actividades</h2>
<p>Con un parque de bolas, una cama elástica y espacio para correr, los niños tienen diversión para rato (siempre con algún adulto pendiente de ellos). Para el resto, una piñata, un par de juegos de grupo y la música de sus canciones favoritas son suficientes.</p>

<h2>Checklist para el día del cumpleaños</h2>
<ul class="checklist">
<li>Tarta, velas, número y mechero</li>
<li>Platos, vasos, servilletas y cubiertos</li>
<li>Bebidas y hielo</li>
<li>Decoración (globos, mantel, cartel de pie…)</li>
<li>Bolsas de chuches o detalles para los invitados</li>
<li>Música preparada en el móvil</li>
<li>Bolsas de basura</li>
<li>Toallitas y una muda de repuesto para el cumpleañero</li>
<li>Móvil cargado para las fotos</li>
</ul>
""",
    },
    {
        "slug": "organizar-comunion-bautizo",
        "card": "Checklist para una comunión o bautizo",
        "card_text": "Qué reservar primero, cómo organizar las mesas y qué no puede faltar.",
        "icon": "heart", "color": "#2B7BE4",
        "title": "Cómo organizar una comunión o un bautizo: checklist completo | Diver Lauro",
        "desc": "Checklist para organizar la celebración de una comunión o un bautizo: cuándo reservar, invitados, comida, decoración, niños y el día de la fiesta. Ideas para celebrarlo en Alhaurín de la Torre (Málaga).",
        "h1": "Comunión o bautizo: checklist para organizar la celebración",
        "intro": "Una comunión o un bautizo reúne a toda la familia y conviene planificarlo con tiempo. Esta lista te ayuda a no dejarte nada, desde la reserva del sitio hasta el último detalle.",
        "related": "comuniones-bautizos-alhaurin-de-la-torre",
        "body": """
<h2>Con 4 a 6 meses de antelación</h2>
<ul class="checklist">
<li><strong>Reserva el sitio de la celebración.</strong> Las comuniones se concentran en abril, mayo y junio, y los sábados se llenan muy pronto.</li>
<li>Haz una primera lista de invitados para saber cuántos seréis.</li>
<li>Decide si será comida o merienda, y si la haréis con catering o la llevaréis vosotros.</li>
</ul>

<h2>Con 2 o 3 meses</h2>
<ul class="checklist">
<li>Envía las invitaciones y pide confirmación.</li>
<li>Elige los colores y la decoración: manteles, centros de mesa, globos o un photocall.</li>
<li>Encarga la tarta y los recordatorios.</li>
<li>Piensa en los niños: un espacio de juegos hace que los mayores puedan comer tranquilos.</li>
</ul>

<h2>Con 2 semanas</h2>
<ul class="checklist">
<li>Cierra el número definitivo de invitados.</li>
<li>Dibuja cómo irán las mesas: mesas largas para toda la familia o mesas por grupos.</li>
<li>Prepara la música y, si queréis, un vídeo con fotos del protagonista para ponerlo en la tele.</li>
<li>Confirma horarios con el salón, el catering y la pastelería.</li>
</ul>

<h2>El día antes</h2>
<ul class="checklist">
<li>Pregunta al salón cuándo puedes montar la decoración y qué está permitido.</li>
<li>Comprueba bebidas, hielo y que haya sitio en la nevera.</li>
<li>Ten a mano: velas, mechero, cuchillo para la tarta, servilletas de sobra y bolsas de basura.</li>
</ul>

<h2>Consejos que siempre funcionan</h2>
<p><strong>Sienta a los niños cerca de la zona de juegos</strong> y a los mayores donde puedan hablar sin gritar. Deja una mesa libre para los regalos y otra para la tarta, y reserva un momento para la foto de familia antes de que empiece el jaleo.</p>
""",
    },
    {
        "slug": "ideas-despedida-soltera-soltero",
        "card": "Ideas para una despedida de soltera o soltero",
        "card_text": "Una fiesta privada, a tu manera y sin gastar una fortuna.",
        "icon": "glass", "color": "#9B5DE5",
        "title": "Ideas para una despedida de soltera o soltero en Málaga | Diver Lauro",
        "desc": "Ideas para organizar una despedida de soltera o soltero en Málaga y Alhaurín de la Torre: fiesta privada, temática, juegos, comida, música y consejos para que salga perfecta sin gastar de más.",
        "h1": "Ideas para una despedida de soltera o soltero (diferente y sin gastar de más)",
        "intro": "Una despedida no tiene por qué ser cara ni complicada. Lo que más se recuerda es pasar una noche con tu gente, con buena música y algo especial preparado para el novio o la novia.",
        "related": "despedidas-fiestas-noche-alhaurin-de-la-torre",
        "body": """
<h2>1. Una fiesta privada solo para el grupo</h2>
<p>Alquilar un salón para vosotros tiene muchas ventajas: <strong>pones tu música</strong>, decoras a tu gusto, nadie os molesta y no dependéis de que haya sitio en un bar. Además, sale más económico de lo que parece cuando se divide entre todos.</p>

<h2>2. Elige una temática</h2>
<ul>
<li>Años 80 o 90, con música de la época.</li>
<li>Fiesta de blanco o de un color.</li>
<li>Temática de su serie o película favorita.</li>
<li>«Noche de casino» o fiesta hawaiana.</li>
</ul>
<p>Con una temática es más fácil decidir la decoración, el vestuario y las fotos.</p>

<h2>3. Juegos que funcionan siempre</h2>
<ul>
<li>«¿Quién conoce mejor a la novia o al novio?», con preguntas preparadas.</li>
<li>Pruebas por equipos con pequeños retos.</li>
<li>Un photocall con accesorios divertidos.</li>
<li>Un vídeo con mensajes de amigos y familia que no pueden venir.</li>
</ul>

<h2>4. Comida fácil de compartir</h2>
<p>Picoteo variado, pizzas o un catering sencillo, y una tarta o algo dulce para el brindis. Con una nevera a mano para las bebidas y el hielo, todo es más cómodo.</p>

<h2>5. Organización sin dramas</h2>
<ul class="checklist">
<li>Haz un grupo de WhatsApp y un bote común desde el principio.</li>
<li>Reserva el sitio con tiempo, sobre todo en primavera y verano.</li>
<li>Prepara una lista de canciones.</li>
<li>Organiza cómo volverá cada uno a casa: taxi, alguien que no beba o transporte compartido.</li>
</ul>
""",
    },
    {
        "slug": "organizar-cena-empresa-navidad",
        "card": "Cómo organizar la comida o cena de empresa",
        "card_text": "Fechas, formato, presupuesto y detalles para que salga bien.",
        "icon": "briefcase", "color": "#16B39A",
        "title": "Cómo organizar una comida o cena de empresa (y de Navidad) | Diver Lauro",
        "desc": "Consejos para organizar la comida o cena de empresa o de Navidad: cuándo reservar, formato, presupuesto, sitio, música y detalles. Salón disponible en Alhaurín de la Torre (Málaga).",
        "h1": "Cómo organizar la comida o cena de empresa (también la de Navidad)",
        "intro": "La comida o cena de empresa es de los pocos momentos del año en que todo el equipo se junta sin prisas. Con estos pasos es fácil organizarla bien.",
        "related": "comidas-empresa-eventos-alhaurin-de-la-torre",
        "body": """
<h2>1. Reserva con antelación (sobre todo en diciembre)</h2>
<p>Las fechas de Navidad se agotan pronto. Lo ideal es reservar <strong>en octubre o principios de noviembre</strong>. Si se os ha hecho tarde, enero también es buena opción y hay más disponibilidad.</p>

<h2>2. Elige el formato</h2>
<ul>
<li><strong>Comida de mediodía</strong>: más tranquila, ideal si hay familias o gente que conduce.</li>
<li><strong>Cena con fiesta</strong>: para equipos que quieren alargarlo y bailar.</li>
<li><strong>Salón privado</strong>: más intimidad, vuestra música y sin horarios de restaurante.</li>
</ul>

<h2>3. Presupuesto claro desde el principio</h2>
<p>Decide si lo paga la empresa, cada uno o una mezcla, y comunícalo pronto. Con un salón privado podéis combinar catering, picoteo o lo que traigáis, y ajustar el gasto.</p>

<h2>4. Detalles que marcan la diferencia</h2>
<ul class="checklist">
<li>Unas palabras breves de agradecimiento al equipo.</li>
<li>Un vídeo o fotos del año en la tele.</li>
<li>Amigo invisible con un precio cerrado.</li>
<li>Una lista de música preparada.</li>
<li>Pensar en cómo vuelve cada uno a casa.</li>
</ul>

<h2>5. Peñas, asociaciones y grupos</h2>
<p>Todo esto vale también para comidas de peñas, asociaciones o reuniones de antiguos compañeros: reserva pronto, cierra el número de asistentes una semana antes y deja claro el horario.</p>
""",
    },
]
