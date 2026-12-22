# Playbook for taking a task from step 2 to step 5

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## What you’ll build

You’ll set up a folder where AI does a task for you. A script checks the result, a scheduler runs the task at a set time, and an alarm tells you if it fails. At each stage, `subiu.py` tells you which step your task has reached.

```text
pedido.md + AGENTS.md → AI does the task → resumo.md → conferir.py → prova.md → diario.csv → subiu.py reports the step
                                                                 └ if the check fails → alarm
```

## Before you start

- Python 3.8 or later and Git. Tested on Linux with Python 3.12 on December 22, 2026. The commands are for Linux and Mac. On Windows, use Git Bash and replace `python3` with `python`.
- An agent that can work with files. Use Claude Code or Codex with your subscription. The `subiu.py` script runs without AI.
- A task you repeat and whose result you can check. Use the example in the repository to practice.

## What the folder looks like at the end

```text
minhas-tarefas/resumo-de-pedidos/
├── ficha.txt            the task name, whether it’s critical, and the file it produces
├── pedido.md            the prompt that works (step 2)
├── pedidos.csv          the task data
├── resumo.md            the output the AI produces (step 3)
├── AGENTS.md            the rules the AI follows (step 4)
├── conferir.py          compares the output with the source data (step 4)
├── prova.md             the check results (step 4)
├── diario.csv           one line per run
├── rotina.sh            the script the scheduler runs (step 5)
└── alarme-testado.txt   the failure alert from your test (step 5)
```

## Step 1 — Download and test the kit · ⚙️ script

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 -m unittest discover -s tests
```

The kit reports its results in Portuguese. Check that the last line says `OK`.

## Step 2 — Save your prompt (step 2) · 🧠 you

```bash
python3 subiu.py novo minhas-tarefas/resumo-de-pedidos
cp exemplos/resumo-de-pedidos/{ficha.txt,pedido.md,pedidos.csv} minhas-tarefas/resumo-de-pedidos/
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

The copy command is for the example. For your own task, fill in `ficha.txt` and paste the prompt you already use in chat into `pedido.md`.

Check that you see `Degrau 2: A IA ajuda, você copia e cola`.

## Step 3 — Let AI do the task in the folder (step 3, building) · 🤖 Claude Code or Codex

Open the agent inside `minhas-tarefas/resumo-de-pedidos` and paste this prompt.

```text
Read pedido.md and the files in this folder. Before you write anything, tell me what you’ll do and which files you’ll use.
Once I say yes, do the task and save resumo.md in this exact format, with one item per line:
- Pedidos: <número>
- Soma dos valores: R$ <número>
- Produto que mais saiu: <produto> (<número> pedidos)
Do not change any other file.
```

Read `resumo.md`, go back to the `degraus-2027` folder, and log the run. If you corrected anything, use `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Use `--prova nao` because there’s no check report yet. Check that you see `Degrau 3: Construindo`.

## Step 4 — Have AI show you the check results (step 4, monitoring) · 🤖 agent + 🧠 you

To practice with the example, copy the checker that comes with the kit.

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

Check that three lines start with `OK`.

For your own task, paste this prompt into the agent.

```text
Write a conferir.py script that compares the output with the source data and writes prova.md.
Write one line per item, starting with OK or FALHOU. If any check fails, exit with an error.
Then deliberately change a number in the output to make it wrong. Show that the checker reports FALHOU, then undo the change.
```

Replace the `<TROCAR…>` placeholders in `AGENTS.md` with three rules. Use these for the example.

```text
# Rules for this task

- Every number in resumo.md must come from pedidos.csv.
- Do not change pedidos.csv.
- When you’re done, run conferir.py and show me prova.md.
```

Run the task three times. Each time, ask the agent to do the task, read **only** `prova.md`, and log the run.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

After the third run, check that you see `Degrau 4: Monitorando`. If the task is critical, stop at step 4.

## Step 5 — Run the task without you (step 5) · ⚙️ scheduler

Use the script from the Saia do chat kit. It runs the agent and writes `ALARME.txt` if the agent fails.

```bash
git clone --depth 1 https://github.com/inematds/saia-do-chat ../saia-do-chat
cp ../saia-do-chat/modelos/rotina.sh minhas-tarefas/resumo-de-pedidos/
cd minhas-tarefas/resumo-de-pedidos
chmod +x rotina.sh
```

Test the alarm before you rely on it. The test uses a command that always fails in place of the agent.

```bash
PASTA="$PWD" AGENTE=false ./rotina.sh
cat ALARME.txt
mv ALARME.txt alarme-testado.txt
cd ../..
```

Check that the alarm line contains `FALHOU`.

Then open the agent in the task folder and paste this prompt.

```text
Add a section called "Scheduled task" to AGENTS.md that tells the agent to follow pedido.md.
In rotina.sh, run conferir.py after the agent call. If the checker exits with an error, call the alarme function.
Show me rotina.sh before you save it.
```

## Scheduling and tracking

Use `crontab -e` and add this line to run the task every day at 8 a.m.

```text
0 8 * * * PASTA=/caminho/da/pasta /caminho/da/pasta/rotina.sh
```

On Windows, use Task Scheduler with [rotina.bat](https://github.com/inematds/saia-do-chat/blob/main/modelos/rotina.bat).

- **Did it run?** The `rotina.log` file in the task folder gets a new line with the date and time.
- **Did it fail?** `ALARME.txt` appears in the folder. Check the folder daily, or ask the agent to send the alert to your email or phone.
- **Log each day’s run.** Use `--presente nao` when the task ran without you. You log scheduled runs yourself.
- **To stop the schedule,** remove the line using `crontab -e`.

After seven days without corrections, check that you see `Degrau 5: A IA fazendo o que você fazia`.

## Troubleshooting

| What you see | What to do |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | Fill in all three lines in `ficha.txt`. |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | Fix the date on that line. |
| Your task dropped a step | A run needed a correction or failed a check. Add the missing rule to `AGENTS.md` and start counting again. |
| The script can’t find the agent | The scheduler uses a shorter PATH. Add the agent’s directory to the `export PATH` line in `rotina.sh`. |

## Next steps

Move another task up, one at a time. To set up a queue of tasks that runs while you sleep, follow the lesson [The DIY queue](https://inematds.github.io/do-chat-ao-agente-filas-v72/en/aulas/fila-caseira/).