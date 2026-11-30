"""Comprobación controlada de captura del guardián (única prueba conservada)."""

import unittest
from pathlib import Path

from agentes.nivel3_guardian import AgenteGuardian
from nucleo.estado import EstadoJuego
from nucleo.mapa import cargar_laberinto_desde_archivo
from nucleo.motor import MotorJuego, ResultadoNivel


RUTA_MAPA = Path(__file__).resolve().parents[1] / "mapas" / "nivel3.txt"


class TestGuardian(unittest.TestCase):
    def setUp(self):
        self.lab = cargar_laberinto_desde_archivo(RUTA_MAPA)
        self.agente = AgenteGuardian()

    def test_captura_en_motor(self):
        motor = MotorJuego([(self.lab, self.agente)])
        motor.estado = EstadoJuego(self.lab, (10, 9), (8, 9), "HUMANO")
        self.assertEqual(motor.ejecutar_turno_humano("IZQUIERDA"), ResultadoNivel.EN_CURSO)
        self.assertEqual(motor.ejecutar_turno_agente(), ("DERECHA", ResultadoNivel.CAPTURA_AGENTE))


if __name__ == "__main__":
    unittest.main()
