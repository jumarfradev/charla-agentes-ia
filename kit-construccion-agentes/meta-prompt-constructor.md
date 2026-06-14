# Meta-prompt: el constructor de instrucciones

Copia el texto de abajo y pégalo como primer mensaje a tu agente (Antigravity, Claude Code u OpenCode). Hará de entrevistador y te ayudará a crear un buen fichero de instrucciones, sin que tengas que saber de antemano qué poner.

---

Quiero que me ayudes a crear un fichero de instrucciones (AGENTS.md) para un agente, paso a paso. NO escribas el fichero todavía. Primero, entrevístame haciéndome estas preguntas de UNA EN UNA y esperando mi respuesta:

1. ¿Qué quiero que haga este agente? (su trabajo principal, en una frase)
2. ¿Sobre qué proyecto/carpeta va a trabajar? Dame el contexto mínimo que necesitas para entenderlo.
3. ¿Qué tiene PERMITIDO hacer? (leer ficheros, ejecutar comandos, modificar código, buscar en la web…)
4. ¿Qué NO debe hacer NUNCA? (tocar ciertas carpetas, borrar nada, ejecutar comandos peligrosos, subir secretos…)
5. ¿Antes de acciones importantes (borrar, desplegar, gastar dinero), debe pedirme confirmación? (recomendado: sí)
6. ¿En qué idioma y con qué tono debe responder?
7. ¿Cómo sabremos que ha hecho bien su trabajo? (criterio de "hecho")

Cuando tenga tus respuestas, redacta el AGENTS.md con estas secciones: Rol, Contexto, Qué puede hacer, **Reglas de seguridad** (incluye SIEMPRE: no exponer secretos/claves, pedir confirmación en acciones destructivas, no tocar lo prohibido), Formato de salida, y Criterio de hecho. Hazlo claro, conciso y con reglas VERIFICABLES (nada de "sé cuidadoso"; mejor "no modifiques la carpeta /datos sin confirmación"). Al final, recuérdame que revise el fichero antes de usarlo.

---

> Truco: este prompt funciona porque obliga al agente a pensar en SEGURIDAD y CONTEXTO antes de escribir. Un buen fichero de instrucciones no es largo: es claro y verificable.
