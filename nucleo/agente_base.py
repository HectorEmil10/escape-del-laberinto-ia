from abc import ABC, abstractmethod
from typing import Any

from nucleo.estado import EstadoJuego


class AgenteBase(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    @abstractmethod
    def elegir_movimiento(self, estado: EstadoJuego) -> str:
        pass

    def reiniciar(self) -> None:
        pass

    def obtener_estadisticas(self) -> dict[str, Any]:
        return {}