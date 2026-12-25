# Degraus 2027: saia do degrau 2

[![Degraus 2027: saia do degrau 2](guia/assets/banner.jpg)](https://inematds.github.io/degraus-2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Degraus 2027 é um kit grátis para quem usa a IA no chat, copia a resposta, cola em outro lugar e nunca passou disso (o degrau 2). Você escolhe uma tarefa sua e leva a mesma tarefa do degrau 2 ao 5: no 3 você constrói, no 4 você monitora e no 5 a IA faz o que você fazia e só chama se falhar. Cada degrau tem um exercício, um teste que mostra se você subiu e a aula certa do Do chat ao agente. Precisa de um computador, do Python 3.8 ou mais novo e do Claude Code ou do Codex, com a assinatura do Claude ou do ChatGPT.

## 📖 Guia de uso

Guia completo (landing + passo a passo, sem comandos): **https://inematds.github.io/degraus-2027/guia/**

## Para começar sem programar

Nunca abriu o Claude Code ou o Codex? Faça antes duas aulas curtas: [abrir o terminal](https://inematds.github.io/do-chat-ao-agente-terminal-v72/aulas/terminal/) e [instalar e entrar com a sua conta](https://inematds.github.io/do-chat-ao-agente-terminal-v72/aulas/instalar/). Depois, abra um deles numa pasta sua e cole:

```text
Leia o repositório https://github.com/inematds/degraus-2027 (o README, a ESCADA.md e o PLAYBOOK.md). Me explique em linguagem simples os degraus 2, 3, 4 e 5. Não instale nem mude nada antes do meu sim. Depois me pergunte quais três tarefas eu mais repito com IA, diga em que degrau cada uma está hoje e me ajude a escolher uma para subir. Com o meu sim: baixe o kit numa pasta minha, rode os testes, crie a pasta da tarefa e me guie um passo por vez do playbook, esperando eu responder. No fim de cada degrau, rode o subiu.py ver e me mostre se eu subi, o que falta e o link da aula. Se a tarefa mexe com dinheiro, cliente, saúde, contrato ou publicação, pare no degrau 4. Não agende, publique nem pague nada sem o meu sim.
```

## As três visões

| Visão | Onde |
|---|---|
| **Roadmap** (o que entender) | o [guia](https://inematds.github.io/degraus-2027/guia/) e a [escada](ESCADA.md), com a aula de cada subida |
| **Playbook** (do zero à tarefa agendada) | [PLAYBOOK.md](PLAYBOOK.md) |
| **Kit** (pronto para usar) | o `subiu.py`, o exemplo e os testes deste repositório |

## O que ele não faz

- Não faz a tarefa por você: quem faz é o seu agente. O kit mostra o caminho e confere se a prova existe.
- Não julga se o trabalho ficou bom, nem descobre se você anotou errado no diário.
- Não agenda nada sozinho. A agenda é o passo 5 do playbook.

## Quanto custa

O guia e o kit são gratuitos. Para a IA fazer a tarefa, você precisa do Claude Code ou do Codex, com a assinatura do Claude ou do ChatGPT: confira o preço no site oficial. O kit não cobra por uso, mas cada rodada da IA gasta um pouco do limite do seu plano.

- **🧠 IA:** Faz a sua tarefa na pasta, escreve o conferidor e trabalha sozinha no horário marcado. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Cria a pasta, anota as rodadas, confere a prova, testa o alarme e diz o degrau. Roda no seu computador e não gasta IA.

## O que vem no kit

Este kit serve para levar uma tarefa sua do copiar e colar até a IA fazer sozinha, um degrau por vez, sabendo em cada um se você subiu mesmo. Para isso, você recebe:

**As peças principais**

- **[Teste "Subiu?"](subiu.py)**: olha a pasta da sua tarefa e mostra o degrau em que ela está, o que falta para o próximo e a aula que ajuda.
- **[Pasta da tarefa com modelos](subiu.py)**: cria uma pasta com ficha, pedido, regras e diário para você preencher com a sua tarefa.
- **[Diário das rodadas](subiu.py)**: anota cada rodada: quem fez, se passou na prova, se você corrigiu e se estava por perto.
- **[Escada do degrau 2 ao 5](ESCADA.md)**: explica quem faz o quê em cada degrau, como saber que subiu e qual aula ajuda em cada subida.
- **[Rotina com alarme](modelos/rotina.py)**: chama a IA, roda o conferidor da tarefa e tenta avisar você se algo falhar. Quem liga a agenda é você.

**O que vem junto**

- **[Passo a passo com pedidos prontos](PLAYBOOK.md)**: guia você da pasta vazia à tarefa agendada, com textos para colar na IA e uma conferência em cada passo.
- **[Tarefa de exemplo](exemplos/resumo-de-pedidos)**: mostra o resumo de pedidos de uma loja fictícia, parado no degrau 3, para você ver o que falta para o 4.
- **[Conferidor do exemplo](exemplos/resumo-de-pedidos/conferir.py)**: compara o resumo com os dados e escreve, em português, "OK" ou "FALHOU" em cada item. Para a sua tarefa, a IA escreve outro.
- **[Testes do kit](tests)**: conferem se o teste dos degraus, o conferidor do exemplo e a rotina funcionam, usando uma IA de mentira.

---

## Instalação técnica

Python 3.8+, só a biblioteca padrão. O `subiu.py` não usa IA, internet nem API; a `rotina.py`, do degrau 5, chama o Claude Code ou o Codex da sua assinatura. Testado em Linux com Python 3.12, em 22/12/2026.

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 subiu.py escada
python3 subiu.py ver exemplos/resumo-de-pedidos
```

O exemplo, de uma loja fictícia, está no degrau 3 de propósito, para mostrar o que falta para o 4. Numa tarefa de verdade com dinheiro ou cliente, escreva `critica: sim`: o teto é o 4.

| Arquivo | Para quê |
|---|---|
| `subiu.py` | cria a pasta da tarefa, anota as rodadas e diz o degrau, o que falta e a aula |
| `ESCADA.md` | os degraus, o teste de cada um e a tabela escada × módulo do curso |
| `PLAYBOOK.md` | da pasta vazia à tarefa que roda sozinha |
| `exemplos/resumo-de-pedidos/` | uma tarefa de exemplo, com o conferidor |
| `modelos/rotina.py` | a rodada do degrau 5: chama a IA, confere e avisa se falhar |
| `tests/` | 30 testes: cada degrau, o que segura a subida, a tarefa crítica, erros de preenchimento, o conferidor e a rotina (com uma IA de mentira) |

```bash
python3 -m unittest discover -s tests
```

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Escolher uma tarefa que se repete e criar a pasta dela | `python3 subiu.py novo minhas-tarefas/<nome>` | 🧠 você |
| 2 | Preencher a ficha e guardar o pedido (degrau 2) | editar `ficha.txt` e `pedido.md` | 🧠 você |
| 3 | A IA faz na pasta e você aprova (degrau 3) | o pedido do passo 3 do [playbook](PLAYBOOK.md) | 🤖 agente |
| 4 | A IA traz a prova e você confere só a prova (degrau 4) | `python3 conferir.py` na pasta da tarefa | 🤖 agente · ⚙️ script |
| 5 | Agendar e testar o alarme (degrau 5; tarefa crítica não passa do 4) | `rotina.py` + a agenda do sistema | ⚙️ agenda |
| 6 | Anotar cada rodada | `python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim` | 🧠 você |
| 7 | Ver o degrau e a próxima aula | `python3 subiu.py ver <pasta>` | ⚙️ script |

---

Aberto e grátis no [INEMA.CLUB](https://inema.club).
