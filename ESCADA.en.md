# The ladder from step 2 to step 5

**🇧🇷 [Português](ESCADA.md) · 🇺🇸 [English](ESCADA.en.md) · 🇪🇸 [Español](ESCADA.es.md)**

Each **task** has its own step. You can have one task at step 5 and another at step 2.

| Step | Name | Who does what | How you know you’ve moved up |
|---|---|---|---|
| 1 (AL1) | You do everything | You work without AI | — |
| 2 (AL2) | AI helps | You ask in chat, then copy and paste | You’ve saved a prompt that works in a file |
| 3 (AL3) | **Building** | AI does the task in your folder and you approve the result | AI created the finished file in your folder without any copying and pasting on your part |
| 4 (AL4) | **Monitoring** | AI does the task and brings you the evidence. You only check the evidence | Three runs in a row passed the check, and you made no corrections |
| 5 (AL5) | **AI does what you used to do** | The task runs on schedule and alerts you if it fails | You went 7 different days without making a correction, tested the alert, and let the last run happen while you were away |

**Critical tasks stop at step 4.** A task is critical if it involves money, a client, health, a contract, or publishing. AI prepares the result and you check it every time.

**What `subiu.py` checks in the task folder**

- **Step 2** requires a completed `pedido.md`.
- **Step 3** requires the deliverable file and at least one run completed by AI in `diario.csv`.
- **Step 4** requires at least three rules listed in `AGENTS.md`, every line in `prova.md` to start with OK with no FALHOU anywhere, and the last 3 runs to have been completed by AI, with evidence and without corrections.
- **Step 5** requires 7 different days of runs that meet those conditions, the `alarme-testado.txt` file, and a final run while you were away.

**One correction moves the task down.** It can drop more than one step. If you have to make a correction, the count starts over. The same goes for a failed check.

AL1 through AL5 are the same levels used in other INEMA kits, such as [Saia do chat](https://github.com/inematds/saia-do-chat/blob/main/ESCADA.md).

## The same number on two ladders

The From chat to agent course also uses “steps,” numbered 1 to 4. In the course, the number identifies the **course module**. On this ladder, it shows **how much of a task AI can already do on its own**. Course module 2 and step 2 on this ladder, for example, measure different things.

| Course module | What it teaches | Helps you reach |
|---|---|---|
| Course step 1 ([terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/)) | Your folder, your rules, and the agent’s first task | Step **3** and the start of step **4** |
| Course step 2 ([Jarvis](https://inematds.github.io/do-chat-ao-agente-jarvis-v72/en/)) | An assistant with memory and a routine | Steps **3** and **4** |
| Course step 3 ([queues](https://inematds.github.io/do-chat-ao-agente-filas-v72/en/)) | A task list, an approval gate, and a next-day check | Steps **4** and **5** |
| Course step 4 ([social media](https://inematds.github.io/do-chat-ao-agente-redes-v72/en/)) | Scheduling and approval before publishing | Step **4** (publishing is a critical task) |

## The right lesson for each step

| To reach step | Lesson | Extra exercise |
|---|---|---|
| 2 | [Your folder is your context](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/aulas/pasta/) | [Sequence 1, E1 and E2](https://github.com/inematds/jornada-agentes/blob/main/exercicios/en/01-oswork.md) |
| 3 | [The agent reads first, then makes changes](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/aulas/primeira-tarefa/) | [Sequence 1, E3 and E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/en/01-oswork.md) |
| 4 | [AGENTS.md, Skills, and memory you can check](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/aulas/agents-md/) and [Where to put approval gates](https://inematds.github.io/do-chat-ao-agente-filas-v72/en/aulas/portoes/) | [Sequence 3, E5](https://github.com/inematds/jornada-agentes/blob/main/exercicios/en/03-filas.md) |
| 5 | [Scheduling with an approval gate](https://inematds.github.io/do-chat-ao-agente-redes-v72/en/aulas/agenda-e-portao/) and [The next day](https://inematds.github.io/do-chat-ao-agente-filas-v72/en/aulas/dia-seguinte/) | [Sequence 2, E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/en/02-jarvis.md) |