# Escalones 2027: sal del escalón 2

[![Escalones 2027: sal del escalón 2](guia/assets/banner-es.jpg)](https://inematds.github.io/degraus-2027/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Escalones 2027 es un kit gratis para quienes usan la IA en el chat, copian la respuesta, la pegan en otro lugar y nunca han pasado de ahí. Ese es el escalón 2. Elige una de tus tareas y llévala del escalón 2 al 5. En el 3 construyes, en el 4 supervisas y en el 5 la IA hace lo que tú hacías y solo te avisa si algo falla. Cada escalón tiene un ejercicio, una prueba para saber si subiste y la clase correspondiente de Del chat al agente. Necesitas una computadora, Python 3.8 o una versión posterior y Claude Code o Codex.

## 📖 Guía de uso

**https://inematds.github.io/degraus-2027/guia/es/** es la guía completa, con una introducción y el paso a paso sin comandos.

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega este texto:

```text
Lee el repositorio https://github.com/inematds/degraus-2027 (el README, ESCADA.md y PLAYBOOK.md). Explícame en palabras sencillas los escalones 2, 3, 4 y 5. No instales ni cambies nada antes de que te diga que sí. Después, pregúntame cuáles son las tres tareas que más repito con IA, dime en qué escalón está cada una hoy y ayúdame a elegir una para subir de escalón. Cuando te diga que sí, descarga el kit en una carpeta mía, ejecuta las pruebas, crea la carpeta de la tarea y guíame por el playbook un paso a la vez. Espera mi respuesta antes de seguir. Al final de cada escalón, ejecuta subiu.py ver y muéstrame si subí, qué falta y el enlace a la clase. Si la tarea tiene que ver con dinero, clientes, salud, contratos o publicaciones, detente en el escalón 4. No programes, publiques ni pagues nada sin que te diga que sí.
```

## Las tres perspectivas

| Perspectiva | Dónde |
|---|---|
| **Hoja de ruta** (qué necesitas entender) | La [guía](https://inematds.github.io/degraus-2027/guia/es/) y la [escalera](ESCADA.es.md), con la clase para subir a cada escalón |
| **Playbook** (desde cero hasta programar la tarea) | [PLAYBOOK.md](PLAYBOOK.es.md) |
| **Kit** (listo para usar) | `subiu.py`, el ejemplo y las pruebas de este repositorio |

## Qué no hace

- Tu agente hace la tarea. El kit te guía y comprueba que exista la evidencia.
- El kit no evalúa la calidad del trabajo ni detecta errores en lo que anotaste en el registro.
- El kit no programa tareas automáticamente. La programación corresponde al paso 5 del playbook.

---

## Instalación técnica

Necesitas Python 3.8 o posterior y solo su biblioteca estándar. Funciona sin IA, sin internet y sin API. Se probó en Linux con Python 3.12 el 22/12/2026.

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 subiu.py escada
python3 subiu.py ver exemplos/resumo-de-pedidos
```

El kit responde en portugués. El ejemplo usa una tienda ficticia y está en el escalón 3 a propósito para mostrar qué falta para subir al 4.

| Archivo | Para qué sirve |
|---|---|
| `subiu.py` | Crea la carpeta de la tarea, registra cada ejecución y te dice en qué escalón estás, qué falta y qué clase te corresponde |
| `ESCADA.md` | Describe los escalones, la prueba de cada uno y el módulo del curso que le corresponde |
| `PLAYBOOK.md` | Te guía desde una carpeta vacía hasta una tarea que se ejecuta sola |
| `exemplos/resumo-de-pedidos/` | Contiene una tarea de ejemplo y su script de verificación |
| `tests/` | Contiene 20 pruebas que cubren cada escalón, los requisitos para subir, las tareas críticas, los errores al llenar la ficha y el script de verificación |

```bash
python3 -m unittest discover -s tests
```

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Elige una tarea que se repita y crea su carpeta | `python3 subiu.py novo minhas-tarefas/<nome>` | 🧠 tú |
| 2 | Llena la ficha y guarda el pedido (escalón 2) | Edita `ficha.txt` y `pedido.md` | 🧠 tú |
| 3 | La IA hace la tarea en la carpeta y tú apruebas el resultado (escalón 3) | El pedido del paso 3 del [playbook](PLAYBOOK.es.md) | 🤖 agente |
| 4 | La IA presenta la evidencia y tú solo revisas esa evidencia (escalón 4) | `python3 conferir.py` en la carpeta de la tarea | 🤖 agente · ⚙️ script |
| 5 | Programa la tarea y prueba la alerta (escalón 5). Una tarea crítica se queda en el escalón 4 | `rotina.sh` + cron | ⚙️ programador de tareas |
| 6 | Registra cada ejecución | `python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim` | 🧠 tú |
| 7 | Consulta tu escalón y la próxima clase | `python3 subiu.py ver <pasta>` | ⚙️ script |

---

Abierto y gratis en [INEMA.CLUB](https://inema.club).