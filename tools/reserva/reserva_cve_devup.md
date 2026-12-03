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
