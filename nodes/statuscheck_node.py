from state import RPGState

MAX_TURNOS = 10


def statuscheck_node(state: RPGState) -> dict:
    hp    = state["hp"]
    turno = state["turno"]
    vivo  = hp > 0 and turno < MAX_TURNOS

    if not vivo:
        if hp <= 0:
            print(f"\n💀 {state['personaje']} ha muerto en el turno {turno}. HP: {hp}")
        else:
            print(f"\n🏆 Aventura completada. {state['personaje']} sobrevivió {turno} turnos.")
    else:
        print(f"   HP restante: {hp}/{state['hp_max']}")

    return {"vivo": vivo}
