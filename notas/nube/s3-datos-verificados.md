# Amazon S3: datos verificados (3-dic-2026) para la seccion "Servicio de nube"
Verificado en esta sesion. Region de referencia AWS: US East (N. Virginia). Azure: East US, LRS, General Block Blob v2. Google: us-east1.
Los precios cambian: el post debe decir "precio de lista, diciembre de 2026" y NO incluye descuentos, Savings Plans, ni transferencia de salida.

## AWS S3 (AWS Price List API, publicationDate 2026-11-29T21:33:00Z)
Almacenamiento por GB-mes: Standard 0,023 (primeros 50 TB), 0,022 (siguientes 450 TB), 0,021 (mas de 500 TB); Standard-IA 0,0125; One Zone-IA 0,01; Glacier Instant Retrieval 0,004; Glacier Flexible Retrieval 0,0036; Intelligent-Tiering nivel frecuente 0,023 (primeros 50 TB). Glacier Deep Archive: NO verificado (no usar cifra).
Solicitudes S3 Standard: PUT/COPY/POST/LIST 0,005 por 1.000; GET y otras 0,004 por 10.000 (0,0004 por 1.000).
Standard-IA: PUT/COPY/POST/LIST 0,01 por 1.000; GET 0,01 por 10.000; recuperacion 0,01 por GB.
Glacier Instant Retrieval: recuperacion 0,03 por GB.
Intelligent-Tiering: monitoreo y automatizacion 0,0025 por 1.000 objetos al mes.
Transferencia de salida a internet: NO verificada (no usar cifra).

## Azure Blob Storage, East US, LRS (Azure Retail Prices API, fechas efectivas por fila)
Datos almacenados por GB-mes: Hot 0,0208 (0,019968 desde 51.200 GB; 0,019136 desde 512.000 GB); Cool 0,0152; Cold 0,0036; Archive 0,00099.
Operaciones: Hot escritura 0,05 por 10.000, lectura 0,004 por 10.000; Cool escritura 0,1, lectura 0,01; Cold escritura 0,18, lectura 0,1; Archive escritura 0,1, lectura 5,0.
Recuperacion por GB: Cool 0,01; Cold 0,03; Archive 0,02 (prioritaria 0,1).
Penalizacion por borrado temprano = precio de almacenamiento del nivel (Cool, Cold y Archive tienen duracion minima; confirmar los dias en la pagina de Azure antes de citarlos).

## Google Cloud Storage, us-east1 (cloud.google.com/storage/pricing; la pagina da GiB-hora; x730 = GiB-mes, calculo propio)
Standard 0,000027397 por GiB-hora (aprox. 0,020 por GiB-mes); Nearline 0,000013699 (aprox. 0,010); Coldline 0,000005479 (aprox. 0,004); Archive 0,000001644 (aprox. 0,0012). El mapeo clase-valor se infirio por orden en la tabla: confirmarlo antes de publicar.
Duracion minima: Standard ninguna; Nearline 30 dias; Coldline 90; Archive 365.
Operaciones por 1.000 (bucket de una region): Standard Clase A 0,005, Clase B 0,0004; Nearline 0,01 y 0,001; Coldline 0,02 y 0,01; Archive 0,05 y 0,05.
Recuperacion por GiB: Nearline 0,01; Coldline 0,02; Archive 0,05.

## Documentacion de AWS (docs.aws.amazon.com, sin fecha de pagina)
"Amazon Simple Storage Service (Amazon S3) is an object storage service..." La documentacion NO explica por que se llama asi; solo el nombre completo (tres S: Simple Storage Service). Si se quiere el origen del nombre, buscar fuente oficial (nota de prensa de 2006) o omitirlo.
Casos de uso citados: data lakes, sitios web, aplicaciones moviles, backup y restauracion, archivo, aplicaciones empresariales, IoT, analitica de big data.
Gestion: Lifecycle, Object Lock (WORM), Replication, Batch Operations, Versioning, notificaciones de eventos (SNS, SQS, Lambda), Storage Lens. Privado por defecto; Block Public Access activo por defecto.
Limites: objetos de 0 a 50 TB (nota: maximo real 53,7 TB = 10.000 partes x 5 GiB); consistencia fuerte lectura-despues-de-escritura para PUT y DELETE; configuracion de buckets con consistencia eventual; la API SOAP fue descontinuada (anuncio del 5-may-2025).
La documentacion no dice explicitamente "para que no sirve": lo de "no es un sistema de archivos ni almacenamiento de bloques" es razonamiento propio (objeto con clave, sin bloques ni POSIX); presentarlo como tal o contrastarlo con EFS y EBS.
Clases segun AWS: Standard (acceso frecuente), Intelligent-Tiering (patron desconocido), Express One Zone (latencia de un digito en ms), Standard-IA (poco frecuente, ms), One Zone-IA (poco frecuente, recreable), Glacier Instant Retrieval (archivo con acceso en ms, 90 dias minimo), Glacier Flexible Retrieval (minutos a horas, 90 dias), Glacier Deep Archive (180 dias).

## Estado (3-dic-2026)
Carrusel personal P-20261210_s3 (13 páginas) programado el 10-dic en Buffer (post 6b0e0bae56eae3eece4f6ea8) y tarjeta DevUp D-20261211_s3 el 11-dic (post 6b0727855e4da1697fd95216). Google Cloud Storage: precios por orden de la tabla de la página (mapeo no etiquetado en la extracción; coincide con las clases esperadas); Deep Archive, salida a internet y días mínimos de Azure no se usaron. Si pasan más de 7 días, volver a correr tools/precios/s3_aws_azure.py.
