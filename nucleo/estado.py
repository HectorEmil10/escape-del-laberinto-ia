from dataclasses import dataclass
from typing import Literal

from nucleo.mapa import ACCIONES, Laberinto, Posicion

Actor = Literal["HUMANO", "AGENTE"]


@dataclass(frozen=True)
class EstadoJuego:
    laberinto: Laberinto
    pos_jugador: Posicion
    pos_agente: Posicion
    turno: Actor = "HUMANO"
    numero_turno: int = 1


def estado_inicial(laberinto: Laberinto) -> EstadoJuego:
    return EstadoJuego(
        laberinto=laberinto,
        pos_jugador=laberinto.inicio_jugador,
        pos_agente=laberinto.inicio_agente,
        turno="HUMANO",
        numero_turno=1,
    )


def es_captura(estado: EstadoJuego) -> bool:
    return estado.pos_jugador == estado.pos_agente


def es_escape(estado: EstadoJuego) -> bool:
    # Si comparten la salida en el mismo movimiento, prevalece la captura del agente.
    return estado.pos_jugador == estado.laberinto.salida and not es_captura(estado)


def test_terminal(estado: EstadoJuego) -> bool:
    return es_captura(estado) or es_escape(estado)


def movimientos_validos(estado: EstadoJuego, actor: Actor | None = None) -> list[str]:
    if test_terminal(estado):
        return []
    actor_objetivo = actor or estado.turno
    posicion_actual = estado.pos_jugador if actor_objetivo == "HUMANO" else estado.pos_agente
    return [accion for accion, _ in estado.laberinto.vecinos(posicion_actual)]


def aplicar_movimiento(estado: EstadoJuego, accion: str) -> EstadoJuego:
    if test_terminal(estado):
        raise ValueError("No se pueden aplicar movimientos sobre un estado terminal.")
    if accion not in ACCIONES:
        raise ValueError(f"Acción desconocida: '{accion}'. Válidas: {list(ACCIONES.keys())}")

    nueva_pos = _calcular_destino_valido(estado, accion)

    if estado.turno == "HUMANO":
        return EstadoJuego(
            laberinto=estado.laberinto,
            pos_jugador=nueva_pos,
            pos_agente=estado.pos_agente,
            turno="AGENTE",
            numero_turno=estado.numero_turno,
        )

    # El número de turno avanza cuando completa su jugada el agente y vuelve a tocar al humano.
    return EstadoJuego(
        laberinto=estado.laberinto,
        pos_jugador=estado.pos_jugador,
        pos_agente=nueva_pos,
        turno="HUMANO",
        numero_turno=estado.numero_turno + 1,
    )


def sucesores(estado: EstadoJuego) -> list[tuple[str, EstadoJuego]]:
    return [(accion, aplicar_movimiento(estado, accion)) for accion in movimientos_validos(estado)]


def _calcular_destino_valido(estado: EstadoJuego, accion: str) -> Posicion:
    dx, dy = ACCIONES[accion]
    origen = estado.pos_jugador if estado.turno == "HUMANO" else estado.pos_agente
    destino = (origen[0] + dx, origen[1] + dy)
    if not estado.laberinto.es_transitable(destino):
        raise ValueError(f"Movimiento inválido '{accion}' para {estado.turno} hacia {destino}.")
    return destino