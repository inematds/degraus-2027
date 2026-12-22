# Playbook: lleva una tarea del escalón 2 al 5

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## Lo que vas a construir

Una carpeta en la que la IA hace una tarea tuya. Un programa verifica el resultado, un programador repite la tarea a la hora indicada y una alarma te avisa si algo falla. En cada paso, `subiu.py` te dice en qué escalón está la tarea.

```text
pedido.md + AGENTS.md → la IA hace la tarea → resumo.md → conferir.py → prova.md → diario.csv → subiu.py indica el escalón
                                                            └ si falla → alarma
```

## Antes de empezar

- Python 3.8 o posterior y Git. El kit se probó en Linux con Python 3.12 el 22/12/2026. Los comandos son para Linux y Mac. En Windows, usa Git Bash y cambia `python3` por `python`.
- Un agente que trabaje con archivos, como Claude Code o Codex, con tu suscripción. `subiu.py` no consume cuota de IA.
- Una tarea que repitas y cuyo resultado puedas verificar. Para practicar, usa el ejemplo del repositorio.

## Cómo queda la carpeta al final

```text
minhas-tarefas/resumo-de-pedidos/
├── ficha.txt            el nombre de la tarea, si es crítica y qué archivo entrega
├── pedido.md            la instrucción que funciona (escalón 2)
├── pedidos.csv          los datos de la tarea
├── AGENTS.md            las reglas que sigue la IA (se escriben en el paso 3 y se exigen en el escalón 4)
├── resumo.md            la entrega que hace la IA (escalón 3)
├── conferir.py          compara la entrega con los datos (escalón 4)
├── prova.md             el resultado de la verificación (escalón 4)
├── diario.csv           una línea por ejecución
├── rotina.py            la rutina que llama el programador (escalón 5)
├── rotina.txt           qué IA se usa y cómo avisarte (escalón 5)
└── alarme-testado.txt   el aviso de falla generado durante la prueba (escalón 5)
```

## Paso 1: descarga y prueba el kit · ⚙️ script

```bash
git clone https://github.com/inematds/degraus-2027 && cd degraus-2027
python3 -m unittest discover -s tests
```

El kit responde en portugués. Verifica que la última línea diga `OK`.

## Paso 2: guarda la instrucción (escalón 2) · 🧠 tú

```bash
python3 subiu.py novo minhas-tarefas/resumo-de-pedidos
cp exemplos/resumo-de-pedidos/{ficha.txt,pedido.md,pedidos.csv} minhas-tarefas/resumo-de-pedidos/
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

El ejemplo es de una tienda ficticia, así que la ficha indica que la tarea no es crítica. Para tu propia tarea, completa `ficha.txt` sin copiar el ejemplo. En la línea `entrega`, escribe el nombre del archivo que quieres recibir. Pega en `pedido.md` la instrucción que ya usas en el chat y pon los datos en la carpeta. En los siguientes comandos, cambia `resumo-de-pedidos` por el nombre de tu carpeta.

Verifica que aparezca `Degrau 2: A IA ajuda, você copia e cola`.

## Paso 3: la IA hace la tarea en la carpeta (escalón 3, en construcción) · 🤖 Claude Code o Codex

Escribe tres reglas en `AGENTS.md` en lugar de los `<TROCAR…>`. Para el ejemplo, usa estas:

```text
# Reglas de esta tarea

- Cada número de resumo.md debe salir de pedidos.csv.
- No cambies pedidos.csv.
- resumo.md tiene tres líneas, con este formato: "- Pedidos: 0", "- Soma dos valores: R$ 0" y "- Produto que mais saiu: nome (0 pedidos)".
```

Para tu propia tarea, adapta las tres reglas. Indica de dónde salen los datos, qué archivos no puede cambiar la IA y qué formato debe tener la entrega.

Abre el agente dentro de la carpeta de la tarea y pega esta instrucción. Sirve para cualquier tarea:

```text
Lee AGENTS.md, ficha.txt, pedido.md y los demás archivos de esta carpeta. Antes de escribir, dime qué vas a
hacer y qué archivos vas a usar. Cuando te diga que sí, haz la tarea y guarda el archivo indicado en la línea "entrega" de ficha.txt.
No cambies ningún otro archivo.
```

Lee la entrega, vuelve a la carpeta `degraus-2027` y registra la ejecución. Si corregiste algo, usa `--corrigi sim`.

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova nao --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

La verificación aún no existe, por eso se usa `--prova nao`. Comprueba que aparezca `Degrau 3: Construindo`.

## Paso 4: la IA aporta la prueba (escalón 4, en monitoreo) · 🤖 agente + 🧠 tú

**Si usas el ejemplo**, copia el verificador que ya está listo:

```bash
cp exemplos/resumo-de-pedidos/conferir.py minhas-tarefas/resumo-de-pedidos/
python3 minhas-tarefas/resumo-de-pedidos/conferir.py
```

Verifica que aparezcan tres líneas que empiecen con `OK`.

**Si usas tu propia tarea**, abre el agente dentro de la carpeta y pídele lo siguiente:

```text
Escribe un conferir.py que compare el archivo de entrega (indicado en ficha.txt) con los datos de origen y guarde prova.md,
con una línea por elemento que empiece con OK o FALHOU. Debe terminar con el código 1 si algo falla y con 0 si todo pasa.
Luego cambia a propósito un número de la entrega, muestra que el verificador dice FALHOU y deshaz el cambio.
```

Comprueba que aparezca `FALHOU` para el número que cambiaste. Después de deshacer el cambio, verifica que todas las líneas empiecen con `OK`.

Ahora ejecuta la tarea 3 veces. En cada ejecución, pídele al agente que vuelva a hacerla a partir de los datos, ejecuta `conferir.py`, lee **solo** `prova.md` y registra el resultado:

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente sim
python3 subiu.py ver minhas-tarefas/resumo-de-pedidos
```

Después de la tercera ejecución, verifica que aparezca `Degrau 4: Monitorando`. Si la tarea es crítica, detente aquí. Este es el límite adecuado.

## Paso 5: la tarea se ejecuta sin ti (escalón 5) · ⚙️ programador

`rotina.py` llama a la IA, ejecuta el verificador y te avisa si algo falla. Copia los archivos a la carpeta de la tarea:

```bash
cp modelos/rotina.py modelos/rotina.txt minhas-tarefas/resumo-de-pedidos/
```

Abre `rotina.txt` y elige los valores:

```text
agente: claude
aviso: tela
```

- En **agente**, pon `claude` (Claude Code) o `codex` (Codex), según cuál uses.
- En **aviso**, `tela` muestra un aviso en la pantalla de esta computadora. Si quieres recibirlo en el celular o por correo, pídele al agente un comando que te envíe el mensaje y ponlo en lugar de `tela`. La rutina agrega el mensaje al final del comando.

**Primero, ejecuta la tarea de verdad.** Esta ejecución llama a la IA y consume un poco de la cuota de tu suscripción:

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py
```

Verifica que aparezca `OK: a IA fez e a prova passou.`

**Después, prueba la alarma.** Este comando provoca una falla sin llamar a la IA:

```bash
python3 minhas-tarefas/resumo-de-pedidos/rotina.py --testar-alarme
```

Comprueba que **tú** recibiste el aviso y que la carpeta contiene `ALARME.txt` con `FALHOU`. Guarda el resultado de la prueba solo si viste el aviso:

```bash
mv minhas-tarefas/resumo-de-pedidos/ALARME.txt minhas-tarefas/resumo-de-pedidos/alarme-testado.txt
```

## Programación y seguimiento

El programador necesita la ruta completa de la carpeta. Puedes verla con este comando:

```bash
cd minhas-tarefas/resumo-de-pedidos && pwd && cd ../..
```

**Linux y Mac.** `cron` es el programador del sistema. Ábrelo con `crontab -e` y agrega esta línea. Sustituye `/endereco/da/pasta` por la ruta que apareció. La tarea se ejecutará todos los días a las 8:00:

```text
0 8 * * * python3 "/endereco/da/pasta/rotina.py"
```

**Windows.** En PowerShell, usa la ruta de tu carpeta. Como el kit se probó en Linux, verifica el funcionamiento en Windows con una ejecución real y una prueba de la alarma antes de depender de la programación:

```text
schtasks /create /tn "Degraus 2027" /sc daily /st 08:00 /tr "python C:\endereco\da\pasta\rotina.py"
```

- **¿Se ejecutó correctamente?** En la carpeta de la tarea, `rotina.log` agrega una línea con la fecha, la hora y `OK`.
- **¿Falló?** Recibes el aviso que probaste y el motivo queda en `ALARME.txt`.
- **¿No aparece el `OK` de hoy en `rotina.log`?** Busca primero una línea `FALHOU` con la fecha de hoy en `rotina.log` o en `ALARME.txt`. Si está, la ejecución ocurrió y falló, y ahí mismo dice el motivo. Si no hay ninguna línea de hoy, la rutina no empezó: la computadora estaba apagada o la programación está mal. En ese caso no llega ningún aviso.
- **Registra cada día.** `subiu.py` no lee el programador. Tú llevas el registro:

```bash
python3 subiu.py anotar minhas-tarefas/resumo-de-pedidos --prova sim --corrigi nao --presente nao
```

  Si la ejecución falló, usa `--prova nao`.

- **Para detener la tarea**, borra la línea con `crontab -e` o, en Windows, usa `schtasks /delete /tn "Degraus 2027"`.

Después de 7 días distintos sin correcciones, verifica que aparezca `Degrau 5: A IA fazendo o que você fazia`. Puedes configurar todo en un día. Demostrar que llegaste al escalón 5 toma los 7 días.

## Si algo sale mal

| Qué aparece | Qué hacer |
|---|---|
| `ficha.txt ainda tem <TROCAR…>` | Completa las tres líneas de la ficha. |
| `diario.csv, linha N: data no formato AAAA-MM-DD` | Corrige la fecha de esa línea. |
| La tarea bajó de escalón | Una ejecución necesitó una corrección o falló en la verificación. Escribe la regla que faltaba en `AGENTS.md` y vuelve a contar desde cero. |
| `não achei o programa claude` (o `codex`) | El programador busca los programas en menos carpetas que tú. Pídele al agente que encuentre dónde está instalado `claude` y agregue esa carpeta a la lista `caminhos` de `rotina.py`. |
| `O aviso não saiu neste computador` | En `rotina.txt`, pon un comando que te envíe un mensaje como valor de `aviso:` y repite la prueba. |
| `a data … ainda não chegou` | El registro solo acepta la fecha de hoy o fechas anteriores. |

## Próximos pasos

Lleva otra tarea al siguiente escalón. Hazlo de una en una. Para ejecutar una lista de tareas mientras duermes, sigue la lección [La cola casera](https://inematds.github.io/do-chat-ao-agente-filas-v72/es/aulas/fila-caseira/).