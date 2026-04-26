import os
import json
import re
from state import RPGState
from llm import get_llm


def _parse_outcome(text: str) -> dict:
    text = re.sub(r'```(?:json)?\n?', '', text).strip().rstrip('`')
    return json.loads(text)


def outcome_node(state: RPGState) -> dict:
    prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "outcome.txt")
    with open(prompt_path, encoding="utf-8") as f:
        template = f.read()

    opciones_fmt = "\n".join(f"{i+1}) {op}" for i, op in enumerate(state["opciones"]))

    prompt = template.format(
        personaje=state["personaje"],
        hp=state["hp"],
        hp_max=state["hp_max"],
        escena=state["escena"],
        opciones=opciones_fmt,
    )

    llm = get_llm()
    respuesta = llm.invoke(prompt).content.strip()

    try:
        data = _parse_outcome(respuesta)
    except (json.JSONDecodeError, ValueError):
        data = {
            "decision": state["opciones"][0] if state["opciones"] else "Avanzar",
            "resultado": respuesta[:200],
            "hp_delta": -5,
            "item": None,
        }

    decision   = data.get("decision", "")
    resultado  = data.get("resultado", "")
    hp_delta   = int(data.get("hp_delta", 0))
    item       = data.get("item")

    nuevo_hp   = max(0, min(state["hp"] + hp_delta, state["hp_max"]))
    inventario = state["inventario"] + ([item] if item else [])

    signo = "+" if hp_delta >= 0 else ""
    print(f"⚡ Decisión: {decision}")
    print(f"   Resultado: {resultado[:80]}...")
    print(f"   HP: {state['hp']} → {nuevo_hp} ({signo}{hp_delta})" + (f" | Ítem: {item}" if item else ""))

    return {
        "hp":         nuevo_hp,
        "inventario": inventario,
        "decisiones": state["decisiones"] + [decision],
        "outcomes":   state["outcomes"] + [resultado],
    }
