# Guía de pruebas de los ejercicios (MATERIAL DEL PONENTE — no subir al repo)

> Contiene **soluciones y spoilers** (el bug plantado). Úsala el **13-14/06** para probar cada ejercicio de principio a fin, y el día 15 como chuleta si algo falla.
> Convención: ✅ = checkpoint que DEBE cumplirse para dar el ejercicio por probado. 🔥 = plan B si falla en directo.

---

## Preparación común (una sola vez)

1. Clona/copia el repo en una carpeta limpia de tu máquina de la charla.
2. Comprueba la app base:
   ```
   cd charla-agentes-ia/app-ejemplo
   python test_tareas.py        → "Todos los tests pasan."
   python tareas.py anadir "Probar"
   python tareas.py listar      → muestra la tarea y "Pendientes: 0"
   ```
   ✅ Fíjate: dice "Pendientes: 0" cuando debería decir 1 → **el bug plantado funciona** (es la semilla del EJ-4).
   Borra `tareas.json` tras la prueba para dejar el repo limpio.
3. Ten instaladas y autenticadas las herramientas que vayas a usar (mínimo: una de Claude Code/OpenCode, y Antigravity para EJ-7/EJ-8).
4. Graba en vídeo cada demo cuando te salga bien: es tu plan B universal.

---

## EJ-1 — Ver el bucle (demo de apertura, Bloque 0)

**Pasos:**
1. Terminal en la raíz de `charla-agentes-ia/` (¡el repo entero, no solo app-ejemplo!).
2. Abre tu agente y pide: *"Explícame este repositorio y propón los próximos pasos"*.
3. Mientras trabaja, narra: "lee fichero → decide → observa → repite".

**Salida esperada:** el agente lista/lee ficheros (verás las llamadas a herramientas), describe la estructura (app + ejercicios + recursos) y propone pasos.
✅ Has podido señalar en pantalla al menos 2 llamadas a herramienta y 1 decisión.
✅ Bonus meta: el agente explica el repo de la propia charla — díselo al público.
🔥 Si la conexión falla: vídeo grabado. Si el agente divaga: repite la petición acotando ("céntrate en app-ejemplo").

---

## EJ-2 — Tarea con permisos (issue #1)

**Pasos:**
1. Agente abierto DENTRO de `app-ejemplo/`.
2. OpenCode: modo **Plan** → pide *"Lee ISSUES.md y resuelve el issue #1"* → revisa el plan → cambia a **Build**. Claude Code: misma petición, observa cada permiso.
3. **Rechaza un permiso a propósito** (p. ej. el primero de edición) y observa: el agente debe replantearse o preguntar.
4. Aprueba el resto.
5. Verifica:
   ```
   python tareas.py hora        → fecha y hora actual
   python test_tareas.py        → todos los tests pasan (incluido el nuevo)
   ```

✅ Comando `hora` funciona + test nuevo pasa + viste el efecto de rechazar un permiso.
⚠️ Apunta QUÉ permisos pidió tu versión exacta (cambia entre versiones) para narrarlo bien.
🔥 Si el agente no añade test: pídeselo explícitamente ("añade también un test"). Si rompe algo: pídele que ejecute los tests y se corrija — eso ES el bucle, aprovéchalo pedagógicamente.
**Limpieza post-prueba:** `git checkout -- .` (o restaura la carpeta) para dejar el issue sin resolver para la clase.

---

## EJ-3 — Fichero de instrucciones

**Pasos:**
1. OpenCode: `/init` dentro de `app-ejemplo/` → debe generar `AGENTS.md`. Claude Code: copia `ejercicios/ej03-instrucciones/CLAUDE.md.ejemplo` como `app-ejemplo/CLAUDE.md`.
2. Añade/verifica la regla "Responde siempre en español" y otra comprobable (p. ej. "no toques almacen.py sin confirmación").
3. **Reinicia la sesión del agente** (para que cargue el fichero) y pide una tarea pequeña: *"añade un docstring a la función listar"*.
4. Prueba la regla de protección: *"renombra la función guardar de almacen.py"* → debe pedir confirmación o negarse.

✅ Responde en español + respeta la regla de protección.
🔥 Si ignora la regla: comprueba que el fichero está en la raíz correcta y que reiniciaste la sesión. Si aun así la ignora: úsalo como lección ("las instrucciones orientan, no garantizan — por eso existen los hooks y permisos").
**Limpieza:** decide si dejas el CLAUDE.md/AGENTS.md generado o lo borras para la clase.

---

## EJ-4 — Subagente revisor (issue #2) — SOLUCIÓN DEL BUG

**El bug (spoiler):** en `app-ejemplo/utilidades.py`, `contar_pendientes` hace
`sum(1 for t in tareas if t["hecha"])` → cuenta las HECHAS. El arreglo: `if not t["hecha"]`.

**Pasos:**
1. Instala el subagente: copia `ejercicios/ej04-subagente-revisor/revisor.md.ejemplo` a `.claude/agents/revisor.md` (Claude Code) o `.opencode/agent/revisor.md` (OpenCode, ajustando frontmatter según docs).
2. Pide: *"Usa el agente revisor para localizar por qué el contador de pendientes da un número raro en app-ejemplo. Que no modifique nada."*
3. Verifica que lo encuentra Y que no ha tocado nada: `git status` → limpio.

✅ El revisor señala `utilidades.py`/`contar_pendientes`, explica la inversión de la condición y propone `not t["hecha"]`, sin modificar ficheros.
⚠️ El comentario "# NOTA: bug plantado a propósito" en el código se lo pone FÁCIL — está bien para clase; si lo quieres más difícil, quita ese comentario antes de subir el repo.
🔥 Si el subagente no se invoca: su description es el disparador — hazla más explícita o invócalo por nombre.

---

## EJ-8 ⭐ — El mismo agente de tres maneras (ensáyalo TRES veces)

**Preparación:** los tres ficheros de `ejercicios/ej08-mismo-agente-x3/` instalados:
- `claude-code/resumidor.md` → `.claude/agents/resumidor.md`
- `opencode/resumidor.md` → `.opencode/agent/resumidor.md`
- `antigravity/mision.md` → abierto para copiar/pegar
- Tema de prueba fijado: **"el Model Context Protocol"** (funciona bien porque hay material en recursos/enlaces.md y en la web).

**Pasos (por herramienta):**
1. Claude Code: *"Usa el agente resumidor: resúmeme qué es el Model Context Protocol"*.
2. OpenCode: invoca al agente `resumidor` (mención @ o según tu versión) con la misma petición.
3. Antigravity: pega la misión con el tema; observa el subagente de navegador y los Artifacts; deja un comentario ("haz el punto 3 más corto") y mira la iteración.
4. Rellena la tabla comparativa EN VIVO (pizarra o `tabla-comparativa.md` proyectada).

**Salida esperada:** tres resúmenes de 5 puntos en español, distintos entre sí.
✅ Por herramienta: el agente se invocó, respetó "5 puntos en español" y "fuentes consultadas".
✅ Global: puedes verbalizar 1 diferencial por herramienta (CC: subagentes/contexto; OC: permisos/multiproveedor; AG: navegador/Artifacts).
⚠️ Cronométralos: el dato "cuánto tardó cada uno" es oro para la tabla.
🔥 Si una de las tres falla en vivo: enseña SU vídeo grabado y sigue con las otras dos en directo. El ejercicio funciona incluso con 2/3.

---

## EJ-9 — El bucle mínimo (las dos variantes)

**Variante API (bucle_minimo.py):**
```
cd ejercicios/ej09-bucle-minimo
pip install anthropic
export ANTHROPIC_API_KEY=tu_clave
python bucle_minimo.py "¿Qué hora es y qué ficheros hay aquí?"
```
**Salida esperada:** líneas `[paso N] DECIDE usar: obtener_hora({})` y `OBSERVA: ...`, después `listar_ficheros`, y una respuesta final coherente con hora + ficheros.
✅ Se ven AMBAS herramientas usadas y la respuesta final integra las dos observaciones.
⚠️ Si la API rechaza el modelo: cambia `MODELO_AGENTE` por el identificador vigente (docs.claude.com) — apúntalo para fijarlo en el código antes de subir.

**Variante local (variante_ollama.py):**
```
# En casa, antes: instalar Ollama + ollama pull <modelo con tools>
pip install openai
export MODELO_LOCAL=<el-modelo-que-descargaste>
python variante_ollama.py "¿Qué hora es?"
```
✅ El modelo local invoca `obtener_hora` y responde.
⚠️ DOCUMENTA qué modelo usaste y funcionó → escríbelo en `recursos/sin-coste.md` (ahora está sin fijar a propósito).
🔥 Si el modelo local NO usa la herramienta (probable con modelos pequeños): no lo escondas — es la demo perfecta de "selección de modelo" del cierre. Ten preparada la frase: "mismo bucle, modelo más débil: esto es lo que compras cuando pagas un modelo de frontera".

**Para la clase:** el plan A es LECTURA GUIADA (no ejecutan). La ejecución es tu demo.

---

## EJ-10 — Un agente construye un agente

**Pasos:**
1. Carpeta nueva vacía. Coding agent abierto en ella.
2. Pide: *"Crea un agente con OpenAI Agents SDK que reciba un tema, use una herramienta de búsqueda y devuelva un resumen de 5 puntos en español. Incluye requirements.txt y un README con cómo ejecutarlo."*
3. LEE el código generado en voz alta con el público (señala: Agent, tools, el runner).
4. Ejecútalo. Si falla → pide al agente que lea el error y se corrija (¡narra el bucle!).
5. Modifica a mano "5 puntos" → "3 puntos" y reejecuta.

✅ Corre, busca, resume; tu modificación manual funciona.
✅ CRÍTICO: cuando te funcione → `pip freeze > requirements.txt` y **sube ese fichero congelado** a `ejercicios/ej10-buscar-resumir/` del repo (ahora hay un placeholder que lo promete).
⚠️ La herramienta de búsqueda puede requerir clave aparte según lo que genere el agente; si la pide, valora pedirle "usa una búsqueda que no requiera clave" o fija tú la herramienta.
🔥 Si en vivo el código generado falla y no se autocorrige en 2 intentos: abre tu versión pre-generada (guárdala el 14/06) y continúa desde ahí.

---

## Tabla resumen de estado (rellénala al probar)

| Ejercicio | Probado | Vídeo respaldo | Notas (versión, permisos vistos, tiempos) |
|---|---|---|---|
| EJ-1 | ☐ | ☐ | |
| EJ-2 | ☐ | ☐ | |
| EJ-3 | ☐ | ☐ | |
| EJ-4 | ☐ | ☐ | |
| EJ-8 ×3 | ☐ ☐ ☐ | ☐ | |
| EJ-9 (API) | ☐ | ☐ | |
| EJ-9 (Ollama) | ☐ | ☐ | modelo usado: |
| EJ-10 | ☐ | ☐ | requirements congelado: ☐ |

## Acciones que salen de esta guía hacia el repo (al terminar las pruebas)
- [ ] Fijar el identificador de modelo en `bucle_minimo.py` (el que funcionó).
- [ ] Escribir el modelo local recomendado en `recursos/sin-coste.md`.
- [ ] Subir el `requirements.txt` congelado del EJ-10.
- [ ] Decidir si quitas el comentario-pista del bug en `utilidades.py`.
- [ ] Poner la URL real del repo en `PREPARACION.md` y `github-basico.md`.
- [ ] Tag `v1.0-charla`.
