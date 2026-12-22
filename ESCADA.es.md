# La escalera: del escalón 2 al escalón 5

**🇧🇷 [Português](ESCADA.md) · 🇺🇸 [English](ESCADA.en.md) · 🇪🇸 [Español](ESCADA.es.md)**

El escalón corresponde a la **tarea**, no a la persona. Puedes tener una tarea en el 5 y otra en el 2.

| Escalón | Nombre | Quién hace qué | Cómo sabes que subiste |
|---|---|---|---|
| 1 (AL1) | Tú haces todo | sin IA | — |
| 2 (AL2) | La IA te ayuda | haces el pedido en el chat, copias y pegas | el pedido que funciona está guardado en un archivo |
| 3 (AL3) | **Construyendo** | la IA hace la tarea en tu carpeta y tú apruebas el resultado | el archivo terminado está en la carpeta. Lo hizo la IA y tú no tuviste que copiar ni pegar |
| 4 (AL4) | **Monitoreando** | la IA hace la tarea y te muestra la prueba. Tú solo revisas la prueba | 3 ejecuciones seguidas pasaron la prueba y tú no corregiste nada |
| 5 (AL5) | **La IA hace lo que tú hacías** | se ejecuta a la hora programada y te avisa si falla | 7 días distintos sin correcciones, la alarma ya se probó y la última ejecución se hizo sin que tú estuvieras presente |

**Una tarea crítica se queda en el escalón 4.** Una tarea es crítica si afecta el dinero, a un cliente, la salud, un contrato o una publicación. La IA prepara el resultado y tú siempre lo revisas.

**Qué revisa el programa `subiu.py` en la carpeta de la tarea:**

- **Escalón 2:** `pedido.md` está completo.
- **Escalón 3:** está el archivo de entrega y hay al menos una ejecución hecha por la IA en `diario.csv`.
- **Escalón 4:** hay tres reglas o más en una lista en `AGENTS.md`. Cada línea de `prova.md` empieza con OK y ninguna tiene FALHOU. La IA hizo las últimas 3 ejecuciones, con prueba y sin correcciones.
- **Escalón 5:** esas condiciones se cumplen en 7 días distintos, está el archivo `alarme-testado.txt` y la última ejecución se hizo sin que tú estuvieras presente.

**Si haces una corrección, bajas de escalón.** Si tuviste que corregir algo, el conteo vuelve a empezar. Lo mismo pasa si una ejecución no supera la prueba.

AL1 a AL5 son los mismos niveles que se usan en otros kits de INEMA, como [Saia do chat](https://github.com/inematds/saia-do-chat/blob/main/ESCADA.md).

## El mismo número, dos escaleras

El curso Del chat al agente también tiene escalones, del 1 al 4. En el curso, el número indica el **módulo**. En esta escalera, indica **cuánto de una tarea ya hace la IA por su cuenta**. Por ejemplo, el módulo 2 del curso no corresponde al escalón 2 de esta escalera.

| Módulo del curso | Qué enseña | Te ayuda a llegar al escalón |
|---|---|---|
| Escalón 1 del curso: [terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/) | carpeta, reglas y primera tarea del agente | **3** y el inicio del **4** |
| Escalón 2 del curso: [Jarvis](https://inematds.github.io/do-chat-ao-agente-jarvis-v72/es/) | asistente con memoria y una rutina | **3** y **4** |
| Escalón 3 del curso: [colas](https://inematds.github.io/do-chat-ao-agente-filas-v72/es/) | lista de tareas, paso de aprobación y revisión al día siguiente | **4** y **5** |
| Escalón 4 del curso: [redes](https://inematds.github.io/do-chat-ao-agente-redes-v72/es/) | programación y aprobación antes de publicar | **4** (publicar es una tarea crítica) |

## La clase para subir a cada escalón

| Escalón al que quieres llegar | Clase | Ejercicio extra |
|---|---|---|
| 2 | [La carpeta es el contexto](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/aulas/pasta/) | [Secuencia 1, E1 y E2](https://github.com/inematds/jornada-agentes/blob/main/exercicios/es/01-oswork.md) |
| 3 | [Primero el agente lee, luego hace cambios](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/aulas/primeira-tarefa/) | [Secuencia 1, E3 y E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/es/01-oswork.md) |
| 4 | [AGENTS.md, Skills y memoria que puedes revisar](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/aulas/agents-md/) y [En qué pasos se pide aprobación](https://inematds.github.io/do-chat-ao-agente-filas-v72/es/aulas/portoes/) | [Secuencia 3, E5](https://github.com/inematds/jornada-agentes/blob/main/exercicios/es/03-filas.md) |
| 5 | [Programación con aprobación](https://inematds.github.io/do-chat-ao-agente-redes-v72/es/aulas/agenda-e-portao/) y [El día siguiente](https://inematds.github.io/do-chat-ao-agente-filas-v72/es/aulas/dia-seguinte/) | [Secuencia 2, E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/es/02-jarvis.md) |