# Playbook: leve uma tarefa do degrau 2 ao 5

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## O que você vai construir

Uma pasta em que a IA faz uma tarefa sua, um programa confere o resultado, uma agenda repete no horário e um alarme avisa se falhar. O `subiu.py` diz em que degrau a tarefa está a cada passo.

```text
pedido.md + AGENTS.md → IA faz → resumo.md → conferir.py → prova.md → diario.csv → subiu.py diz o degrau
                                                   └ falhou → alarme
```

## Antes de começar

- Python 3.8 ou mais novo e Git. Testado em Linux com Python 3.12, em 22/12/2026. Os comandos são de Linux e Mac; no Windows, use o Git Bash e troque `python3` por `python`.
- Um agente que mexe em arquivos: Claude Code ou Codex, com a sua assinatura. O `subiu.py` não gasta IA.
- Uma tarefa que você repete e cujo resultado dá para conferir. Para treinar, use o exemplo do repositório.

## A pasta no final

```text
minhas-tarefas/resumo-de-pedidos/
├── ficha.txt            o nome da tarefa, se é crítica e que arquivo ela entrega
├── pedido.md            o pedido que funciona (degrau 2)
├── pedidos.csv          os dados da tarefa
├── resumo.md            a entrega, feita pela IA (degrau 3)
├── AGENTS.md            as regras que a IA segue (degrau 4)
├── conferir.py          compara a entrega com os dados (degrau 4)
├── prova.md             o que o conferidor achou (degrau 4)
├── diario.csv           uma linha por rodada
├── rotina.sh            a rodada que a agenda chama (degrau 5)
└── alarme-testado.txt   o aviso de falha do seu teste (degrau 5)
```

## Passo 1: baixe e teste o kit · ⚙️ script

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 -m unittest discover -s tests
```

Conferência: a última linha diz `OK`.

## Passo 2: guarde o pedido (degrau 2) · 🧠 você

```bash
python3 subiu.py novo minhas-tarefas/resumo-de-pedidos
cp exemplos/resumo-de-pedidos/{ficha.txt,pedido.md,pedidos.csv} minhas-tarefas/resumo-de-pedidos/
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Com a sua tarefa, não copie o exemplo: preencha `ficha.txt` e cole em `pedido.md` o pedido que você já usa no chat.

Conferência: `Degrau 2: A IA ajuda, você copia e cola`.

## Passo 3: a IA faz na pasta (degrau 3, construindo) · 🤖 Claude Code ou Codex

Abra o agente dentro de `minhas-tarefas/resumo-de-pedidos` e cole:

```text
Leia o pedido.md e os arquivos desta pasta. Antes de escrever, me diga o que vai fazer e que arquivos vai usar.
Com o meu sim, faça a tarefa e grave o arquivo resumo.md neste formato, uma informação por linha:
- Pedidos: <número>
- Soma dos valores: R$ <número>
- Produto que mais saiu: <produto> (<número> pedidos)
Não mude nenhum outro arquivo.
```

Leia o `resumo.md`, volte para a pasta `degraus-2027` e anote a rodada. Se você corrigiu algo, use `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

A prova ainda não existe, por isso `--prova nao`. Conferência: `Degrau 3: Construindo`.

## Passo 4: a IA traz a prova (degrau 4, monitorando) · 🤖 agente + 🧠 você

Para treinar com o exemplo, copie o conferidor pronto:

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

Conferência: três linhas que começam com `OK`.

Com a sua tarefa, peça ao agente:

```text
Escreva um conferir.py que compara a entrega com os dados de origem e grava prova.md, uma linha por item, começando
com OK ou FALHOU, e que sai com erro se algo falhar. Depois estrague um número da entrega de propósito, mostre que o
conferidor diz FALHOU, e desfaça o estrago.
```

Escreva três regras no `AGENTS.md`, no lugar dos `<TROCAR…>`. Para o exemplo:

```text
# Regras desta tarefa

- Todo número do resumo.md tem de sair de pedidos.csv.
- Não mude o pedidos.csv.
- No fim, rode o conferir.py e mostre a prova.md.
```

Agora rode a tarefa 3 vezes. Em cada uma, peça ao agente, leia **só** a `prova.md` e anote:

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Conferência, depois da terceira: `Degrau 4: Monitorando`. Se a tarefa é crítica, pare aqui: é o teto certo.

## Passo 5: ela roda sem você (degrau 5) · ⚙️ agenda

Use a rotina pronta do kit Saia do chat. Ela roda o agente e grava `ALARME.txt` se falhar:

```bash
git clone --depth 1 https://github.com/inematds/saia-do-chat ../saia-do-chat
cp ../saia-do-chat/modelos/rotina.sh minhas-tarefas/resumo-de-pedidos/
cd minhas-tarefas/resumo-de-pedidos
chmod +x rotina.sh
```

Teste o alarme antes de confiar nele. Aqui, o agente é trocado por um comando que sempre falha:

```bash
PASTA="$PWD" AGENTE=false ./rotina.sh
cat ALARME.txt
mv ALARME.txt alarme-testado.txt
cd ../..
```

Conferência: a linha do alarme tem `FALHOU`.

Depois, abra o agente na pasta da tarefa e peça:

```text
Acrescente ao AGENTS.md uma seção "Tarefa da rotina" que manda seguir o pedido.md. No rotina.sh, depois da chamada do
agente, rode o conferir.py; se ele sair com erro, chame a função alarme. Mostre o rotina.sh antes de gravar.
```

## Agenda e acompanhamento

A linha do cron, para todo dia às 8 h (`crontab -e`):

```text
0 8 * * * PASTA=/caminho/da/pasta /caminho/da/pasta/rotina.sh
```

No Windows, use o [rotina.bat](https://github.com/inematds/saia-do-chat/blob/main/modelos/rotina.bat) com o Agendador de Tarefas.

- **Rodou?** O `rotina.log`, na pasta da tarefa, ganha uma linha com data e hora.
- **Falhou?** Aparece `ALARME.txt` na pasta. Ele não apita: olhe a pasta todo dia, ou peça ao agente para mandar esse aviso ao seu e-mail ou celular.
- **Anote cada dia** com `--presente nao` quando ela rodou sem você. O `subiu.py` não lê a agenda: quem anota é você.
- **Parar:** apague a linha no `crontab -e`.

Conferência, depois de 7 dias sem correção: `Degrau 5: A IA fazendo o que você fazia`.

## Quando der errado

| O que aparece | O que fazer |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | preencha as três linhas da ficha |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | arrume a data dessa linha |
| O degrau desceu | uma rodada precisou de correção ou não passou na prova; escreva a regra que faltou no `AGENTS.md` e recomece a contagem |
| A rotina não acha o agente | a agenda usa um PATH menor; ponha a pasta do agente na linha `export PATH` do `rotina.sh` |

## Próximos passos

Suba outra tarefa, uma por vez. Para uma lista de tarefas que roda enquanto você dorme, siga a aula [A fila caseira](https://inematds.github.io/do-chat-ao-agente-filas-v72/aulas/fila-caseira/).
