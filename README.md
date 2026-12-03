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

Comprobación final: ¿alguna frase serviría igual en otro post? Bórrala o hazla específica. ¿Dice algo de lo que Miguel o DevUp "hacen" o "ven" que nadie contó? Quítalo. ¿Cambió algún dato verificado? Si sí, revierte ese cambio.
