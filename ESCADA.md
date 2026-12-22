# A escada: do degrau 2 ao degrau 5

**🇧🇷 [Português](ESCADA.md) · 🇺🇸 [English](ESCADA.en.md) · 🇪🇸 [Español](ESCADA.es.md)**

O degrau é da **tarefa**, não da pessoa. Você pode ter uma tarefa no 5 e outra no 2.

| Degrau | Nome | Quem faz o quê | Como saber que subiu |
|---|---|---|---|
| 1 (AL1) | Você faz tudo | sem IA | — |
| 2 (AL2) | A IA ajuda | você pede no chat, copia e cola | o pedido que funciona está guardado num arquivo |
| 3 (AL3) | **Construindo** | a IA faz a tarefa na sua pasta e você aprova | o arquivo pronto está na pasta, feito pela IA, sem copiar e colar |
| 4 (AL4) | **Monitorando** | a IA faz e traz a prova; você confere só a prova | 3 rodadas seguidas passaram na prova e você não corrigiu nada |
| 5 (AL5) | **A IA fazendo o que você fazia** | roda no horário e chama você se falhar | 7 dias diferentes sem correção, alarme testado e a última rodada sem você por perto |

**Tarefa crítica para no degrau 4.** Crítica é a que mexe com dinheiro, cliente, saúde, contrato ou publicação: a IA prepara e você confere sempre.

**O que o programa `subiu.py` olha na pasta da tarefa:**

- **Degrau 2:** `pedido.md` preenchido.
- **Degrau 3:** o arquivo da entrega e pelo menos uma rodada feita pela IA no `diario.csv`.
- **Degrau 4:** três regras ou mais, em lista, no `AGENTS.md`; toda linha da `prova.md` começando com OK, sem nenhum FALHOU; as 3 últimas rodadas feitas pela IA, com prova e sem correção.
- **Degrau 5:** 7 dias diferentes assim, o `alarme-testado.txt` e a última rodada sem você.

**Uma correção faz descer.** Se você precisou corrigir, a contagem recomeça. Vale o mesmo para uma prova reprovada.

AL1 a AL5 são os mesmos níveis dos outros kits do INEMA, como o [Saia do chat](https://github.com/inematds/saia-do-chat/blob/main/ESCADA.md).

## O mesmo número, duas escadas

O curso Do chat ao agente também conta "degraus", de 1 a 4. Lá, o número é o **módulo do curso**. Aqui, é **quanto a IA já faz sozinha numa tarefa**. O módulo 2 do curso, por exemplo, não é o degrau 2 desta escada.

| Módulo do curso | O que ensina | Ajuda você a chegar ao degrau |
|---|---|---|
| Degrau 1 do curso: [terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/) | pasta, regras, primeira tarefa do agente | **3**, e o começo do **4** |
| Degrau 2 do curso: [Jarvis](https://inematds.github.io/do-chat-ao-agente-jarvis-v72/) | assistente com memória e uma rotina | **3** e **4** |
| Degrau 3 do curso: [filas](https://inematds.github.io/do-chat-ao-agente-filas-v72/) | lista de tarefas, portão de aprovação, conferência no dia seguinte | **4** e **5** |
| Degrau 4 do curso: [redes](https://inematds.github.io/do-chat-ao-agente-redes-v72/) | agenda e aprovação antes de publicar | **4** (publicar é tarefa crítica) |

## A aula certa para cada subida

| Para chegar ao | Aula | Exercício extra |
|---|---|---|
| 2 | [A pasta é o contexto](https://inematds.github.io/do-chat-ao-agente-terminal-v72/aulas/pasta/) | [Sequência 1, E1 e E2](https://github.com/inematds/jornada-agentes/blob/main/exercicios/01-oswork.md) |
| 3 | [Primeiro o agente lê, depois ele muda](https://inematds.github.io/do-chat-ao-agente-terminal-v72/aulas/primeira-tarefa/) | [Sequência 1, E3 e E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/01-oswork.md) |
| 4 | [AGENTS.md, Skills e memória que dá para conferir](https://inematds.github.io/do-chat-ao-agente-terminal-v72/aulas/agents-md/) e [Onde ficam os portões](https://inematds.github.io/do-chat-ao-agente-filas-v72/aulas/portoes/) | [Sequência 3, E5](https://github.com/inematds/jornada-agentes/blob/main/exercicios/03-filas.md) |
| 5 | [Agenda com portão](https://inematds.github.io/do-chat-ao-agente-redes-v72/aulas/agenda-e-portao/) e [O dia seguinte](https://inematds.github.io/do-chat-ao-agente-filas-v72/aulas/dia-seguinte/) | [Sequência 2, E6](https://github.com/inematds/jornada-agentes/blob/main/exercicios/02-jarvis.md) |
