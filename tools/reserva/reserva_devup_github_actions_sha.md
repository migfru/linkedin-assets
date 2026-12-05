# Reserva DevUp: GitHub Actions fijadas por SHA (escrito 2026-12-05, no programado por falta de cupo)
Fuente: GitHub Docs, "Secure use reference" (sin fecha visible; leída el 2026-12-05). Línea C/E. Texto de una sola pieza, sin imagen. Reprogramar un viernes 12:30 aprox. cuando haya cupo; revisar de nuevo la página antes de usarlo.

Fijar las acciones de GitHub Actions a un commit es una de las medidas de seguridad más baratas de aplicar.

Según la documentación de GitHub (página "Secure use reference", sin fecha visible), fijar una acción de terceros a un SHA de commit completo ayuda a mitigar el riesgo de que alguien agregue una puerta trasera en el repositorio de la acción. Un tag puede moverse si ese repositorio se compromete. La misma página pide comprobar que el SHA venga del repositorio de la acción y no de un fork.

uses: actions/checkout@<SHA de 40 caracteres>

Otras dos notas de esa documentación:
• Dejar el permiso por defecto de GITHUB_TOKEN en solo lectura para el contenido del repositorio y subirlo por trabajo cuando haga falta
• Dependabot no crea alertas para acciones fijadas por SHA, así que nos parece razonable tener otra forma de enterarnos de versiones nuevas

La página también menciona un lockfile de dependencias del flujo, que reemplazaría al SHA en los repositorios que lo adopten. No hemos medido cuánto cuesta mantener esto; es razonamiento, no un resultado.

¿Cómo actualizan ustedes los SHA?

#GitHubActions #DevOps #Ciberseguridad #CadenaDeSuministro
