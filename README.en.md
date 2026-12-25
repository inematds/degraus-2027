# Degraus 2027: move past step 2

[![Degraus 2027: move past step 2](guia/assets/banner-en.jpg)](https://inematds.github.io/degraus-2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Degraus 2027 is a free kit for anyone who uses AI in a chat, copies the answer, and pastes it somewhere else. That’s step 2. You pick one of your own tasks and take it from step 2 to step 5. At step 3, you build. At step 4, you monitor. At step 5, AI does what you used to do and only alerts you if it fails. Each step has an exercise, a test to see if you’ve moved up, and the right lesson from From chat to agent. You need a computer, Python 3.8 or later, and either Claude Code with a Claude subscription or Codex with a ChatGPT subscription.

## 📖 User guide

Full guide (landing page and walkthrough, without commands) **https://inematds.github.io/degraus-2027/guia/en/**

## Get started without coding

Never opened Claude Code or Codex? Start with two short lessons on [opening the terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/aulas/terminal/) and [installing the tool and signing in](https://inematds.github.io/do-chat-ao-agente-terminal-v72/en/aulas/instalar/). Then open either tool in one of your folders and paste this prompt.

```text
Read the repository at https://github.com/inematds/degraus-2027 (README.en.md, ESCADA.en.md, and PLAYBOOK.en.md). Explain steps 2, 3, 4, and 5 in plain language. Don’t install or change anything until I say yes. Then ask me which three tasks I do most often with AI. Tell me what step each task is at today and help me pick one to move up. Once I say yes, download the kit into one of my folders, run the tests, create the task folder, and guide me through the playbook one step at a time. Wait for me to respond before moving on. At the end of each step, run subiu.py ver --idioma en and show me whether I moved up, what’s left, and the link to the lesson. If the task involves money, a customer, health, a contract, or publishing, stop at step 4. Don’t schedule, publish, or pay for anything until I say yes.
```

## Three ways to use it

| View | Where to find it |
|---|---|
| **Roadmap** (what to understand) | The [guide](https://inematds.github.io/degraus-2027/guia/en/) and the [step overview](ESCADA.en.md), with a lesson for each move up |
| **Playbook** (from scratch to a scheduled task) | [PLAYBOOK.md](PLAYBOOK.en.md) |
| **Kit** (ready to use) | `subiu.py`, the example, and the tests in this repository |

## What it doesn’t do

- Your agent does the task. The kit shows you the way and checks that the evidence exists.
- The kit can’t judge the quality of the work or spot mistakes in your log.
- You set up the schedule yourself in step 5 of the playbook.

## How much it costs

The guide and the kit are free. For the AI to do the task, you need Claude Code or Codex, with a Claude or ChatGPT subscription: check the price on the official website. The kit doesn't charge for use, but each AI run uses a bit of your plan's limit.

- **🧠 AI:** Does your task in the folder, writes the checker, and works on its own at the scheduled time. All of this uses your plan's limit.
- **⚙️ Software, no AI:** Creates the folder, logs the runs, checks the evidence, tests the alarm, and tells you the step. It runs on your computer and doesn't use any AI.

## What’s in the kit

This kit helps you take a task from copying and pasting to having the AI handle it on its own, one step at a time, and see when you’ve moved up. Here’s what you get:

**The main pieces**

- **["Subiu?" test](subiu.py)**: checks your task folder and shows your current step, what you still need to reach the next one, and which lesson can help.
- **[Task folder with templates](subiu.py)**: creates a folder with templates for your task description, prompt, rules, and run log.
- **[Run log](subiu.py)**: records who did the task each time it ran, whether it passed the test, whether you fixed anything, and whether you were there to watch.
- **[The ladder from step 2 to step 5](ESCADA.en.md)**: explains who does what at each step, how to tell when you’ve moved up, and which lesson helps you get to the next step.
- **[Scheduled routine with alerts](modelos/rotina.py)**: calls the AI, runs the checker for your task, and tries to alert you if anything fails. You turn on the schedule.

**What else is included**

- **[Walkthrough with ready-to-use prompts](PLAYBOOK.en.md)**: guides you from an empty folder to a scheduled task, with prompts to paste into the AI and a check at each step.
- **[Example task](exemplos/resumo-de-pedidos)**: shows an order summary for a fictional store at step 3 so you can see what’s missing before it can move up to step 4.
- **[Example checker](exemplos/resumo-de-pedidos/conferir.py)**: compares the summary with the data and reports each result in Portuguese as "OK" or "FALHOU". The AI writes a checker for your own task.
- **[Kit tests](tests)**: use a mock AI to check that the "Subiu?" test, the example checker, and the scheduled routine work.

---

## Technical setup

You need Python 3.8 or later. The kit uses only the standard library. `subiu.py` runs without AI, internet access, or an API. At step 5, `rotina.py` calls Claude Code or Codex through your subscription. Tested on Linux with Python 3.12 on December 22, 2026.

The kit responds in Portuguese.

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 subiu.py escada
python3 subiu.py ver exemplos/resumo-de-pedidos
```

The example uses a fictional store. It stays at step 3 to show you what’s missing for step 4. For a real task involving money or a customer, enter `critica: sim`. Step 4 is the highest you can go.

| File | What it does |
|---|---|
| `subiu.py` | Creates the task folder, logs each run, and tells you your step, what’s missing, and which lesson to take |
| `ESCADA.md` | Lists the steps and their tests and shows which course module goes with each step |
| `PLAYBOOK.md` | Takes you from an empty folder to a task that runs on its own |
| `exemplos/resumo-de-pedidos/` | Contains a sample task and its checker |
| `modelos/rotina.py` | Runs the step 5 task, calls the AI, checks the result, and alerts you if the run fails |
| `tests/` | Includes 30 tests covering each step, what blocks progress, critical tasks, input errors, the checker, and the routine with a fake AI |

```bash
python3 -m unittest discover -s tests
```

## The process from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Pick a recurring task and create its folder | `python3 subiu.py novo minhas-tarefas/<nome>` | 🧠 you |
| 2 | Fill out the task sheet and save the prompt (step 2) | Edit `ficha.txt` and `pedido.md` | 🧠 you |
| 3 | Have the AI do the work in the folder, then approve it (step 3) | Use the prompt from step 3 of the [playbook](PLAYBOOK.en.md) | 🤖 agent |
| 4 | Have the AI produce the evidence, then review only that evidence (step 4) | `python3 conferir.py` in the task folder | 🤖 agent · ⚙️ script |
| 5 | Schedule the task and test the alert (step 5, with critical tasks capped at step 4) | `rotina.py` + your system scheduler | ⚙️ scheduler |
| 6 | Log each run | `python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim` | 🧠 you |
| 7 | Check your current step and find the next lesson | `python3 subiu.py ver <pasta> --idioma en` | ⚙️ script |

---

Open and free at [INEMA.CLUB](https://inema.club).