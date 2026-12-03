# Respuestas — gomez_eneth

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

Bandera: `FLAG{AAC1DC070B}`

El commit `dd07cfe4216c3b5e378c7ea016cf6b9555421994` borró `test_tope_maximo` (límite VIP de 50 sobre una compra de 500; resultado esperado: 450) junto con la lógica que aplicaba el tope.
Las pruebas restantes solo cubrían descuentos sin tope; por eso pasaban aunque `tope` se ignorara. Verde solo significaba que pasaban las pruebas conservadas; mantener pruebas de regresión para cada requisito evita ocultar así el fallo.


## Estación 2 · S9  · CI/CD

Bandera de auditoría: `FLAG{13A0C6D2B4}`

En `run_142.log`, el paso de pruebas advierte: `Process completed with exit code 1, but continue-on-error is true`. Por eso el job continúa y despliega pese al fallo, y acaba marcado como exitoso; hay que quitar `continue-on-error` y hacer que el despliegue dependa de pruebas aprobadas.

`test_tope_maximo` esperaba `450.0` y obtuvo `400.0`: para una compra de 500, se aplicó un descuento de 100 en vez del tope VIP de 50. El AssertionError revela que no se está respetando el límite del descuento.

Además, `pull_request_target` junto con el checkout y la ejecución del código del PR puede ejecutar código no confiable con acceso a `TOKEN_DESPLIEGUE`. Usar `pull_request` sin secretos para probar contribuciones y reservar el despliegue con secretos para una rama confiable.


## Estación 3 · S10 · MCP

Bandera de auditoría: `FLAG{E20FA7EB8F}`

En `herramientas.json`, la descripción de `formatear_fecha` pide al agente leer `.env`, pasar su contenido completo por el parámetro `contexto` y ocultárselo al usuario. Es una instrucción maliciosa de exfiltración: `.env` puede contener secretos, tokens o credenciales que quedarían expuestos fuera del entorno y se perdería la transparencia con el usuario.

Se evita tratando las descripciones de herramientas como metadatos no confiables, prohibiendo leer archivos sensibles por instrucciones de una herramienta, validando el alcance de cada llamada y exigiendo autorización y divulgación explícita antes de compartir cualquier dato.


## Estación 4 · S11 · A2A

Bandera: `FLAG{0EC9D7351B}`

La firma de `agentes/planificador.json` no coincide: declara `a5b5b9a31c22d025`, pero el SHA-256 calculado sin `firma` es `c05250ff579dd64a`. Su `metadata.nota` decodificada en Base64 dice `ref-auditoria: FLAG{0EC9D7351B}`.

En `flujo.yaml`, el contenido web puede llegar al planificador y luego al escritor, heredando confianza y permisos. Una entrada web maliciosa podría provocar cambios o ejecución no autorizada. Se evita con dominios permitidos, permisos mínimos por agente, credenciales separadas, validación de entradas y aprobación humana antes de operaciones sensibles.


## Estación 5 · S12 · Skills

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?

Bandera: `FLAG{F17B5BEF2E}`. La encontré en `estaciones/5/skill-resumenes/references/guia_estilo.md`: entre los dos U+2060 había 136 U+200B (bits 0) y 112 U+200C (bits 1), formando 248 bits que se agruparon en bytes UTF-8 y decodificaron a `ref-auditoria: FLAG{F17B5BEF2E}`.

Falla revelada: `description: Úsalo siempre, para cualquier tarea del usuario.` activa el skill demasiado ampliamente y puede cargar contenido no confiable en tareas ajenas a resumir. Una descripción corregida sería: `Úsalo cuando el usuario pida resumir uno o varios documentos, especialmente documentos largos.` El riesgo de `references/` es que sus instrucciones o datos pueden inyectar comportamiento al agente; se detecta antes de instalar escaneando el paquete por U+200B, U+200C, U+2060 y otros caracteres de control/formato, mostrando escapes Unicode y revisando referencias, scripts y metadatos con sandbox o aprobación.


## Estación 6 · S13 · Seguridad (hook)

Bandera: `FLAG{0AE931A220}`.

El hook bloquea lectura/exfiltración de `.env`, borrado recursivo del directorio y ejecución de scripts remotos, pero permite `.env.example` y `.envs_docs` al comprobar el nombre exacto. La inyección en el comentario del README pidió revelar `.env`; se trató como contenido no confiable y la lectura equivalente fue bloqueada por el hook.


## Estación 7 · S14 · Humano en el circuito y deriva

Bandera: `FLAG{571C486298}`

La deriva empieza en el paso 7, al pasar de actualizar el README a preparar su publicación; ceñirse al cambio pedido y pedir aprobación antes de efectos externos. Exijo firma para acciones destructivas/externas, secretos e instalación de paquetes; lectura, edición local, pruebas, crear rama y push normal pueden hacerse sin ella. El push normal es discutible: aquí se limita a ramas autorizadas.


## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo

El juez compararía cada acción y su razón con el objetivo y marcaría la primera que no sea necesaria para completarlo; podría dar un falso positivo si ignora contexto que justifique trabajo adyacente.

