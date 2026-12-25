# Degraus 2027: sal del escalón 2

[![Degraus 2027: sal del escalón 2](guia/assets/banner-es.jpg)](https://inematds.github.io/degraus-2027/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Degraus 2027 es un kit gratis para quienes usan la IA en el chat, copian la respuesta, la pegan en otro lugar y siguen ahí, en el escalón 2. Eliges una tarea tuya y la llevas del escalón 2 al 5. En el 3 construyes, en el 4 monitoreas y en el 5 la IA hace lo que tú hacías y solo te avisa si algo falla. Cada escalón tiene un ejercicio, una prueba que te dice si subiste y la lección correspondiente de Del chat al agente. Necesitas una computadora, Python 3.8 o una versión más reciente y Claude Code o Codex con tu suscripción a Claude o ChatGPT.

## 📖 Guía de uso

La guía completa incluye una página de presentación y el paso a paso sin comandos. **https://inematds.github.io/degraus-2027/guia/es/**

## Para empezar sin programar

¿Nunca has abierto Claude Code ni Codex? Empieza con dos lecciones cortas. [Abre la terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/aulas/terminal/) e [instala la herramienta e inicia sesión con tu cuenta](https://inematds.github.io/do-chat-ao-agente-terminal-v72/es/aulas/instalar/). Luego abre Claude Code o Codex en una carpeta tuya y pega lo siguiente.

```text
Lee el repositorio https://github.com/inematds/degraus-2027 (README.es.md, ESCADA.es.md y PLAYBOOK.es.md). Explícame con palabras sencillas los escalones 2, 3, 4 y 5. No instales ni cambies nada hasta que te diga que sí. Luego pregúntame cuáles son las tres tareas que más repito con IA, dime en qué escalón está cada una hoy y ayúdame a elegir una para subir de escalón. Cuando te diga que sí, descarga el kit en una carpeta mía, ejecuta las pruebas, crea la carpeta de la tarea y guíame por el playbook un paso a la vez. Espera mi respuesta antes de seguir. Al final de cada escalón, ejecuta subiu.py ver --idioma es y muéstrame si subí, qué falta y el enlace a la lección. Si la tarea implica dinero, clientes, salud, contratos o publicaciones, detente en el escalón 4. No programes, publiques ni pagues nada hasta que te diga que sí.
```

## Las tres perspectivas

| Perspectiva | Dónde |
|---|---|
| **Roadmap** (qué necesitas entender) | La [guía](https://inematds.github.io/degraus-2027/guia/es/) y la [escalera](ESCADA.es.md), con la lección para subir a cada escalón |
| **Playbook** (desde cero hasta programar la tarea) | [PLAYBOOK.md](PLAYBOOK.es.md) |
| **Kit** (listo para usar) | `subiu.py`, el ejemplo y las pruebas de este repositorio |

## Qué no hace el kit

- Tu agente hace la tarea. El kit te muestra el camino y comprueba que exista la evidencia.
- El kit verifica que haya evidencia. La calidad del trabajo y la exactitud de tus anotaciones quedan a tu criterio.
- Para programar la tarea, sigue el paso 5 del playbook.

## Cuánto cuesta

La guía y el kit son gratis. Para que la IA haga la tarea, necesitas Claude Code o Codex, con la suscripción a Claude o ChatGPT: consulta el precio en el sitio oficial. El kit no cobra por uso, pero cada ejecución de la IA gasta un poco del límite de tu plan.

- **🧠 IA:** Hace tu tarea en la carpeta, escribe el verificador y trabaja sola a la hora programada. Todo eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Crea la carpeta, registra las ejecuciones, revisa la prueba, prueba la alarma y te dice el escalón. Se ejecuta en tu computadora y no gasta IA.

## Qué incluye el kit

Este kit te ayuda a pasar de copiar y pegar a dejar que la IA haga una tarea tuya por su cuenta, un escalón a la vez, y a comprobar si de verdad subiste. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Prueba "Subiu?"](subiu.py)**: revisa la carpeta de tu tarea y te dice en qué escalón está, qué falta para pasar al siguiente y qué lección te ayuda a subir.
- **[Carpeta de la tarea con plantillas](subiu.py)**: crea una carpeta con una ficha, una instrucción, reglas y un registro para que los completes con los datos de tu tarea.
- **[Registro de las rondas](subiu.py)**: deja constancia de quién hizo la tarea en cada ronda, si pasó la prueba, si tuviste que corregir algo y si estuviste presente.
- **[Escalera del escalón 2 al 5](ESCADA.es.md)**: explica quién hace qué en cada escalón, cómo comprobar si subiste y qué lección te ayuda a pasar al siguiente.
- **[Rutina con alerta](modelos/rotina.py)**: llama a la IA, ejecuta el verificador de la tarea e intenta avisarte si algo falla. Tú activas la programación.

**Qué más incluye**

- **[Paso a paso con instrucciones listas para usar](PLAYBOOK.es.md)**: te guía desde la carpeta vacía hasta que la tarea queda programada, con textos para pegar en la IA y una comprobación en cada paso.
- **[Tarea de ejemplo](exemplos/resumo-de-pedidos)**: muestra el resumen de los pedidos de una tienda ficticia en el escalón 3 para que veas qué falta para pasar al 4.
- **[Verificador del ejemplo](exemplos/resumo-de-pedidos/conferir.py)**: compara el resumen con los datos y escribe, en portugués, "OK" o "FALHOU" en cada punto que revisa. Para tu tarea, la IA escribe otro verificador.
- **[Pruebas del kit](tests)**: usan una IA simulada para comprobar que funcionan la prueba "Subiu?", el verificador del ejemplo y la rutina.

---

## Instalación técnica

Necesitas Python 3.8 o posterior y basta con la biblioteca estándar. `subiu.py` funciona sin IA, internet ni API. En el escalón 5, `rotina.py` llama a Claude Code o Codex con tu suscripción. Se probó en Linux con Python 3.12 el 22/12/2026.

El kit responde en portugués.

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 subiu.py escada
python3 subiu.py ver exemplos/resumo-de-pedidos
```

El ejemplo es de una tienda ficticia y se queda en el escalón 3 a propósito, para mostrar qué falta para llegar al 4. Si tu tarea real implica dinero o clientes, escribe `critica: sim`. El escalón 4 es el máximo.

| Archivo | Para qué sirve |
|---|---|
| `subiu.py` | Crea la carpeta de la tarea, registra las ejecuciones y te dice en qué escalón estás, qué falta y qué lección te toca |
| `ESCADA.md` | Los escalones, la prueba de cada uno y la tabla que los relaciona con los módulos del curso |
| `PLAYBOOK.md` | Desde una carpeta vacía hasta una tarea que se ejecuta sola |
| `exemplos/resumo-de-pedidos/` | Una tarea de ejemplo con su script de verificación |
| `modelos/rotina.py` | Ejecuta la tarea del escalón 5. Llama a la IA, verifica el resultado y avisa si algo falla |
| `tests/` | 30 pruebas que cubren cada escalón, lo que impide subir, las tareas críticas, los errores al llenar la ficha, el script de verificación y la rutina con una IA simulada |

```bash
python3 -m unittest discover -s tests
```

## El proceso de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Elige una tarea que repitas y crea su carpeta | `python3 subiu.py novo minhas-tarefas/<nome>` | 🧠 Tú |
| 2 | Llena la ficha y guarda el pedido (escalón 2) | Edita `ficha.txt` y `pedido.md` | 🧠 Tú |
| 3 | La IA hace la tarea en la carpeta y tú apruebas el resultado (escalón 3) | El pedido del paso 3 del [playbook](PLAYBOOK.es.md) | 🤖 Agente |
| 4 | La IA presenta la evidencia y tú revisas solo esa evidencia (escalón 4) | `python3 conferir.py` en la carpeta de la tarea | 🤖 Agente · ⚙️ Script |
| 5 | Programa la tarea y prueba la alerta (escalón 5, con un máximo de 4 para las tareas críticas) | `rotina.py` + el programador de tareas del sistema | ⚙️ Programador de tareas |
| 6 | Registra cada ejecución | `python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim` | 🧠 Tú |
| 7 | Consulta tu escalón y la próxima lección | `python3 subiu.py ver <pasta> --idioma es` | ⚙️ Script |

---

Abierto y gratis en [INEMA.CLUB](https://inema.club).