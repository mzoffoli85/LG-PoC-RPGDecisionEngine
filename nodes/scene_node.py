import os
from state import RPGState
from llm import get_llm


def scene_node(state: RPGState) -> dict:
    turno = state["turno"] + 1
    print(f"\n--- Turno {turno} ---")

    prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "scene.txt")
    with open(prompt_path, encoding="utf-8") as f:
        template = f.read()

    inventario = ", ".join(state["inventario"]) if state["inventario"] else "ninguno"
    ultimo_outcome = state["outcomes"][-1] if state["outcomes"] else "comienzo de la aventura"

    prompt = template.format(
        personaje=state["personaje"],
        turno=turno,
        hp=state["hp"],
        hp_max=state["hp_max"],
        inventario=inventario,
        ultimo_outcome=ultimo_outcome,
    )

    llm = get_llm()
    respuesta = llm.invoke(prompt).content.strip()
    print(f"🌍 Escena: {respuesta[:80]}...")

    return {
        "turno":   turno,
        "escena":  respuesta,
        "escenas": state["escenas"] + [respuesta],
    }
