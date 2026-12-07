# Reserva CVE - DevUp

## Post 6b10ae9237ad1221ca12196b (pasado a borrador 2026-12-03 por la rutina CVE)
Fecha original: 2026-12-23T12:44:00-05:00 (17:44Z). Canal DevUp 6b0719b18541f09ecba04d5c. Sin imagen.
Motivo: cupo para el post de seguimiento "Actualización: Spring" del 3-dic-2026 (versiones corregidas verificadas en spring.io).

Texto completo:
Spring publicó 90 avisos de seguridad el 19 de noviembre de 2026, en 21 proyectos, según el resumen de HeroDevs (23 de noviembre de 2026). El resumen aclara que NVD aún no los había puntuado, así que la severidad es la que asigna Spring: 5 críticos, 24 altos.

Uno de los que detalla es el CVE-2026-59414 en Spring Boot: una barra final en la URL (por ejemplo /actuator/env/) puede saltarse las reglas de seguridad de EndpointRequest y PathRequest. Afecta a las versiones 2.7 a 4.1.

Según HeroDevs, la corrección de código abierto está en las ramas 4.0 y 4.1; para 2.7 a 3.5 solo hay corrección con soporte comercial. HeroDevs vende ese soporte, así que conviene confirmarlo en spring.io/security.

Si tienes una aplicación en Spring Boot, nos parece razonable revisar:
• Qué versión corre y si esa rama sigue recibiendo parches
• Si los endpoints de Actuator están expuestos fuera de la red interna
• Si las reglas de acceso dependen de coincidir rutas exactas

No hemos probado esos parches; esto es lo que dice el resumen.

#Ciberseguridad #SpringBoot #Java

## Post 6b120111714919c4a84c5c91 (pasado a borrador 2026-12-06 por la rutina CVE)
Fecha original: 2026-12-23T12:17:00-05:00 (17:17Z). Canal DevUp 6b0719b18541f09ecba04d5c. Sin assets.
Motivo: cupo para el post del CVE-2026-145650 (pnpm).

Texto completo:
Antes de darle permisos a un agente de IA, miramos qué subió en la lista de riesgos de OWASP.

Según el resumen de la Cloud Security Alliance (21 de octubre de 2026) sobre el OWASP Top 10 para aplicaciones con LLM 2026, la inyección de instrucciones sigue en el primer lugar y el exceso de agencia (Excessive Agency) pasó del sexto al tercero. Ese resumen lo lee como más atención de OWASP a lo que pasa cuando se le da autoridad operativa a un modelo.

Para un agente de WhatsApp que consulta pedidos o crea tickets, nos parece razonable:
• Darle solo las acciones que necesita, no acceso general al sistema
• Pedir aprobación de una persona antes de acciones que no se pueden deshacer
• Registrar qué herramienta llamó y con qué datos

No hemos leído el documento oficial de OWASP; esto sale del resumen de la CSA.

#Ciberseguridad #IA #OWASP #WhatsApp
