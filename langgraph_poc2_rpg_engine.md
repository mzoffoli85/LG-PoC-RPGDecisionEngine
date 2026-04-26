# LangGraph PoC #2 — RPG Decision Engine
> Este archivo es el inicializador del proyecto. Léelo completo antes de escribir una sola línea de código.

---

## Contexto del proyecto

Segundo PoC de una serie de 5 construidos con **LangGraph** en Python. El foco es **State Management** — cómo el estado fluye, muta y condiciona el comportamiento del grafo a lo largo de múltiples ciclos.

**Serie completa:**
1. ✅ News Summarizer *(Graphs + Nodes + Edges)*
2. 👉 **RPG Decision Engine** *(State Management)* ← este proyecto
3. ⬜ Conditional Edges
4. ⬜ Human in the Loop
5. ⬜ Multi-agent con LangGraph

---

## Objetivo del PoC

Un motor de decisiones RPG donde el estado del personaje (HP, inventario, historial) muta en cada turno. El grafo corre en loop hasta que el personaje muere o completa la aventura. El foco está en **cómo el estado condiciona cada nodo y persiste entre ciclos**.

---

## ¿Qué hace el sistema?

```
INPUT: nombre del personaje + clase (guerrero, mago, ladrón)

GRAFO:
Node 1 — Init        → crea estado inicial según clase
Node 2 — Scene       → describe la escena actual usando el estado
Node 3 — Decision    → genera 3 opciones de acción para el jugador
Node 4 — Outcome     → resuelve la decisión, modifica HP e inventario
Node 5 — StatusCheck → evalúa si el personaje sigue vivo

Edges:
Init → Scene → Decision → Outcome → StatusCheck
StatusCheck → Scene  (si vivo = True)
StatusCheck → END    (si vivo = False)

OUTPUT: game_log_PERSONAJE.md con el historial completo de la partida
```

---

## Estado compartido

```python
class RPGState(TypedDict):
    personaje:  str        # nombre + clase
    hp:         int        # salud actual (inicia según clase)
    hp_max:     int        # salud máxima
    inventario: list[str]  # items acumulados durante la partida
    escena:     str        # descripción de la escena actual
    decisiones: list[str]  # historial de todas las decisiones tomadas
    outcomes:   list[str]  # historial de resultados de cada decisión
    turno:      int        # número de turno actual
    vivo:       bool       # condición de fin de juego
```

### HP inicial por clase
```python
HP_INICIAL = {
    "guerrero": 100,
    "mago":      60,
    "ladrón":    75
}
```

---

## Arquitectura del grafo

```python
graph = StateGraph(RPGState)

graph.add_node("init",        init_node)
graph.add_node("scene",       scene_node)
graph.add_node("decision",    decision_node)
graph.add_node("outcome",     outcome_node)
graph.add_node("statuscheck", statuscheck_node)

graph.add_edge(START,          "init")
graph.add_edge("init",         "scene")
graph.add_edge("scene",        "decision")
graph.add_edge("decision",     "outcome")
graph.add_edge("outcome",      "statuscheck")

graph.add_conditional_edges(
    "statuscheck",
    lambda state: "scene" if state["vivo"] else END
)
```

---

## Estructura de carpetas

```
langgraph-poc2-rpg-engine/
├── main.py              # Entry point — recibe personaje y clase
├── graph.py             # Definición del grafo, edges y loop
├── state.py             # RPGState TypedDict + HP_INICIAL
├── nodes/
│   ├── __init__.py
│   ├── init_node.py         # Crea estado inicial según clase
│   ├── scene_node.py        # Describe escena usando estado actual
│   ├── decision_node.py     # Genera 3 opciones de acción
│   ├── outcome_node.py      # Resuelve decisión y muta HP/inventario
│   └── statuscheck_node.py  # Evalúa vivo/muerto
├── prompts/
│   ├── scene.txt
│   ├── decision.txt
│   └── outcome.txt
├── outputs/             # game_log_PERSONAJE.md
├── .env.example
├── requirements.txt
└── README.md
```

---

## Cómo se ejecuta

```bash
# Instalar dependencias
pip install langgraph langchain-openai python-dotenv

# Configurar variables de entorno
cp .env.example .env

# Ejecutar
python main.py --nombre "Aldric" --clase guerrero
python main.py --nombre "Zara"   --clase mago
python main.py --nombre "Kael"   --clase ladrón

# Output en: outputs/game_log_Aldric.md
```

---

## Variables de entorno

```env
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

---

## Formato del output esperado

```markdown
# Partida: Aldric (Guerrero)
HP: 100 | Turnos: 5

## Turno 1
**Escena:** Estás en la entrada de una cueva oscura...
**Opciones:** 1) Entrar 2) Explorar alrededores 3) Acampar
**Decisión:** Entrar
**Resultado:** Encontraste una espada oxidada. HP -10 por una trampa.

## Turno 2
...

## Final
**Estado:** Muerto en el turno 5
**Inventario final:** espada oxidada, poción de salud
```

---

## Conceptos LangGraph que se practican

| Concepto | Dónde aparece |
|---|---|
| **Estado mutable** | HP e inventario cambian cada turno |
| **Estado como historial** | `decisiones` y `outcomes` acumulan todo |
| **Nodos que leen estado** | `scene_node` usa escena y turno anterior |
| **Nodos que escriben estado** | `outcome_node` muta HP e inventario |
| **Loop en el grafo** | StatusCheck vuelve a Scene mientras vivo |
| **Conditional edges** | Primer uso — decide si loop o END |
| **Condición de término** | `vivo = False` termina el grafo |

---

## Diferencia clave vs PoC #1

| | PoC #1 News Summarizer | PoC #2 RPG Engine |
|---|---|---|
| Flujo | Lineal, un paso | Cíclico, loop |
| Estado | Solo crece | Muta (HP baja, inventario cambia) |
| Edges | Todos fijos | Uno condicional (StatusCheck) |
| Término | Siempre llega a END | Depende del estado |

---

## Restricciones de scope

- ❌ No input del usuario en tiempo real durante la partida (el agente toma las decisiones)
- ❌ No persistir estado entre partidas distintas (eso es PoC posterior)
- ✅ El loop debe funcionar mínimo 3 turnos antes de terminar
- ✅ Foco en que el estado mute correctamente y los nodos lo lean bien
- ✅ Máximo 10 turnos por partida para acotar el scope

---

## Definition of Done

- [ ] `RPGState` definido con todos los campos
- [ ] 5 nodos implementados cada uno en su archivo
- [ ] Loop funciona: StatusCheck vuelve a Scene correctamente
- [ ] HP muta en cada turno según las decisiones
- [ ] Inventario acumula items encontrados
- [ ] Partida termina cuando `vivo = False` o turno >= 10
- [ ] Output se guarda como `.md` en `/outputs`
- [ ] Funciona con `python main.py --nombre X --clase Y`

---

## Orden de avance

```
✅ 1 — Graphs + Nodes + Edges    (News Summarizer)
👉 2 — State Management          (RPG Decision Engine) ← estás aquí
⬜ 3 — Conditional Edges
⬜ 4 — Human in the Loop
⬜ 5 — Multi-agent con LangGraph
```
