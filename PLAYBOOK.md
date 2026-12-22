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
├── AGENTS.md            as regras que a IA segue (escritas no passo 3, exigidas no degrau 4)
├── resumo.md            a entrega, feita pela IA (degrau 3)
├── conferir.py          compara a entrega com os dados (degrau 4)
├── prova.md             o que o conferidor achou (degrau 4)
├── diario.csv           uma linha por rodada
├── rotina.py            a rodada que a agenda chama (degrau 5)
├── rotina.txt           qual IA roda e como avisar você (degrau 5)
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

O exemplo é de uma loja fictícia, por isso a ficha diz que não é crítica. Com a sua tarefa, não copie o exemplo: preencha `ficha.txt` (a linha `entrega` é o nome do arquivo que você quer receber), cole em `pedido.md` o pedido que você já usa no chat e ponha os dados na pasta. Nos próximos comandos, troque `resumo-de-pedidos` pelo nome da sua pasta.

Conferência: `Degrau 2: A IA ajuda, você copia e cola`.

## Passo 3: a IA faz na pasta (degrau 3, construindo) · 🤖 Claude Code ou Codex

Escreva três regras no `AGENTS.md`, no lugar dos `<TROCAR…>`. Para o exemplo:

```text
# Regras desta tarefa

- Todo número do resumo.md tem de sair de pedidos.csv.
- Não mude o pedidos.csv.
- O resumo.md tem três linhas, neste formato: "- Pedidos: 0", "- Soma dos valores: R$ 0" e "- Produto que mais saiu: nome (0 pedidos)".
```

Com a sua tarefa, troque as três: de onde saem os dados, o que a IA não pode mudar e o formato da entrega.

Abra o agente dentro da pasta da tarefa e cole. O pedido serve para qualquer tarefa:

```text
Leia o AGENTS.md, a ficha.txt, o pedido.md e os outros arquivos desta pasta. Antes de escrever, me diga o que vai
fazer e que arquivos vai usar. Com o meu sim, faça a tarefa e grave o arquivo que está na linha "entrega" da ficha.txt.
Não mude nenhum outro arquivo.
```

Leia a entrega, volte para a pasta `degraus-2027` e anote a rodada. Se você corrigiu algo, use `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

A prova ainda não existe, por isso `--prova nao`. Conferência: `Degrau 3: Construindo`.

## Passo 4: a IA traz a prova (degrau 4, monitorando) · 🤖 agente + 🧠 você

**Com o exemplo**, copie o conferidor pronto:

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

Conferência: três linhas que começam com `OK`.

**Com a sua tarefa**, peça ao agente, dentro da pasta dela:

```text
Escreva um conferir.py que compara o arquivo da entrega (está na ficha.txt) com os dados de origem e grava prova.md,
uma linha por item, começando com OK ou FALHOU. Ele sai com código 1 se algo falhar e com 0 se tudo passar. Depois
estrague um número da entrega de propósito, mostre que o conferidor diz FALHOU, e desfaça o estrago.
```

Conferência: você viu o `FALHOU` no número estragado e, depois, só linhas com `OK`.

Agora rode a tarefa 3 vezes. Em cada uma, peça ao agente para fazer de novo a partir dos dados, rode o `conferir.py`, leia **só** a `prova.md` e anote:

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Conferência, depois da terceira: `Degrau 4: Monitorando`. Se a tarefa é crítica, pare aqui: é o teto certo.

## Passo 5: ela roda sem você (degrau 5) · ⚙️ agenda

A `rotina.py` chama a IA, roda o conferidor e avisa você se algo falhar. Copie para a pasta da tarefa:

```bash
cp modelos/rotina.py modelos/rotina.txt minhas-tarefas/resumo-de-pedidos/
```

Abra o `rotina.txt` e escolha:

```text
agente: claude
aviso: tela
```

- **agente:** `claude` (Claude Code) ou `codex` (Codex), o que você usa.
- **aviso:** `tela` abre um aviso na tela deste computador. Para receber no celular ou no e-mail, peça ao agente um comando que envia mensagem para você e ponha esse comando no lugar de `tela`. A rotina junta a mensagem no fim dele.

**Primeiro, uma rodada de verdade.** Ela chama a IA e gasta um pouco da cota da sua assinatura:

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py
```

Conferência: `OK: a IA fez e a prova passou.`

**Depois, teste o alarme.** Este comando provoca uma falha, sem chamar a IA:

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py --testar-alarme
```

Conferência: o aviso apareceu **para você**, e a pasta tem o `ALARME.txt` com `FALHOU`. Só se você viu o aviso, guarde o teste:

```bash
mv minhas-tarefas/resumo-de-pedidos/ALARME.txt minhas-tarefas/resumo-de-pedidos/alarme-testado.txt
```

## Agenda e acompanhamento

A agenda precisa do endereço completo da pasta. Este comando mostra:

```bash
cd minhas-tarefas/resumo-de-pedidos && pwd && cd ../..
```

**Linux e Mac.** O `cron` é a agenda do sistema. Abra com `crontab -e` e acrescente esta linha, com o endereço que apareceu no lugar de `/endereco/da/pasta`. Ela roda todo dia às 8 h:

```text
0 8 * * * python3 "/endereco/da/pasta/rotina.py"
```

**Windows.** No PowerShell, com o endereço da sua pasta (não testamos no Windows; confira com a rodada de verdade e o teste do alarme antes de confiar):

```text
schtasks /create /tn "Degraus 2027" /sc daily /st 08:00 /tr "python C:\endereco\da\pasta\rotina.py"
```

- **Rodou?** O `rotina.log`, na pasta da tarefa, ganha uma linha com data, hora e `OK`.
- **Falhou?** Chega o aviso que você testou, e o motivo fica no `ALARME.txt`.
- **Não viu o `OK` do dia no `rotina.log`?** Procure primeiro um `FALHOU` com a data de hoje no `rotina.log` ou no `ALARME.txt`: a rodada aconteceu e falhou, e o motivo está escrito ali. Se não há nenhuma linha de hoje, a rotina nem começou: o computador estava desligado ou a agenda está errada. Nesse caso não chega aviso.
- **Anote cada dia.** O `subiu.py` não lê a agenda; quem anota é você:

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente nao
```

  Se a rodada falhou, troque por `--prova nao`.

- **Parar:** apague a linha no `crontab -e` ou, no Windows, `schtasks /delete /tn "Degraus 2027"`.

Conferência, depois de 7 dias diferentes sem correção: `Degrau 5: A IA fazendo o que você fazia`. Montar tudo cabe em um dia; comprovar o degrau 5 leva os 7.

## Quando der errado

| O que aparece | O que fazer |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | preencha as três linhas da ficha |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | arrume a data dessa linha |
| O degrau desceu | uma rodada precisou de correção ou não passou na prova; escreva a regra que faltou no `AGENTS.md` e recomece a contagem |
| `não achei o programa claude` (ou `codex`) | a agenda procura programas em menos pastas que você. Peça ao agente: "ache onde o claude está instalado e acrescente essa pasta na lista caminhos da rotina.py" |
| `O aviso não saiu neste computador` | troque a linha `aviso:` do `rotina.txt` por um comando que envia mensagem para você e repita o teste |
| `a data … ainda não chegou` | o diário só aceita dias que já passaram, ou hoje |

## Próximos passos

Suba outra tarefa, uma por vez. Para uma lista de tarefas que roda enquanto você dorme, siga a aula [A fila caseira](https://inematds.github.io/do-chat-ao-agente-filas-v72/aulas/fila-caseira/).
