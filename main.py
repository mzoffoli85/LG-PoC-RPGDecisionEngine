import argparse
import os
from dotenv import load_dotenv
from state import RPGState
from graph import build_graph

load_dotenv()

CLASES_VALIDAS = {"guerrero", "mago", "ladrón", "ladron"}


def write_game_log(final_state: RPGState) -> str:
    nombre = final_state["personaje"].split("(")[0].strip()
    os.makedirs("outputs", exist_ok=True)
    path = os.path.join("outputs", f"game_log_{nombre}.md")

    lines = []
    lines.append(f"# Partida: {final_state['personaje']}\n")
    lines.append(f"HP: {final_state['hp']}/{final_state['hp_max']} | Turnos: {final_state['turno']}\n\n")

    escenas      = final_state.get("escenas", [])
    opciones_log = final_state.get("opciones_log", [])
    decisiones   = final_state["decisiones"]
    outcomes     = final_state["outcomes"]
    n = max(len(escenas), len(decisiones), len(outcomes))

    for i in range(n):
        lines.append(f"## Turno {i + 1}\n")
        if i < len(escenas):
            lines.append(f"**Escena:** {escenas[i]}\n\n")
        if i < len(opciones_log):
            ops = opciones_log[i]
            lines.append(f"**Opciones:** " + " | ".join(f"{j+1}) {op}" for j, op in enumerate(ops)) + "\n\n")
        if i < len(decisiones):
            lines.append(f"**Decisión:** {decisiones[i]}\n\n")
        if i < len(outcomes):
            lines.append(f"**Resultado:** {outcomes[i]}\n\n")

    lines.append("## Final\n")
    if final_state["hp"] <= 0:
        lines.append(f"**Estado:** Muerto en el turno {final_state['turno']}\n\n")
    else:
        lines.append(f"**Estado:** Aventura completada en {final_state['turno']} turnos\n\n")

    inv = final_state["inventario"]
    lines.append(f"**Inventario final:** {', '.join(inv) if inv else 'ninguno'}\n")

    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)

    return path


def main():
    parser = argparse.ArgumentParser(description="RPG Decision Engine — LangGraph PoC #2")
    parser.add_argument("--nombre", required=True, help="Nombre del personaje")
    parser.add_argument("--clase",  required=True, choices=list(CLASES_VALIDAS), help="Clase del personaje")
    args = parser.parse_args()

    clase = "ladrón" if args.clase == "ladron" else args.clase

    initial_state: RPGState = {
        "personaje":    f"{args.nombre} ({clase})",
        "hp":           0,
        "hp_max":       0,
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

    app = build_graph()
    final_state = app.invoke(initial_state)

    log_path = write_game_log(final_state)
    print(f"\n📄 Log guardado en: {log_path}")


if __name__ == "__main__":
    main()
