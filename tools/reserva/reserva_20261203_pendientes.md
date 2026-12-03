# Posts listos pero sin cupo (Buffer gratis: 10 programados por canal) — 3-dic-2026
Verificados el 3-dic-2026. Programarlos al final de la cola cuando haya cupo; revisar antes que la fuente siga vigente.

## PERSONAL, español (hora base domingo 09:00; fecha tentativa 13-dic-2026)
Imagen ya subida: images/personal-v2/P-20261213_imagen.png (pose atencion). Alt: "Mismo uso de CPU, presión muy distinta: kubectl top marcó 2001m en las dos pruebas, la presión de CPU fue 0,33% frente a 99,63%. Avatar de fieltro de Miguel con cara de sorpresa."
Fuente: blog de Kubernetes, 1-dic-2026 (kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/).

Dos nodos con el mismo uso de CPU pueden estar en situaciones muy distintas.

El blog de Kubernetes (1 de diciembre de 2026) lo muestra con PSI, las métricas de presión que expone el kubelet y que son estables desde Kubernetes v1.36. En su prueba, kubectl top nodes marcó 2001m en las dos corridas. La presión de CPU fue de 0,33% en una y de 99,63% en la otra, donde había más pods compitiendo.

También probaron un límite de CPU bajo: el nodo mostró presión alta aunque el pod usaba muy poco.

Para mirarlo en tu clúster, el post usa este comando:
kubectl get --raw "/api/v1/nodes/NODO/proxy/stats/summary" | jq '{cores: (.node.cpu.usageNanoCores / 1e9), psi: .node.cpu.psi}'

Todavía no lo he corrido en un clúster mío. Lo primero que miraría son los nodos donde la CPU parece sana y aun así los usuarios se quejan de lentitud.

#Kubernetes #SRE #Observabilidad

## DEVUP, texto (línea E; fecha tentativa viernes 25-dic-2026 12:38)
Fuente: blog de Kubernetes, 23-nov-2026 (Kubernetes v1.38 Sneak Peek). Antes de programar: confirmar en kubernetes.io/releases si v1.38 salió el 16-dic y ajustar el texto.

Kubernetes v1.38: tres cosas para revisar antes de actualizar.

El blog de Kubernetes (23 de noviembre de 2026) adelantó la versión y la planeaba para el 16 de diciembre; confirma en kubernetes.io/releases que ya salió. Lo que dice el adelanto:
• Se eliminan las variables KUBECTL_REMOTE_COMMAND_WEBSOCKETS y KUBECTL_PORT_FORWARD_WEBSOCKETS, que permitían desactivar WebSockets en kubectl.
• Desde la v1.35, el kubelet no arranca en nodos con cgroup v1 salvo que se configure failCgroupV1: false. La opción sigue en 1.38, pero como arreglo temporal.
• La API EvictionRequest llega en alfa, detrás de un feature gate.

Nos parece razonable buscar esas variables en los scripts de CI y listar qué nodos siguen en cgroup v1 antes de subir de versión. No hemos probado la 1.38.

#Kubernetes #DevOps #SRE
