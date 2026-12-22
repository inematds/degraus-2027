# Steps 2027: move beyond step 2

[![Steps 2027: move beyond step 2](guia/assets/banner-en.jpg)](https://inematds.github.io/degraus-2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Steps 2027 is a free kit for you if you use AI in a chat, copy the answer, and paste it somewhere else. That’s step 2. You pick one of your own tasks and take it from step 2 to step 5. At step 3, you build. At step 4, you monitor. At step 5, the AI does what you used to do and only alerts you if something fails. Each step has an exercise, a test to see if you’ve moved up, and the right lesson from From chat to agent. You’ll need a computer, Python 3.8 or later, and Claude Code or Codex.

## 📖 User guide

Full guide with an overview and a step-by-step walkthrough without commands: **https://inematds.github.io/degraus-2027/guia/en/**

## Get started without coding

Open Claude Code or Codex in one of your folders and paste this:

```text
Read the repository at https://github.com/inematds/degraus-2027 (the README, ESCADA.md, and PLAYBOOK.md). Explain steps 2, 3, 4, and 5 in plain language. Wait for me to say yes before you install or change anything. Then ask me which three tasks I repeat most often with AI. Tell me what step each one is at today and help me choose one to take further. Once I say yes, download the kit into one of my folders, run the tests, create the task folder, and guide me through the playbook one step at a time. Wait for my reply at each step. At the end of each step, run subiu.py ver and show me whether I’ve moved up, what’s still missing, and the link to the lesson. If the task involves money, a client, health, contracts, or publishing, stop at step 4. Wait for me to say yes before you schedule, publish, or pay for anything.
```

## Three ways to use it

| View | Where to find it |
|---|---|
| **Roadmap** (what to understand) | The [guide](https://inematds.github.io/degraus-2027/guia/en/) and the [step overview](ESCADA.en.md), with a lesson for each move up |
| **Playbook** (from scratch to a scheduled task) | [PLAYBOOK.md](PLAYBOOK.en.md) |
| **Kit** (ready to use) | `subiu.py`, the example, and the tests in this repository |

## What it doesn’t do

- Your agent does the task. The kit shows you what to do next and checks that the evidence is there.
- The kit can’t judge the quality of the work or spot mistakes in your log.
- The kit doesn’t schedule anything on its own. You set up scheduling in step 5 of the playbook.

---

## Technical setup

Requires Python 3.8 or later and uses only the standard library. Runs without AI, internet access, or an API. Tested on Linux with Python 3.12 on December 22, 2026.

The kit prints its responses in Portuguese.

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 subiu.py escada
python3 subiu.py ver exemplos/resumo-de-pedidos
```

The example uses a fictional store and stops at step 3 so you can see what’s missing for step 4.

| File | What it does |
|---|---|
| `subiu.py` | Creates the task folder, logs each run, and tells you your current step, what’s missing, and which lesson to take |
| `ESCADA.md` | Lists the steps and their tests, and maps each step to a course module |
| `PLAYBOOK.md` | Takes you from an empty folder to a task that runs on its own |
| `exemplos/resumo-de-pedidos/` | An example task with a verification script |
| `tests/` | 20 tests covering each step, what blocks progress, critical tasks, input errors, and the verification script |

```bash
python3 -m unittest discover -s tests
```

## The process from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Choose a recurring task and create its folder | `python3 subiu.py novo minhas-tarefas/<nome>` | 🧠 You |
| 2 | Fill out the form and save your prompt (step 2) | Edit `ficha.txt` and `pedido.md` | 🧠 You |
| 3 | Have the AI do the work in the folder, then approve it (step 3) | Use the prompt from step 3 of the [playbook](PLAYBOOK.en.md) | 🤖 Agent |
| 4 | Have the AI provide the evidence, then check only that evidence (step 4) | Run `python3 conferir.py` in the task folder | 🤖 Agent · ⚙️ Script |
| 5 | Schedule the task and test the alert (step 5, with critical tasks capped at step 4) | `rotina.sh` + cron | ⚙️ Scheduler |
| 6 | Log each run | `python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim` | 🧠 You |
| 7 | Check your current step and next lesson | `python3 subiu.py ver <pasta>` | ⚙️ Script |

---

Open and free at [INEMA.CLUB](https://inema.club).