# linkedin-assets
Imágenes y PDFs de carrusel para publicaciones de LinkedIn (cuenta personal y página de empresa).
- `images/personal-v2/`: cuenta personal (estilo editorial crema/verde, Lora + DM Sans).
- `images/devup/`: página de empresa (paleta institucional navy #17213A y cian #06C6D8, Inter, logo oficial en el pie; `images/devup/marca/`).
- `images/` (raíz): piezas antiguas; no usar para piezas nuevas.
- `tools/make_personal.py` y `tools/make_devup.py`: generan PNG 1080x1350 y PDF de carrusel desde un JSON.
  Uso: `python3 -I tools/make_personal.py piezas.json salida/` y `python3 -I tools/make_devup.py piezas.json salida/ devup`.
  Pieza: {"id","kind":"card"|"carousel","kicker","title","accent","items":[...],"slides":[{"title","body"}]}.
  Requiere google-chrome headless, Pillow y las fuentes Lora, DM Sans e Inter.

## Avatar (cuenta personal)
- Biblia del personaje: `tools/avatar_spec.json` (rasgos fijos, estilo, poses, mapa tono → pose, prompt de generación).
- Poses generadas en una sola hoja 3x3 (`images/personal-v2/avatar/hoja_poses_v1.png`) para que la cara no cambie; recorte con `python3 -I tools/cut_poses.py hoja.png tools/avatar_spec.json images/personal-v2/avatar/poses`.
- Tarjeta con pose: en la pieza JSON agrega `"pose": "<nombre>"` (celebrando, explicando, atencion, duda, esfuerzo, trabajando, pregunta, concentrado, cansado).
- Solo para la cuenta personal; nunca en DevUp.

## Tremo, mascota de DevUp (`images/devup/tremo/`)
Solo para la página de DevUp; nunca en la cuenta personal. Cachorro de oso de anteojos con cinco distintivos obligatorios:
flecha ^ crema en el pecho, manchas en forma de llaves { } en los ojos, anteojos redondos azules, chaleco azul profundo abierto y placa "v1.0".
Paleta institucional: #17213A, #0A8A9B, #06C6D8, #9BEAF2, #F4E4C4 (+ blanco en brillos y placa).
- Informes de vulnerabilidades (semanal y mensual): `images/devup/tremo/poses/D-lupa_buscando.png` (lupa, mirada atenta; uso normal) y `D-lupa_sorpresa.png` (lupa, cara de asombro; solo si el informe incluye algo que subió a crítico o alto). Vinilo 3D, 1024x1024, fondo off-white; salen sin recorte, se adjuntan como imagen del post.
- `tremo_master.svg/png`: referencia oficial plana a 5 colores.
- `tremo_1tinta`, `tremo_silueta`, `tremo_sticker` (contorno blanco para fondos oscuros).
- `tremo_vinilo_base.png`: base 3D para posts; `tremo_plastilina_base.png`: base para videos.
- `referencias/`: giro 360, expresiones, construcción y detalles (con fallas anotadas en la guía; el master manda).
No usar fieltro ni cartón para Tremo: son técnicas del avatar de la cuenta personal.
- Reglas y plantilla de prompt para vinilo: `tools/tremo_spec.json`. En `make_devup.py`, `"tremo": true` en una pieza pone el sticker abajo a la derecha.

## Humanización de textos (OBLIGATORIA en todo post, nuevo o editado, de ambas cuentas)
Última pasada antes de programar cualquier post (incluidos CVE, seguimientos, Radar y cobertura de eventos). Combina el método de la skill `humanizer` con la sección ESTILO HUMANO de las rutinas. No cambia datos, cifras, fuentes ni fechas verificados: solo la forma.

Método (3 pasos, sin mostrarlos en el post):
1. Reescribe lo que tenga los patrones de abajo.
2. Auditoría: pregúntate "¿qué delata que esto lo escribió una IA?" y anota los rastros que quedan.
3. Corrige esos rastros y relee en voz alta: debe sonar como lo diría un ingeniero hablando.

Vicios de IA en español que hay que quitar:
- Importancia inflada y relleno: "es fundamental", "es crucial", "cabe destacar", "vale la pena destacar", "juega un papel clave", "en el panorama actual", "en un mundo donde", "en la era de", "hoy más que nunca", "sin duda", "en definitiva", "en conclusión".
- Vocabulario de moda: "potenciar", "impulsar", "aprovechar el poder de", "desbloquear", "transformar", "revolucionar", "ecosistema", "robusto", "sin fisuras", "de la mano de", "navegar" (en sentido figurado), "sumergirse".
- Gerundios de relleno al final de la frase ("...destacando la importancia de...", "...garantizando que...", "...permitiendo así...").
- Contrastes y cierres de eslogan: "no es X, es Y", "no solo... sino también", frases-aforismo como cierre, "el futuro es brillante".
- Atribuciones vagas: "los expertos dicen", "se estima que", "diversos estudios" (siempre con fuente y fecha o se quita).
- Cuantificadores vagos: "casi siempre", "casi nunca", "casi nadie", "la mayoría de los equipos", "todo el mundo".
- Listas de tres adjetivos o tres ítems por costumbre; negritas, emojis decorativos, exclamaciones y rayas largas (—) en exceso.
- Calcos del inglés: "en orden de", "hacer sentido" (usar "tener sentido"), "realizar un" + sustantivo en vez del verbo directo, "a través de" cuando basta "con" o "por", "proveer" por "dar".
- Experiencia inventada: nada de "en mi experiencia", "lo veo todos los días", "con clientes hemos visto", "así lo hacemos" si nadie lo confirmó. Habla desde el razonamiento ("yo haría", "nos parece razonable") y admite lo que no se ha probado.

Voz y ritmo:
- Frases cortas y normales; mezcla largas y cortas. Verbos directos ("es", "tiene", "cambia") en vez de "se constituye en", "representa".
- Prefiere lo concreto: nombre, versión, fecha, cifra con fuente, un ejemplo pequeño.
- Varía la estructura de un post a otro (sin lista, lista de 2 a 5, prosa corta, un dato y una opinión) y la forma de abrir y cerrar. Máximo 1 de cada 2 posts de un canal termina en pregunta; los otros cierran con una opinión, una duda propia o una invitación concreta.
- No repitas muletillas entre posts de los últimos 14 días en el mismo canal.
- Tildes, signos de apertura (¿ ¡) y concordancia correctos; comillas rectas.

Regla de cifras (decidida por Miguel el 4-dic-2026, tras corregir a mano el post de repatriación de nube del 4-dic): al comparar dos cifras, usa el mismo tipo de dato en ambas (exacta con exacta, redondeada con redondeada) y cita las palabras de la fuente. No uses "bajó", "subió", "creció", "cayó" ni "se disparó" si la fuente no da las dos cifras exactas o si la diferencia es pequeña (en cuyo caso di "cambió poco" o cita los dos números sin verbo de tendencia). No conviertas "un tercio", "casi la mitad" o "cerca de" en un número exacto, ni calcules diferencias que la fuente no da (si las calculas tú, di "cálculo propio"). Sin cuantificadores vagos ("la mayoría": di la cifra, por ejemplo "dos de cada tres"). Si las dos cifras vienen de encuestas o muestras distintas, dilo y no afirmes tendencia. Aplica a todos los posts de las tres cuentas (personal, DevUp y Katryn), incluidos CVE, seguimientos, Radar y cobertura de eventos, y revísala también al corregir posts ya programados.

Comprobación final: ¿alguna frase serviría igual en otro post? Bórrala o hazla específica. ¿Dice algo de lo que Miguel o DevUp "hacen" o "ven" que nadie contó? Quítalo. ¿Cambió algún dato verificado? Si sí, revierte ese cambio.

### Sin narrar la verificación, y backlog (regla de Miguel, 8-dic-2026; prevalece sobre cualquier instrucción contraria de este README o de las tareas)
- Aplica a todo texto publicable de todas las cuentas: post, tarjeta, carrusel y alt text.
- Nunca decir qué se pudo o no leer, abrir, citar, confirmar o probar. Prohibido, por ejemplo: "no lo he probado", "todavía no he migrado ninguno", "no la cito aquí", "no voy a inventarlo", "no lo pude verificar", "esto es lo que dice el blog", "razonamiento mío", y sus versiones en inglés. Tampoco inventar que se probó o se vio algo.
- Se mantienen las precisiones de ingeniero: región, fecha del precio, quién publica una cifra, qué no incluye un cálculo.
- Dato secundario sin verificar: se omite y la frase se reescribe. Si el post depende de ese dato: no se programa (si ya estaba programado, pasa a borrador) hasta que Miguel lo cierre.
- Backlog (cambio de Miguel, 15-dic-2026; prevalece sobre la regla anterior): NO crear ideas ni borradores en Buffer con texto que no se vaya a publicar. El control de pendientes se lleva en el contexto de la corrida y en el resumen final. Si hace falta un archivo, usar Google Drive (privado). Este repo es público: no guardar aquí borradores ni pendientes. Las ideas de Buffer que ya existen se dejan como están (la rutina no las crea ni las edita).
- Cierre: lo que Miguel marque como listo se programa en el siguiente hueco de su canal, revisando antes que no esté ya programado o publicado. Si algo no se puede verificar y el post depende de ello: no se programa (si ya estaba programado, pasa a borrador) y se avisa con PushNotification.

## Video semanal en la cuenta personal (pedido por Miguel el 15-dic-2026)
Al menos 1 video por semana en PERSONAL. La rutina escoge el día; el video es del tema de ese día (por defecto el jueves, Servicio de nube; si otro día cuadra mejor, puede ser ese). Si la semana ya tiene un video programado, no se crea otro. El video ocupa el hueco de ese día (reemplaza la tarjeta o el carrusel); no agrega posts a la cola. Se crea cuando ese día entra en la cola de 3.
Proceso, en este orden y sin saltarse pasos:
1. 10 problemas del tema que preocupan a la gente (buscar con WebSearch: foros, preguntas frecuentes, discusiones recientes; anotar la fuente de cada uno).
2. Para cada problema, 10 preguntas potentes que enganchen hasta el final del video (100 en total). Criterio: específica, con algo en juego, que se pueda contestar en 30 segundos con datos verificados.
3. Elegir la pregunta más potente.
4. Comprobar la demanda del tema (decidido por Miguel el 15-dic-2026, porque YouTube no deja leer vistas de forma automática: robots.txt, límites y anti-bots; no se evaden esos bloqueos). La prueba tiene tres partes: (a) una pregunta de Stack Overflow sobre el tema con 10.000 vistas o más, leída en la corrida con la API pública (`curl --compressed "https://api.stackexchange.com/2.3/search/advanced?order=desc&sort=votes&q=<tema>&site=stackoverflow&pagesize=5"`, campo view_count; umbral ajustable por Miguel); (b) al menos 2 videos de otros creadores sobre el tema de los últimos 12 meses, encontrados con WebSearch (allowed_domains youtube.com y linkedin.com), contando su existencia; (c) si alguna página de video deja leer las vistas, se reportan como dato extra. Es un sustituto: prueba que el tema atrae interés, no que un video sobre él funcionara. Si Miguel crea una clave de la API de YouTube Data (search.list y videos.list), se usa esa para leer vistas, fecha y duración y esto queda de respaldo. Si no pasa la prueba, pasar a la siguiente pregunta; si se agotan las 10 de ese problema, al siguiente problema.
5. Con una pregunta aprobada, escribir el guión de 30 segundos (unas 75 a 85 palabras): la primera frase engancha; luego explica con palabras sencillas; termina con una pregunta para los comentarios. Datos solo verificados en la corrida, con región y fecha en los precios; sin experiencia inventada; aplica ESTILO HUMANO y la Humanización de textos.
6. Generar el video (1080x1350, 30 s, texto en pantalla, avatar de Miguel con pose en apertura y cierre; base: tools/video_sqs_anim.html y ffmpeg), revisarlo visualmente, subirlo al repo como images/personal-v2/P-<fecha>_video.mp4 con HTTP 200, subirlo a Buffer con upload_asset por URL (funciona) y adjuntarlo con assets {video:{id}}. Texto del post corto, 3 a 5 hashtags.
Control: las listas de 10 problemas y 100 preguntas se llevan en el contexto de la corrida; en el resumen final se reporta el tema, la pregunta elegida, los videos de otros creadores con sus vistas y el guión. Si no se puede comprobar la demanda con la prueba del paso 4, no se genera el video de esa semana y se avisa con PushNotification.
Experimento de idioma: un video en días 4, 8, 12, 16, 20, 24 o 28 va en inglés, salvo miércoles (Radar) y jueves (Servicio de nube).

## Servicio de nube de la semana (sección fija; aprobada por Miguel el 3-dic-2026)
- PERSONAL: cada jueves, carrusel PDF (pose del avatar en portada y cierre) "Servicio de nube: <nombre>", voz de Miguel (arquitecto de soluciones certificado en AWS). Empieza por AWS y compara con Azure y Google Cloud. DEVUP: el viernes siguiente (12:30), versión corta con otro ángulo (costos y arquitectura de referencia), texto o tarjeta; voz de empresa. Primer servicio: Amazon S3 (jueves 10-dic-2026 en personal y viernes 11-dic-2026 en DevUp). Después, servicios que Miguel elija o, si no hay indicación, uno distinto cada semana (por ejemplo SQS, Lambda, EKS, DynamoDB, CloudFront).
- Siete partes (una o más páginas por parte): (1) cómo se llama y por qué se llama así; (2) para qué sirve; (3) para qué no sirve; (4) otras opciones dentro de la misma nube y para qué serviría cada una; (5) costos asociados y comparados con las otras opciones; (6) qué ofrecen las otras nubes (Azure, Google Cloud); (7) arquitecturas de referencia y casos de uso. Página de cierre con una pregunta o invitación concreta.
- Reglas de verdad: costos solo de listas oficiales leídas en la corrida (AWS Price List API y Azure Retail Prices API se descargan con curl desde el shell; ver tools/precios/s3_aws_azure.py y notas/nube/s3-datos-verificados.md; Google Cloud con la página de precios) con región, fecha y aviso de que no incluyen descuentos ni transferencia de salida; compara solo unidades equivalentes (GB-mes, 1.000 solicitudes). El origen del nombre solo si hay fuente oficial; si no, di que la documentación no lo explica. "Para qué no sirve" sale de la documentación o se presenta como razonamiento propio. Arquitecturas y casos de uso solo de documentación oficial (AWS Architecture Center, Prescriptive Guidance, Well-Architected, docs de Azure y Google); prohibido inventar casos de clientes. Si no puedes verificar un dato, quítalo.
- Humanización obligatoria (sección anterior). Texto del post corto (gancho, 3 a 5 líneas con lo más útil, invitación a deslizar, 3 a 5 hashtags); el detalle va en el carrusel.

## Ampliación de DevUp (pedida por Miguel el 3-dic-2026)
DevUp debe mostrar igual o más conocimiento técnico que la cuenta personal. Además de A (agentes de WhatsApp), B (desarrollo de aplicaciones) y C (ciberseguridad), se añaden: D) nube y arquitectura (AWS primero, comparación con Azure y Google Cloud, servicios, arquitecturas de referencia, costos y FinOps); E) DevOps, Kubernetes y SRE; F) datos e IA aplicada (bases de datos, pipelines, RAG, evaluación de modelos, costos de IA); G) IA para programar y calidad de software (herramientas, pruebas, revisión de código, deuda técnica). Afirmación permitida, confirmada por Miguel: DevUp Consulting trabaja con AWS, Kubernetes y DevOps. Sigue prohibido inventar clientes, casos, resultados, precios, experiencia concreta ("lo hicimos con un cliente") y servicios de seguridad. Azure y Google Cloud solo como comparación con datos verificados, sin afirmar que se trabaja con ellas. Reparto: en cada 4 posts seguidos al menos 1 de B, 1 de C y 1 de D a G; la línea A, como máximo 1 de cada 3. Nivel técnico: nombres de servicios, versiones, límites, cifras con fuente, un comando o un esquema pequeño; voz de empresa ("nosotros").

## Fuente oficial pendiente de un permiso (decidido por Miguel el 16-dic-2026)
Cuando la página oficial quede esperando un permiso que nadie puede aprobar, se puede verificar el dato con dos fuentes secundarias independientes que coincidan y citen esa fuente oficial.
- Se publica solo lo que ambas confirman; si discrepan o solo hay una, ese dato se omite (si el post depende de él, no se programa).
- No se intenta abrir la misma página por otra vía (curl, caché o espejo).
- El resumen final dice qué datos salieron de fuentes secundarias y cuál fue la página oficial pendiente.
