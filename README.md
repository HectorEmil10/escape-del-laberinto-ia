# Escape del laberinto — Las minas de Moria

Proyecto final de Inteligencia Artificial. Videojuego por turnos desarrollado en
Python con tres laberintos de 10 × 10. Gandalf (P) comienza en `(1, 1)`, debe
llegar a la salida (E) en `(10, 10)` y evitar al agente perseguidor (G).
El humano realiza su movimiento antes que el agente en cada turno.

## Agentes y algoritmos

| Nivel | Algoritmo | Código |
|---|---|---|
| 1 | Búsqueda A* con costo unitario y heurística Manhattan | `agentes/nivel1_astar.py` |
| 2 | Minimax con poda alfa-beta y profundidad de cuatro movimientos individuales | `agentes/nivel2_alfabeta.py` |
| 3 | Guardián de patrulla con reglas de Horn y encadenamiento hacia adelante | `agentes/nivel3_guardian.py` y `agentes/motor_logico.py` |

El núcleo administra el mapa, los estados, los turnos, los movimientos legales y
las condiciones de captura o escape. Los algoritmos de IA están separados de la
interfaz gráfica.

## Requisitos

- Python 3.10 o posterior.
- `pygame-ce` para la interfaz gráfica, instalado desde `requirements.txt`.
- Para jugar únicamente en consola no hace falta instalar PyGame.

Aunque el paquete se llama `pygame-ce`, en el código se importa como `pygame`.
Los agentes se implementaron en Python, sin bibliotecas externas de búsqueda o
inferencia.

## Instalación

Ejecutar los comandos desde la carpeta donde se encuentra `main.py`.

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Linux y macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

El entorno virtual es opcional. Si ya tienes Python y las dependencias instaladas,
puedes ejecutar el juego directamente. Para salir del entorno virtual, utiliza
`deactivate`.

## Ejecutar el juego

Con interfaz gráfica:

```bash
python main.py
```

En consola (sin necesidad de PyGame):

```bash
python main.py --consola
```

### Controles

| Tecla | Acción |
|---|---|
| W/A/S/D o flechas | Mover al jugador en PyGame |
| H | Mostrar u ocultar la última ruta calculada por A* |
| L | Alternar la iluminación |
| M | Activar o desactivar la música |
| R | Reiniciar el nivel |
| Enter | Continuar después de superar un nivel |
| Esc | Salir del juego gráfico |

En la consola se utilizan **W/A/S/D** (mayúsculas o minúsculas) y **Q** para salir.
Solo se aceptan movimientos válidos; no es posible atravesar obstáculos.

## Prueba controlada de captura

La carpeta `pruebas/` conserva una sola prueba automática:
`test_captura_en_motor`, en `pruebas/test_nivel3_guardian.py`.
Prepara un estado específico con el guardián en `(8,9)` y el jugador
en `(10,9)`. El jugador se mueve a la izquierda y llega a `(9,9)`;
el guardián lo detecta a su derecha, consulta `MoverDerecha_0` y
responde con `DERECHA`. La prueba verifica `CAPTURA_AGENTE` y que
la decisión provino del modo `INFERENCIA`, no solo del patrullaje.
La prueba no modifica el mapa original del nivel 3.

Desde la raíz del repositorio se ejecuta así:

```bash
python -m unittest pruebas.test_nivel3_guardian.TestGuardian.test_captura_en_motor -v
```

También puede ejecutarse con el descubrimiento automático de `unittest`,
que actualmente encontrará esa única prueba:

```bash
python -m unittest discover -s pruebas -v
```

## Estructura del proyecto

- `main.py`: inicia el videojuego y configura los tres niveles.
- `mapas/`: archivos de texto que representan los laberintos.
- `nucleo/`: mapa, estado, reglas de movimiento y administración de turnos.
- `agentes/`: A*, minimax alfa-beta y motor de inferencia proposicional.
- `interfaz/`: modo consola e interfaz gráfica con PyGame.
- `assets/`: imágenes de personajes, pantallas y música.
- `pruebas/`: pruebas unitarias y de integración.
- `requirements.txt`: dependencia gráfica.

La interfaz intenta cargar `assets/personajes/gandalf.png` y
`assets/personajes/troll.png`. El ZIP incluye `gandalf.png` y `balrog.png`,
pero no `troll.png`, de modo que el perseguidor se representa mediante el
dibujo alternativo previsto por la interfaz. Si se desea usar un sprite del
troll, habrá que proporcionar un archivo llamado `troll.png`.

## Informe y evidencias

El informe técnico y las capturas de ejecución se entregan por separado en
el documento PDF. El código fuente, los mapas y los recursos para reproducir la partida
se mantienen en este repositorio.

## Aviso sobre propiedad intelectual

Este videojuego es un proyecto académico, desarrollado con fines educativos y sin objetivos comerciales. 

Los nombres Gandalf y Minas de Moria, así como las referencias al universo de *El Señor de los Anillos*, pertenecen a las obras de J. R. R. Tolkien y a sus respectivos titulares de derechos.

Este proyecto es una adaptación no oficial, sin afiliación, patrocinio ni autorización de los titulares de dicha propiedad intelectual.
