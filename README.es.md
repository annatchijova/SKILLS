# SKILLS — Conjunto de Skills de Disciplina de Ingeniería

**Idioma:** [English](README.md) · Español

Una colección de 93 skills que codifican ingeniería de software disciplinada, razonamiento forense y construcción orientada a seguridad — para Claude Code, Codex, Kimi y otros agentes de IA para código. En Claude Code, cada skill se activa automáticamente cuando la conversación coincide con sus condiciones de trigger, inyectando metodología sin que el usuario tenga que pedirla. Los agentes sin ese mecanismo de auto-activación igual pueden usar las mismas skills: apuntá un `AGENTS.md` o system prompt a los archivos `SKILL.md` correspondientes, o cargá uno directamente como contexto cuando aplican sus condiciones de trigger — la metodología de cada archivo es agnóstica del agente, aunque el mecanismo de carga no lo sea.

Estas skills forman un sistema coherente construido sobre la semiótica triádica de Charles Sanders Peirce y el bucle de inferencia abductiva (abducción → deducción → inducción). Cubren el ciclo de vida completo de ingeniería: investigación, construcción, parcheo, pruebas, auditoría y hardening.

**Una nota sobre las skills #91 y #92.** Las skills 1–90 son metodología de ingeniería: recomendadas como práctica general, independientemente de quién las use. Las skills 91 (`terminal-first`) y 92 (`working-on-main`) son distintas — codifican preferencias personales de operación de Anna, no una afirmación metodológica. Existen porque la hacen sentir más cómoda trabajando con un agente día a día; no se afirma que sean el enfoque más simple ni el que mejor encaje para nadie más. Si estás adoptando este conjunto, leé y evaluá la 91 y la 92 por sus propios méritos antes de instalarlas — puede que no encajen con cómo querés trabajar vos.

---

## Colección de evaluación Red Team

La colección separada [`red-team/`](red-team/README.es.md) reúne 79 skills de evaluación de seguridad reescritas con metodología y 28 copias de skills existentes. Sirve para revisiones autorizadas de repositorios, trabajo en laboratorios controlados y validación de detecciones. Leé la [guía en español](red-team/README.es.md), la [versión en inglés](red-team/README.md), el [mapa de cobertura de las fuentes](red-team/COVERAGE.md) y el [registro de validación](red-team/VALIDATION.md).

Elegí un solo alcance de descubrimiento por vez: `python3 -B red-team/catalog.py general` selecciona las 93 skills listadas acá; `python3 -B red-team/catalog.py red-team` selecciona la colección separada de 107. La carpeta por sí sola no configura el descubrimiento automático de un agente.

## Skills

| # | Skill | Categoría | Se activa cuando |
|---:|---|---|---|
| 1 | `abductive-engineering` | Razonamiento central | Debugging, análisis de causa raíz, respuesta a incidentes, o decisiones arquitectónicas bajo incertidumbre. |
| 2 | `red-team-auditing` | Razonamiento central | Auditorías de seguridad, revisión adversarial, modelado de amenazas, o análisis de invariantes. |
| 3 | `secure-by-construction` | Razonamiento central | Escribir, extender, refactorizar o revisar código con límites de seguridad. |
| 4 | `software-archaeology` | Razonamiento central | Modificar código legado, heredado o desconocido sin romper su comportamiento. |
| 5 | `diagnosing-bugs` | Razonamiento central | Investigar bugs difíciles y regresiones de rendimiento mediante probes controlados y tests de regresión. |
| 6 | `codebase-health-assessment` | Razonamiento central | Clasificar módulos muertos, fósiles, vivos y fuera de alcance antes de modificar un codebase. |
| 7 | `reverse-engineering` | Razonamiento central | Reconstruir sistemas no documentados, binarios, protocolos, formatos de archivo o APIs opacas sin fuente legible. |
| 8 | `daubert-defensible-writing` | Razonamiento central | Escribir hallazgos y reportes que separen evidencia, inferencia, incertidumbre y opinión. |
| 9 | `deterministic-core` | Determinismo e integridad | Producir decisiones reproducibles bit-a-bit y resistentes a manipulación con serialización canónica y sellado SHA-256. |
| 10 | `llm-out-of-the-loop` | Determinismo e integridad | Mantener las decisiones consecuentes fuera del camino del LLM, sellando resultados antes de la narración opcional. |
| 11 | `tamper-evident-audit-chain` | Determinismo e integridad | Construir o verificar logs append-only que detecten alteración, inserción, reordenamiento o eliminación. |
| 12 | `atomic-state-mutation` | Determinismo e integridad | Hacer que operaciones de múltiples escrituras a estado persistente sean todo-o-nada y aisladas de callers concurrentes. |
| 13 | `versioned-schema-evolution` | Determinismo e integridad | Evolucionar artefactos serializados con versiones de esquema explícitas sin romper datos existentes. |
| 14 | `surgical-patcher` | Parcheo y edición | Aplicar cambios anclados, verificados y reversibles en lugar de reescribir archivos fuente completos. |
| 15 | `audit-before-patch` | Parcheo y edición | Validar un hallazgo de auditoría contra el archivo actual antes de cambiar cualquier código. |
| 16 | `validate-at-the-boundary` | Input y datos | Validar input no confiable en el borde del sistema con errores claros. |
| 17 | `honest-degradation` | Input y datos | Manejar input degradado, legado, reconstruido o no verificable sin devolver resultados incorrectos que parecen plausibles. |
| 18 | `sql-aggregation-not-materialization` | Input y datos | Empujar conteos, sumas y agrupaciones a la base de datos en lugar de cargar filas en memoria. |
| 19 | `git-discipline` | Proceso | Mantener las sesiones de coding asistidas por IA recuperables, revisables y libres de reescritura insegura de historia. |
| 20 | `claim-provenance-discipline` | Gobernanza de evidencia | Preservar el origen, nivel epistémico, alcance y falsificador de cada afirmación a través de resúmenes y handoffs. |
| 21 | `attack-surface-triage` | Validación adversarial | Enumerar la superficie de un objetivo autorizado en una cola de candidatos reproducible y falsable — antes de cualquier payload. |
| 22 | `purple-team-exercise` | Validación adversarial | Convertir cada técnica en una hipótesis de detección, detonarla mínima y marcada, y medir qué vio el lado azul. |
| 23 | `detection-engineering` | Validación adversarial | Convertir un requisito de detección en una regla testeada, presupuestada y versionada — con un gemelo benigno que no debe disparar. |
| 24 | `agent-trust-boundaries` | Arquitectura de agentes | Mantener el contenido recuperado como dato, la autoridad de herramientas en política determinística, y romper la tríada no-confiable/datos-privados/salida externa. |
| 25 | `falsifiable-testing` | Verificación | Escribir tests que realmente puedan fallar — rojo primero, controles negativos, fuerza del oráculo, y flakes tratados como hallazgos. |
| 26 | `incident-timeline-reconstruction` | Gobernanza de evidencia | Ordenar eventos entre dominios de reloj, separar tiempo registrado de tiempo real, y etiquetar cada hueco por tipo. |
| 27 | `irreversible-action-gate` | Proceso | Clasificar acciones por reversibilidad y radio de impacto, y compuertarlas con preview, aserción de conteo y plan de deshacer escrito. |
| 28 | `dependency-provenance` | Cadena de suministro | Saber qué se despacha realmente, establecer la identidad del paquete antes que la confianza, y tratar los advisories como candidatos hasta demostrar alcanzabilidad. |
| 29 | `secret-lifecycle-discipline` | Credenciales | Tratar las credenciales como un ciclo de vida — redacción en el borde, rotación ensayada antes de necesitarla, rotar primero ante exposición. |
| 30 | `decision-record-discipline` | Proceso | Capturar fuerzas, alternativas rechazadas, supuestos que sostienen la decisión y disparadores de revisión mientras el contexto todavía existe. |
| 31 | `concurrency-reasoning` | Razonamiento central | Razonar sobre estado mutable compartido, invariantes y orden happens-before en vez de agregar un lock y confiar. |
| 32 | `forensic-logging-design` | Gobernanza de evidencia | Decidir qué registrar hoy para que la reconstrucción de mañana sea posible — decisiones, correlación y silencio legible. |
| 33 | `invariant-hunting` | Razonamiento central | Cazar violaciones de una invariante de seguridad declarada o implícita a través de una transición — una propiedad establecida en T0 que un cambio de estado posterior debe preservar. |
| 34 | `beyond-the-sink` | Razonamiento central | Una investigación se estanca — mirar más allá de la lista de keywords de sink-grep, la familia de preguntas agotada o una sola implementación cuando la capa obvia está seca. |
| 35 | `discriminating-proof` | Verificación | Convertir una hipótesis plausible en un veredicto ganado con el experimento más barato que pueda matarla — oráculo binario, valor canario, control negativo. |
| 36 | `forensic-persistence` | Razonamiento central | Una sesión de hunt, auditoría o debug devuelve cero hallazgos, las hipótesis se refutan una tras otra, o un objetivo parece demasiado endurecido para seguir. |
| 37 | `oracle-driven-fuzzing` | Verificación | Los bugs deben encontrarse con input generado — oráculos property-based, structure-aware, diferenciales y metamórficos, disciplina de corpus, shrinking y triage de crashes. |
| 38 | `parser-differential-hunting` | Validación adversarial | Dos componentes leen los mismos bytes y no coinciden — el checkpoint decide sobre un significado mientras el sink actúa sobre otro. |
| 39 | `authorization-surface-mapping` | Validación adversarial | Construir la matriz actor × recurso × acción y probar las celdas para las que nadie escribió un test — porque un check ausente no se ve. |
| 40 | `assume-breach-modeling` | Validación adversarial | Una posición ya está tomada — mapear qué alcanza esa identidad y encontrar el cuello de botella cuya eliminación corta más caminos. |
| 41 | `resource-exhaustion-review` | Input y datos | Un input pequeño compra una cantidad enorme de trabajo o memoria — ratios de asimetría, asignación no acotada, algoritmos superlineales, falta de backpressure. |
| 42 | `remediation-driven-reporting` | Validación adversarial | Escribir el reporte para que se arregle la clase, no la instancia — sobrevivir al triage, severidad ajustada al impacto demostrado, y verificar el parche contra la clase. |
| 43 | `finding-custody` | Gobernanza de evidencia | Un hallazgo confirmado después de reportarlo — instancia vs clase vs método, la ventana de patch-diffing, custodia del PoC, y una decisión de divulgación con disparador de revisión. |
| 44 | `data-leakage-hunting` | Machine learning | La única clase de bug cuyo síntoma es una mejor métrica — datos de evaluación que llegan al modelo por preprocesamiento, tiempo, grupos, duplicados o un test set gastado. |
| 45 | `training-run-provenance` | Machine learning | Determinismo donde sí es alcanzable — el artefacto, no el proceso: manifiesto sellado, no-determinismo nombrado, y una afirmación de reproducibilidad al escalón que la evidencia sostiene. |
| 46 | `model-evaluation-discipline` | Machine learning | Una evaluación que realmente puede fallar — baseline obligatorio, intervalo en vez de estimación puntual, peor slice en vez de media, y controles negativos. |
| 47 | `training-serving-parity` | Machine learning | Las features con las que se entrenó un modelo no son las que se le sirven — dos implementaciones de un mismo cálculo, y el default silencioso que responde con confianza sobre un vector nunca visto. |
| 48 | `beyond-the-fix` | Razonamiento central | Auditar las correcciones mismas — un parche prueba que alguien supo que ahí había algo mal, nunca que ahora esté bien; ocho formas en que un fix se queda corto, y el control pre-fix que las distingue. |
| 49 | `dual-use-behavior-adjudication` | Operaciones de seguridad | Decidir malicioso vs benigno cuando la herramienta misma es legítima — el problema del living-off-the-land, donde el veredicto vive en la procedencia, el baseline y la secuencia, nunca en el artefacto. |
| 50 | `threat-attribution-restraint` | Operaciones de seguridad | Resistir la pulsión de nombrar un actor — todo solape que apunta a APT-X es contacto entre datasets, no identidad de manos, y casi todo es barato de plantar. |
| 51 | `credential-material-triage` | Credenciales | Convertir "encontramos una credencial" en un hallazgo — como qué autentica, qué autoriza, por cuánto tiempo y cómo se revoca, sin inflar un hash en un compromiso. |
| 52 | `cloud-control-plane-reasoning` | Operaciones de seguridad | Razonar el compromiso cloud sobre el grafo de identidad y control-plane, no el diagrama de red — donde una key robada está a un AssumeRole de toda la cuenta. |
| 53 | `untrusted-sample-handling` | Operaciones de seguridad | Examinar un artefacto hostil de forma segura — nunca dejarlo ejecutar donde alcance algo real, nunca confundir lo que puede hacer con aquello a lo que apuntaba. |
| 54 | `exploitability-triage` | Operaciones de seguridad | CVSS no es riesgo — una vulnerabilidad es candidata hasta demostrar que el código vulnerable es alcanzable, alcanzado por input del atacante y explotable con las mitigaciones presentes. |
| 55 | `hypothesis-driven-hunting` | Operaciones de seguridad | Un hunt es una hipótesis falsable, no un barrido de keywords — definí antes de consultar qué lo refutaría y qué prueba realmente un "no encontré nada". |
| 56 | `intel-source-evaluation` | Operaciones de seguridad | Gradá la fuente y el indicador antes de actuar — un IOC es una afirmación con vencimiento; accionar intel sin gradar bloquea tráfico benigno y quema confianza. |
| 57 | `traffic-as-evidence` | Operaciones de seguridad | El tráfico es evidencia bajo los límites de cifrado y base rate, nunca un veredicto — el beaconing y los fingerprints son señales débiles cuyo sentido vive en el baseline. |
| 58 | `alert-triage-economics` | Operaciones de seguridad | La atención del analista es el recurso escaso — triage por pérdida esperada, no por el label de severidad; la cola que entrena el descarte es la vulnerabilidad real. |
| 59 | `container-trust-boundary` | Operaciones de seguridad | Un contenedor es aislamiento, no un borde de seguridad — el perímetro real es el kernel compartido, la procedencia de la imagen y la identidad de orquestación que porta. |
| 60 | `containment-under-uncertainty` | Operaciones de seguridad | Contené antes de conocer el alcance, en movimientos reversibles vs irreversibles — actuar avisa al adversario, esperar deja sangrar; que "no sé" no se vuelva "nada". |
| 61 | `acquisition-order-of-volatility` | Gobernanza de evidencia | Recolectá en orden de volatilidad o destruís lo que viniste a buscar — la RAM y el estado de red se evaporan al reiniciar, y recolectar altera la escena. |
| 62 | `pipeline-trust` | Cadena de suministro | El CI/CD corre código influenciable por el atacante con credenciales de producción — el build es un entorno de ejecución privilegiado, no config, y casi nunca está en el modelo. |
| 63 | `zero-trust-as-a-claim` | Operaciones de seguridad | "Zero trust" es una propiedad por request a verificar, no un producto — encontrá la confianza implícita que sobrevive: una red plana, un mesh que autentica pero no autoriza. |
| 64 | `recovery-integrity` | Operaciones de seguridad | Un backup que no probaste restaurable e intacto es una esperanza, no una recuperación — y suele estar dentro del blast radius con las mismas credenciales. |
| 65 | `control-effectiveness-vs-existence` | Verificación | Un control que existe no es un control que funciona — compliance atestigua presencia, seguridad exige resistencia a la amenaza que el control nombra. |
| 66 | `crypto-misuse-reasoning` | Criptografía | El peligro es el mal uso, no el algoritmo — "usamos AES" no dice nada; los quiebres son nonce reusado, ECB, ciphertext sin autenticar, un KDF casero, un downgrade. |
| 67 | `social-engineering-plausibility` | Operaciones de seguridad | Un exploit de confianza humana no se arregla con un control técnico — el objetivo decidió razonablemente sobre contexto fabricado; mové la defensa al proceso, no a la persona. |
| 68 | `deception-signal-quality` | Operaciones de seguridad | Un señuelo sirve sólo si nada legítimo lo toca — diseñá el honeytoken para que un disparo sea verdadero-positivo por construcción, el inverso de una alerta ruidosa. |
| 69 | `ot-safety-first-threat-model` | Operaciones de seguridad | OT invierte la tríada — disponibilidad y seguridad física primero, donde parchear o escanear puede frenar un proceso o lastimar a alguien; no importes reflejos de IT sin chequear. |
| 70 | `client-side-trust-boundary` | Operaciones de seguridad | El código y los datos en un dispositivo del usuario son del adversario — un chequeo, secreto u ofuscación del lado del cliente es una sugerencia, no un control; rehacé cada decisión en el servidor. |
| 71 | `root-of-trust-reasoning` | Determinismo e integridad | No podés verificar un sistema desde adentro — un compromiso por debajo de tu punto de observación controla lo que ves; anclá la integridad a una raíz por debajo de la capa que podría mentir. |
| 72 | `data-provenance-mapping` | Gobernanza de evidencia | No podés borrar, proteger ni acotar la brecha de datos cuyo flujo real nunca mapeaste — la copia olvidada en un log, un backup o un proveedor es el DSAR fallido. |
| 73 | `variant-analysis` | Validación adversarial | Un bug conocido (CVE/advisory/commit de fix) o uno que acabás de encontrar — extraer el invariante violado, cazar la misma clase en dependencias compartidas y sinks hermanos, y resolver dedupe y cobertura del fix antes de reportar. |
| 74 | `dont-fall-in-love-with-the-bug` | Validación adversarial | Un hallazgo reproduce y está por escribirse — el gate que te hace ganarte el reporte: causa raíz, barrido de variantes, bypass del fix, radio de impacto y severidad contra un comparable nombrado. |
| 75 | `frontend-accessibility-by-construction` | Frontend & UX | Componentes interactivos construidos operables y perceptibles desde el origen — HTML nativo y operabilidad por teclado primero, ARIA solo donde el HTML no alcanza, nunca como parche. |
| 76 | `non-overwhelming-ux` | Frontend & UX | Carga cognitiva, sensorial y de elección en un flujo — fundamentada en WCAG 2.2/COGA, útil para cualquier usuario bajo estrés o atención dividida, no solo para neurodivergentes. |
| 77 | `resilient-ui-states` | Frontend & UX | Loading/success/empty/error son estados obligatorios, ninguno opcional — error boundaries acotados, mensajes específicos, y validación de formularios que nunca descarta lo que el usuario ya cargó. |
| 78 | `frontend-component-boundaries` | Frontend & UX | Boundaries de componentes por cohesión, comportamiento, semántica, reuso y razón compartida de cambio — no una regla mecánica de "una responsabilidad" que fragmenta de forma ceremonial. |
| 79 | `frontend-performance-budgets` | Frontend & UX | Métricas de resultado (LCP/INP/CLS) trazadas a su presupuesto de recurso causal (JS enviado, imágenes, fuentes, terceros, hidratación) — fijado antes de programar, no medido después. |
| 80 | `frontend-testing-strategy` | Frontend & UX | Asignación por Testing Trophy (static > unit > integration > E2E) y aserciones sobre lo que el usuario percibe — selectores por role/label, nunca estado interno. |
| 81 | `cloud-architecture-selection` | Process | Deriva la infraestructura de constraints duros y capacidades requeridas, nunca de popularidad de marca — selecciona capacidades antes que productos, y nunca trata un precio/SKU/límite como verdad permanente. |
| 82 | `writing-agents-md` | Process | Un AGENTS.md que cambia el comportamiento — invariantes falseables con mecanismo de enforcement nombrado y un "por qué" específico, fundados en incidentes reales del repo, no un checklist genérico que cualquier repo podría tener. |
| 83 | `distributed-write-atomicity` | Determinism & integrity | Cuando dos efectos no pueden compartir una transacción, diseñá el estado intermedio, la reentrega y la deduplicación explícitamente — outbox pattern, garantías en capas (delivery/processing/business-effect), idempotency keys forzadas por unique constraint, no por check de aplicación. |
| 84 | `live-contract-compatibility` | Determinism & integrity | ¿Pueden productor/consumidor vN y vN+1 coexistir mientras ambos están vivos? Expand → Migrate → Contract gateado por evidencia de tráfico, nunca por tiempo transcurrido; identidad por field number en protobuf; todo match exhaustivo necesita un brazo default. |
| 85 | `readme-architecture` | Process | Ordená un README/delivery de project-sprint por dependencia cognitiva del lector (problema → modelo mental → comportamiento → diferenciador → mecanismo → evidencia → profundidad), no por importancia arquitectónica — nunca borres profundidad técnica, ruteala a un Technical README. |
| 86 | `destination-driven-construction` | Process | Construí hacia un producto ambicioso elegido, en niveles coherentes, cada uno con los invariantes que va a necesitar después desde el inicio — nunca sugieras scoping tipo MVP salvo que se pida; review adversarial por nivel, testing integrado recién en el horizonte de tiempo. |
| 87 | `debt-closure-discipline` | Process | La prioridad determina orden de resolución, no permiso para acumular indefinidamente — todo item conocido termina resuelto, explícitamente rechazado con razón, o documentado como abierto; "documentado" no es "resuelto". |
| 88 | `honest-technical-oratory` | Process | Presentá un proyecto en vivo bajo un límite de tiempo real — sin exagerar ("fatal errors" según YC), sin abrir con caveats, lenguaje llano calibrado a la audiencia sin volverse falso, "no sé" en vez de improvisar una respuesta en Q&A. |
| 89 | `language-selection` | Process | Elegí un lenguaje, DSL, lenguaje de consulta/policy, o sistema de prueba a partir de las fuerzas concretas del problema, nunca por familiaridad del modelo o por lo que el humano ya conoce — el modelo expande el espacio de candidatos (incluyendo lenguajes que el humano nunca usó), el humano es dueño del trade-off; los desempates pesan el costo de mantenimiento total bajo asistencia real de agentes, no la fluidez previa de sintaxis. |
| 90 | `known-defect-disposition` | Process | La severidad controla la urgencia de respuesta, no autoriza negligencia — P2/P4 son defectos conocidos que requieren disposición, no un backlog silencioso; diferir exige antes un análisis de escalamiento (¿la interacción, composición o control adversarial puede subir la severidad?) y un registro estructurado en `PENDING_BUGS.md` con razón, exposición aceptada y trigger de revisión. "No bloquea el trabajo actual" es planificación, no una disposición. |
| 91 | `terminal-first` | Interacción del agente | Operar una computadora/servicio/dashboard en nombre de un usuario con alta necesidad de asistencia — jerarquía de ejecución CLI/API/script antes que cualquier GUI, delegación de navegador operado por el agente antes que operado por la persona, un paso a la vez sin asumir memoria de la UI cuando la persona debe actuar en persona, y detenerse a re-anclar en vez de repetir con otras palabras cuando un paso no funcionó. |
| 92 | `working-on-main` | Interacción del agente | Varios agentes trabajando directo sobre `main` en los repos propios en solitario, al estilo línea de cocina — cada uno dueño de su parte, ninguno asume que el paso anterior de otro está bien hecho, coordinación por copy-paste o un `.md` compartido; tag de freeze pusheado al remoto antes de cualquier cambio importante; rama solo cuando algo ya funciona y se extiende en una dirección genuinamente experimental. |
| 93 | `guts` | Gobernanza de evidencia | Seguir datos no confiables a través de artefactos derivados, residuos, reingesta y supervivencia preservando la procedencia de la evidencia; se activa ante pérdida de procedencia, envenenamiento de memoria, residuos fecales/caca y logs reingeridos. |

### Bucle de percepción frontend / UX

Seis skills, una pregunta cada una, ordenadas como un ser humano realmente se
encuentra con una interfaz — desde "¿puedo percibirla y operarla?" hasta
"¿podemos demostrar que se comporta como el usuario la percibe?":

```
INTERFAZ HUMANO / SISTEMA
        │
        ├── frontend-accessibility-by-construction
        │       └── ¿puede percibirlo y operarlo?
        │
        ├── non-overwhelming-ux
        │       └── ¿puede comprenderlo y sostener la tarea?
        │
        ├── resilient-ui-states
        │       └── ¿entiende en qué estado está el sistema?
        │
        ├── frontend-component-boundaries
        │       └── ¿la implementación conserva unidades coherentes?
        │
        ├── frontend-performance-budgets
        │       └── ¿el costo técnico viola la experiencia prometida?
        │
        └── frontend-testing-strategy
                └── ¿podemos demostrar el comportamiento que percibe?
```

Ninguna de las seis duplica `client-side-trust-boundary` ni
`validate-at-the-boundary` — esas dos gobiernan confianza y validación de
input; este bucle gobierna percepción, carga, legibilidad de estado,
estructura, costo y prueba, para un usuario que se asume honesto.

### Bucle de validación adversarial

`attack-surface-triage` abre el bucle y `red-team-auditing` es el paso de
confirmación; las skills de caza alimentan candidatos, y las de impacto y
contención devuelven el hallazgo confirmado al lado azul:

```
                 attack-surface-triage → candidatos rankeados
                              │
   ┌──────────────────────────┼──────────────────────────┐
   │  de dónde salen los candidatos (la caza)            │
   │  invariant-hunting · parser-differential-hunting    │
   │  authorization-surface-mapping · beyond-the-sink    │
   │  oracle-driven-fuzzing · resource-exhaustion-review │
   │  beyond-the-fix (the fix history is the map)        │
   └──────────────────────────┼──────────────────────────┘
                              ▼
      discriminating-proof → red-team-auditing → confirmado / refutado
                              │                        │
                              │        forensic-persistence (refutado → otro eje)
                              ▼
      assume-breach-modeling → impacto, cuellos de botella, contención
                              ▼
      purple-team-exercise → gaps de detección
                              ▼
      detection-engineering → regla probada → (el retest cierra el bucle)

   cuando el objetivo es de otro:
      remediation-driven-reporting → se arregla la clase, no la instancia
      finding-custody → lo que NO dijiste, y qué reabre la decisión
```

Todo lo que en esta biblioteca está del lado ofensivo existe para producir un
artefacto defensivo: un límite, un mamparo, un test negativo generado, o una
regla que disparó por el motivo correcto.

### La costura de machine learning

ML rompe tres supuestos sobre los que se apoya el resto de la biblioteca: el
test es una métrica y no un pass/fail, los datos son el programa real, y la
clase de bug de mayor severidad *sube* la métrica. Las skills 44–47 los
restauran, y se encuentran con `deterministic-core` en un límite preciso:

```
corrida de entren.  →   artefacto congelado →  inferencia  →   decisión
no determinista         hasheado, inmutable    determinista    exacta
training-run-           la costura             mismo artefacto deterministic-core
provenance                                     + input         aplica sin cambios
       ↑                        ↑                   ↑
data-leakage-hunting   training-serving-parity   model-evaluation-discipline
(¿el número es real?)  (¿el input servido es     (¿el número es una
                        el input entrenado?)      medición?)
```

El determinismo no deja de ser alcanzable en ML — deja de serlo *aguas arriba
del artefacto*. Todo lo que está aguas abajo se sostiene al mismo estándar que
cualquier otro camino de salida consecuente acá.

---

## Estructura del repositorio

Cada skill vive en su propio directorio y es un único archivo autocontenido:

```
<nombre-skill>/
  SKILL.md      # Frontmatter YAML (name + description) seguido de la metodología completa
```

El campo `description` es la superficie de activación — debe nombrar las
situaciones, formulaciones y artefactos que deberían activar la skill, y debe
mantenerse por debajo de 1024 caracteres. El cuerpo se carga recién cuando la
skill se activa.

La mayoría de las skills incluyen solo `SKILL.md`. Una skill puede sumar un
subdirectorio `references/` para material de referencia largo que no debería
vivir en el cuerpo siempre cargado (ej. `language-selection/references/
candidate-index.md`, una tabla de consulta que se lee solo al surgir
candidatos, no lectura obligatoria); se agrega `scripts/` de forma análoga si
una skill futura necesita helpers ejecutables.

---

## Principios de diseño

- **Sin LLM en el camino de decisión.** Las salidas consecuentes se sellan determinísticamente antes de llamar a cualquier modelo.
- **Abducción antes que deducción.** Todo diagnóstico genera una hipótesis falsificable, deriva una predicción testeable, y la confirma o refuta contra el sistema real.
- **Navaja de Eco.** Antes de actuar sobre cualquier hipótesis, intentar refutarla. Una hipótesis refutada es un resultado, no un fracaso.
- **Degradación honesta sobre falsa confianza.** Tres estados, no dos: PASS / WARN / FAIL. ABSTAIN es un veredicto válido.
- **Parcheo quirúrgico sobre reescritura.** Regenerar un archivo desde memoria es la mayor fuente de regresiones silenciosas.
- **Nunca confiar en un verde que no viste en rojo.** Un test — o una regla de detección — que jamás falló por el motivo correcto no mide nada.
- **La autoridad viene del canal, no del contenido.** Documentos recuperados, salida de herramientas y resúmenes de otros agentes son datos; ninguno puede otorgarse permisos a sí mismo.
- **Compuertas proporcionales antes de acciones irreversibles.** Previsualizar los objetivos exactos, declarar el conteo esperado antes de verlo, y escribir el plan de deshacer antes de actuar — no después.
- **El rojo existe para producir azul.** El hallazgo confirmado no es el entregable; lo son el límite, el mamparo, el test negativo generado y el requisito de detección.
- **No se puede grepear una ausencia.** Los checks faltantes, las celdas no enumeradas y los límites no escritos son invisibles en un diff — se encuentran enumerando lo que el sistema afirma hacer cumplir y probando los huecos.
- **Un hallazgo no termina cuando se parchea.** La instancia muere con el fix; la clase no. Reportar, custodiar, y la decisión de no publicar tienen cada una su propia disciplina.
- **Un resultado demasiado bueno es un reporte de bug.** En cualquier otro dominio un defecto hace que algo falle; el leakage hace que todo se vea mejor, así que la alarma tiene que invertirse.
- **Un fix prueba el pasado, no el presente.** Que alguien lo haya arreglado significa que arregló eso y nada más — el archivo parcheado es el código menos revisado del repo y el lugar más probable del próximo bug.

---

## Relacionado

- [vigia-intent-analysis](https://github.com/annatchijova/vigia-intent-analysis) — Motor de análisis forense de intención VIGÍA (SANS FIND EVIL project-sprint 2026). Estas skills codifican sus invariantes de ingeniería.
