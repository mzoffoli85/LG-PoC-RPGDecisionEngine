import re
from state import RPGState, HP_INICIAL


def init_node(state: RPGState) -> dict:
    m = re.search(r'\((\w+)\)', state["personaje"])
    clase = m.group(1).lower() if m else "guerrero"
    hp = HP_INICIAL.get(clase, 75)

    print(f"\n⚔️  Iniciando partida: {state['personaje']}")
    print(f"   Clase: {clase} | HP: {hp}")

    return {
        "hp":           hp,
        "hp_max":       hp,
        "inventario":   [],
        "escena":       "",
        "opciones":     [],
        "escenas":      [],
        "opciones_log": [],
        "decisiones":   [],
        "outcomes":     [],
        "turno":        0,
        "vivo":         True,
    }
