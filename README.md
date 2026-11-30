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
- `tremo_master.svg/png`: referencia oficial plana a 5 colores.
- `tremo_1tinta`, `tremo_silueta`, `tremo_sticker` (contorno blanco para fondos oscuros).
- `tremo_vinilo_base.png`: base 3D para posts; `tremo_plastilina_base.png`: base para videos.
- `referencias/`: giro 360, expresiones, construcción y detalles (con fallas anotadas en la guía; el master manda).
No usar fieltro ni cartón para Tremo: son técnicas del avatar de la cuenta personal.
- Reglas y plantilla de prompt para vinilo: `tools/tremo_spec.json`. En `make_devup.py`, `"tremo": true` en una pieza pone el sticker abajo a la derecha.
