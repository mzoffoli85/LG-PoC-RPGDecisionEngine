import os
import re
from state import RPGState
from llm import get_llm


def _parse_opciones(text: str) -> list[str]:
    opciones = []
    for line in text.strip().splitlines():
        m = re.match(r'\d+\)\s*(.+)', line.strip())
        if m:
            opciones.append(m.group(1).strip())
    return opciones[:3]


def decision_node(state: RPGState) -> dict:
    prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "decision.txt")
    with open(prompt_path, encoding="utf-8") as f:
        template = f.read()

    inventario = ", ".join(state["inventario"]) if state["inventario"] else "ninguno"

    prompt = template.format(
        personaje=state["personaje"],
        escena=state["escena"],
        hp=state["hp"],
        hp_max=state["hp_max"],
        inventario=inventario,
    )

    llm = get_llm()
    respuesta = llm.invoke(prompt).content.strip()
    opciones = _parse_opciones(respuesta)

    if len(opciones) < 3:
        opciones = (opciones + ["Explorar el área", "Descansar", "Continuar avanzando"])[:3]

    print(f"🎲 Opciones: {' | '.join(opciones)}")

    return {
        "opciones":     opciones,
        "opciones_log": state["opciones_log"] + [opciones],
    }
