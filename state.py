from typing import TypedDict

HP_INICIAL = {
    "guerrero": 100,
    "mago":     60,
    "ladrón":   75,
}

class RPGState(TypedDict):
    personaje:    str
    hp:           int
    hp_max:       int
    inventario:   list[str]
    escena:       str           # escena del turno actual
    opciones:     list[str]     # 3 opciones del turno actual
    escenas:      list[str]     # historial de escenas para el log
    opciones_log: list[list[str]]  # historial de opciones por turno
    decisiones:   list[str]     # historial de decisiones tomadas
    outcomes:     list[str]     # historial de resultados
    turno:        int
    vivo:         bool
