# Playbook para llevar una tarea del escalón 2 al 5

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## Lo que vas a construir

Una carpeta donde la IA hace una tarea tuya, un programa verifica el resultado, un programador repite la tarea a la hora indicada y una alarma te avisa si falla. `subiu.py` te dice en qué escalón está la tarea en cada paso.

```text
pedido.md + AGENTS.md → la IA hace la tarea → resumo.md → conferir.py → prova.md → diario.csv → subiu.py indica el escalón
                                                               └ si falla → alarma
```

## Antes de empezar

- Python 3.8 o posterior y Git. Se probó en Linux con Python 3.12 el 22/12/2026. Los comandos son para Linux y Mac. En Windows, usa Git Bash y cambia `python3` por `python`.
- Un agente que pueda trabajar con archivos, como Claude Code o Codex, con tu suscripción. `subiu.py` no usa IA.
- Una tarea que repitas y cuyo resultado puedas verificar. Para practicar, usa el ejemplo del repositorio.

## Así queda la carpeta

```text
minhas-tarefas/resumo-de-pedidos/
├── ficha.txt            el nombre de la tarea, si es crítica y qué archivo entrega
├── pedido.md            la instrucción que ya funciona (escalón 2)
├── pedidos.csv          los datos de la tarea
├── resumo.md            la entrega que genera la IA (escalón 3)
├── AGENTS.md            las reglas que sigue la IA (escalón 4)
├── conferir.py          compara la entrega con los datos (escalón 4)
├── prova.md             el resultado de la verificación (escalón 4)
├── diario.csv           una línea por ejecución
├── rotina.sh            la rutina que ejecuta el programador (escalón 5)
└── alarme-testado.txt   el aviso de fallo que genera tu prueba (escalón 5)
```

## Paso 1. Descarga y prueba el kit · ⚙️ script

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 -m unittest discover -s tests
```

El kit responde en portugués. Comprueba que la última línea diga `OK`.

## Paso 2. Guarda la instrucción (escalón 2) · 🧠 tú

```bash
python3 subiu.py novo minhas-tarefas/resumo-de-pedidos
cp exemplos/resumo-de-pedidos/{ficha.txt,pedido.md,pedidos.csv} minhas-tarefas/resumo-de-pedidos/
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Para usar tu propia tarea, completa `ficha.txt` y pega en `pedido.md` la instrucción que ya usas en el chat.

Comprueba que aparezca `Degrau 2: A IA ajuda, você copia e cola`.

## Paso 3. La IA hace la tarea en la carpeta (escalón 3, en construcción) · 🤖 Claude Code o Codex

Abre el agente dentro de `minhas-tarefas/resumo-de-pedidos` y pega lo siguiente.

```text
Lee pedido.md y los archivos de esta carpeta. Antes de escribir, dime qué vas a hacer y qué archivos vas a usar.
Cuando te diga que sí, haz la tarea y guarda el archivo resumo.md con este formato, un dato por línea:
- Pedidos: <número>
- Soma dos valores: R$ <número>
- Produto que mais saiu: <produto> (<número> pedidos)
No cambies ningún otro archivo.
```

Lee `resumo.md`, vuelve a la carpeta `degraus-2027` y registra la ejecución. Si corregiste algo, usa `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Usa `--prova nao` porque todavía no hay una verificación. Comprueba que aparezca `Degrau 3: Construindo`.

## Paso 4. La IA entrega el resultado de la verificación (escalón 4, en supervisión) · 🤖 agente + 🧠 tú

Para practicar con el ejemplo, copia el programa de verificación que viene listo.

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

Comprueba que aparezcan tres líneas que empiecen con `OK`.

Para tu propia tarea, pídele al agente lo siguiente.

```text
Escribe un conferir.py que compare la entrega con los datos de origen y guarde el resultado en prova.md, con una
línea por elemento que empiece con OK o FALHOU. Haz que el programa termine con un error si algo falla. Después,
cambia a propósito un número de la entrega, muestra que el programa dice FALHOU y restaura el valor original.
```

Escribe tres reglas en `AGENTS.md` en lugar de los `<TROCAR…>`. Para el ejemplo, usa estas.

```text
# Reglas de esta tarea

- Todos los números de resumo.md deben salir de pedidos.csv.
- No cambies pedidos.csv.
- Al final, ejecuta conferir.py y muestra prova.md.
```

Ahora ejecuta la tarea tres veces. Cada vez, pídele al agente que haga la tarea, lee **solo** `prova.md` y registra la ejecución.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Después de la tercera ejecución, comprueba que aparezca `Degrau 4: Monitorando`. Si la tarea es crítica, quédate en este escalón.

## Paso 5. La tarea se ejecuta sin ti (escalón 5) · ⚙️ programación

Usa la rutina del kit Saia do chat. Ejecuta el agente y crea `ALARME.txt` si algo falla.

```bash
git clone --depth 1 https://github.com/inematds/saia-do-chat ../saia-do-chat
cp ../saia-do-chat/modelos/rotina.sh minhas-tarefas/resumo-de-pedidos/
cd minhas-tarefas/resumo-de-pedidos
chmod +x rotina.sh
```

Prueba la alarma antes de depender de ella. En esta prueba, un comando que siempre falla toma el lugar del agente.

```bash
PASTA="$PWD" AGENTE=false ./rotina.sh
cat ALARME.txt
mv ALARME.txt alarme-testado.txt
cd ../..
```

Comprueba que la línea de la alarma contenga `FALHOU`.

Después, abre el agente en la carpeta de la tarea y pídele lo siguiente.

```text
Agrega a AGENTS.md una sección «Tarea de la rutina» que indique que hay que seguir pedido.md. En rotina.sh,
ejecuta conferir.py después de llamar al agente. Si conferir.py termina con un error, llama a la función alarme.
Muéstrame rotina.sh antes de guardar los cambios.
```

## Programación y seguimiento

Agrega esta línea con `crontab -e` para ejecutar la tarea todos los días a las 8 h.

```text
0 8 * * * PASTA=/caminho/da/pasta /caminho/da/pasta/rotina.sh
```

En Windows, usa [rotina.bat](https://github.com/inematds/saia-do-chat/blob/main/modelos/rotina.bat) con el Programador de tareas.

- **¿Se ejecutó?** En la carpeta de la tarea, se agrega una línea con la fecha y la hora a `rotina.log`.
- **¿Falló?** Aparece `ALARME.txt` en la carpeta. La alarma es silenciosa. Revisa la carpeta todos los días o pídele al agente que te envíe el aviso a tu correo o celular.
- **Registra cada ejecución.** Usa `--presente nao` los días en que la tarea se ejecute sin ti. `subiu.py` depende de lo que tú registres.
- **Para detener la tarea**, borra la línea con `crontab -e`.

Después de siete días sin correcciones, comprueba que aparezca `Degrau 5: A IA fazendo o que você fazia`.

## Si algo sale mal

| Lo que aparece | Qué hacer |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | Completa las tres líneas de la ficha. |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | Corrige la fecha de esa línea. |
| La tarea bajó de escalón | Una ejecución necesitó una corrección o falló en la verificación. Escribe la regla que faltaba en `AGENTS.md` y vuelve a contar desde cero. |
| La rutina no encuentra al agente | El programador usa un PATH con menos rutas. Agrega la carpeta del agente a la línea `export PATH` de `rotina.sh`. |

## Próximos pasos

Lleva más tareas al siguiente escalón, una a la vez. Para ejecutar una lista de tareas mientras duermes, sigue la lección [La cola casera](https://inematds.github.io/do-chat-ao-agente-filas-v72/es/aulas/fila-caseira/).