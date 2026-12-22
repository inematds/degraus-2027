# Playbook: take a task from step 2 to step 5

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## What you’ll build

You’ll set up a folder where AI does a task for you. A script checks the result, a scheduler runs the task on time, and an alert lets you know if it fails. At each stage, `subiu.py` tells you which step your task has reached.

```text
pedido.md + AGENTS.md → AI does the task → resumo.md → conferir.py → prova.md → diario.csv → subiu.py reports the step
                                                                  └ failure → alert
```

## Before you start

- You need Python 3.8 or newer and Git. The kit was tested on Linux with Python 3.12 on December 22, 2026. The commands are for Linux and Mac. On Windows, use Git Bash and replace `python3` with `python`.
- You need an agent that can work with files. Use Claude Code or Codex with your subscription. Running `subiu.py` uses none of your AI quota.
- Pick a task you do regularly with a result you can check. Use the example in the repository to practice.

## What the folder will look like

```text
minhas-tarefas/resumo-de-pedidos/
├── ficha.txt            the task name, whether it’s critical, and the file it produces
├── pedido.md            the prompt that works (step 2)
├── pedidos.csv          the task data
├── AGENTS.md            the rules the AI follows (written in step 3, required for step 4)
├── resumo.md            the output the AI creates (step 3)
├── conferir.py          checks the output against the data (step 4)
├── prova.md             the results of the check (step 4)
├── diario.csv           one row per run
├── rotina.py            the script the scheduler runs (step 5)
├── rotina.txt           which AI to run and how to alert you (step 5)
└── alarme-testado.txt   the failure alert from your test (step 5)
```

## Step 1: download and test the kit · ⚙️ script

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 -m unittest discover -s tests
```

The kit reports its results in Portuguese. Check that the last line says `OK`.

## Step 2: save your prompt (step 2) · 🧠 you

```bash
python3 subiu.py novo minhas-tarefas/resumo-de-pedidos
cp exemplos/resumo-de-pedidos/{ficha.txt,pedido.md,pedidos.csv} minhas-tarefas/resumo-de-pedidos/
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

The example uses a fictional store, so its task sheet marks it as noncritical. For your own task, fill in `ficha.txt` yourself. Put the name of the file you want to receive on the `entrega` line. Paste the prompt you already use in chat into `pedido.md` and put the data in the folder. In the commands that follow, replace `resumo-de-pedidos` with your folder name.

You should see `Degrau 2: A IA ajuda, você copia e cola`.

## Step 3: have the AI do the task in the folder (step 3, building) · 🤖 Claude Code or Codex

Replace the `<TROCAR…>` placeholders in `AGENTS.md` with three rules. For the example, use these:

```text
# Rules for this task

- Every number in resumo.md must come from pedidos.csv.
- Do not change pedidos.csv.
- resumo.md has three lines in this exact format: "- Pedidos: 0", "- Soma dos valores: R$ 0", and "- Produto que mais saiu: nome (0 pedidos)".
```

For your own task, write three rules that say where the data comes from, what the AI must leave untouched, and what format the output should use.

Open the agent in the task folder and paste this prompt. It works for any task.

```text
Read AGENTS.md, ficha.txt, pedido.md, and the other files in this folder. Before writing anything, tell me what
you’ll do and which files you’ll use. When I say yes, do the task and save the file named on the "entrega" line in ficha.txt.
Do not change any other file.
```

Read the output, return to the `degraus-2027` folder, and log the run. If you corrected anything, use `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Use `--prova nao` because there’s no check report yet. You should see `Degrau 3: Construindo`.

## Step 4: have the AI provide proof (step 4, monitoring) · 🤖 agent + 🧠 you

**For the example**, copy the ready-made checker and run it.

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

You should see three lines that start with `OK`.

**For your own task**, open the agent in the task folder and paste this prompt.

```text
Write a conferir.py script that compares the output file named in ficha.txt with the source data and writes prova.md,
with one line per item starting with OK or FALHOU. It should exit with code 1 if any check fails and 0 if they all pass.
Then deliberately change one number in the output to make it wrong, show that the checker reports FALHOU, and undo the change.
```

Check that you saw `FALHOU` for the incorrect number and that all lines showed `OK` after you restored it.

Now run the task three times. Each time, ask the agent to redo the task from the source data, run `conferir.py`, read **only** `prova.md`, and log the run.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

After the third run, you should see `Degrau 4: Monitorando`. If the task is critical, stop at step 4.

## Step 5: let the task run without you (step 5) · ⚙️ scheduler

The `rotina.py` script calls the AI, runs the checker, and alerts you if anything fails. Copy these files to the task folder.

```bash
cp modelos/rotina.py modelos/rotina.txt minhas-tarefas/resumo-de-pedidos/
```

Open `rotina.txt` and choose your settings.

```text
agente: claude
aviso: tela
```

- Under **agente**, choose `claude` for Claude Code or `codex` for Codex.
- Under **aviso**, `tela` shows an alert on this computer. To get alerts on your phone or by email, ask the agent for a command that sends you a message. Put that command in place of `tela`. The script appends the message to the command.

**Start with a real run.** It calls the AI and uses a little of your subscription quota.

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py
```

You should see `OK: a IA fez e a prova passou.`

**Then test the alert.** This command triggers a failure without calling the AI.

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py --testar-alarme
```

Check that **you received the alert** and that `ALARME.txt` in the task folder contains `FALHOU`. Save the test result only if you saw the alert.

```bash
mv minhas-tarefas/resumo-de-pedidos/ALARME.txt minhas-tarefas/resumo-de-pedidos/alarme-testado.txt
```

## Scheduling and monitoring

The scheduler needs the full path to the task folder. Run this command to find it.

```bash
cd minhas-tarefas/resumo-de-pedidos && pwd && cd ../..
```

**Linux and Mac.** Use `cron`, the system scheduler. Open it with `crontab -e` and add the following line. Replace `/endereco/da/pasta` with the path you just found. The task runs every day at 8 a.m.

```text
0 8 * * * python3 "/endereco/da/pasta/rotina.py"
```

**Windows.** Run the following command in PowerShell with the path to your folder. We haven’t tested this on Windows. Verify it with a real run and an alert test before you rely on it.

```text
schtasks /create /tn "Degraus 2027" /sc daily /st 08:00 /tr "python C:\endereco\da\pasta\rotina.py"
```

- **Did it run?** Look for a new line in `rotina.log` in the task folder with the date, time, and `OK`.
- **Did it fail?** You’ll receive the alert you tested, and `ALARME.txt` will contain the reason.
- **No `OK` for today in `rotina.log`?** First look for a `FALHOU` line with today’s date in `rotina.log` or `ALARME.txt`. If you find one, the run happened and failed, and the reason is right there. If there is no line for today at all, the routine never started: the computer was off or the schedule is wrong. In that case, no alert arrives.
- **Log each day yourself.** The `subiu.py` script relies on your entries to track scheduled runs.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente nao
```

  If the run failed, use `--prova nao` instead.

- **To stop the schedule**, delete the line in `crontab -e`. On Windows, run `schtasks /delete /tn "Degraus 2027"`.

After seven different days without corrections, you should see `Degrau 5: A IA fazendo o que você fazia`. You can set everything up in one day. Verifying step 5 takes all seven.

## Troubleshooting

| What you see | What to do |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | Fill in all three lines of `ficha.txt`. |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | Fix the date on that line. |
| The task dropped a step | A run needed a correction or failed a check. Add the missing rule to `AGENTS.md` and start counting again. |
| `não achei o programa claude` (or `codex`) | The scheduler searches fewer folders than your shell does. Ask the agent to “find where claude is installed and add that folder to the caminhos list in rotina.py”. |
| `O aviso não saiu neste computador` | Update the `aviso:` line in `rotina.txt` with a command that sends you a message, then repeat the test. |
| `a data … ainda não chegou` | The log accepts today’s date and earlier dates. |

## Next steps

Move another task up the steps, one task at a time. For a task queue that runs while you sleep, follow the [Build your own queue](https://inematds.github.io/do-chat-ao-agente-filas-v72/en/aulas/fila-caseira/) lesson.