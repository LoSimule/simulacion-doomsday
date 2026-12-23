# ¿Funcionarían los cañones de Avengers: Doomsday?

![Miniatura del video](miniatura.jpg)

Simulación en Python de dos Tierras que caen una hacia la otra y del empujón que haría falta para separarlas. Es el código del primer video de **LoSimulé**.

> ⚠️ Contiene spoilers del plan de la película.

🎬 **Video:** [PENDIENTE: enlace de YouTube]

## Resultado

Los cañones sí podrían salvar a los planetas. A la gente, probablemente no.

| Dato | Resultado |
| --- | --- |
| Tiempo hasta el choque, sin cañones | 82.1 horas |
| Velocidad de choque | 11.0 km/s |
| Distancia cuando faltan 36 horas | 304,313 km |
| Empujón necesario por planeta | 6,001 km/h |
| Destruir la Tierra, comparado con empujarla | 27 veces más energía |
| Calor para evaporar los océanos | 0.044 % de la energía del empujón |
| Con 90 % de la velocidad necesaria | chocan 33.3 días después |

## Cómo correrlo

Solo necesitas [Python 3](https://www.python.org/downloads/). No hay que instalar nada más.

1. Descarga este repositorio con **Code > Download ZIP** y descomprímelo.
2. Abre una terminal dentro de la carpeta. En Windows, escribe `cmd` en la barra de direcciones del Explorador y presiona Enter.
3. Ejecuta:

```
python simulacion_doomsday.py
```

Debe empezar así:

```
SIN CAÑONES
  Chocan en 82.1 horas
  Velocidad de choque: 11.0 km/s
```

Si dice que no reconoce `python`, prueba con `py simulacion_doomsday.py` en Windows o `python3 simulacion_doomsday.py` en Mac y Linux.

## Experimenta

Cambia estos valores al inicio del archivo y vuelve a correrlo:

| Variable | Qué hace | Prueba con |
| --- | --- | --- |
| `HORAS_ANTES` | Cuántas horas antes del choque se dispara | `12` o `1` |
| `POTENCIAS` | Qué fracción de la velocidad necesaria se aplica | `[0.95, 0.99, 1.02]` |
| `DISTANCIA_LUNA` | Distancia inicial entre las Tierras, en metros | `5e8` |

## Cómo funciona

El programa repite tres preguntas por cada segundo simulado: a qué distancia están, con cuánta fuerza se atraen y cuánto se movieron.

- **`aceleracion()`** usa la ley de gravitación de Newton, `a = 2GM/d²`. Lleva un 2 porque cada Tierra jala a la otra.
- **`avanzar()`** mueve los planetas un paso con el método *leapfrog*: media velocidad, posición completa, media velocidad. Así se acumula mucho menos error que con un cálculo directo.
- **`simular_caida()`** repite ese paso hasta que las superficies se tocan.
- **`simular_disparo()`** aplica el empujón y revisa si las Tierras vuelven a chocar en los siguientes 120 días.

Para que no regresen hay que cancelar la caída y además llegar a la velocidad de escape, `v = √(4GM/d)`. Cada planeta aporta la mitad.

## Lo que el modelo no incluye

- Usa dos Tierras; en la película son tres.
- Supone que parten quietas y a la distancia de la Luna. No es un dato de la película.
- Ignora la rotación, el Sol y la deformación de los planetas.
- El empujón es instantáneo y perfecto. La energía calculada es la mínima posible.

## Créditos

- Simulación y video: **LoSimulé**
- Mapas de la Tierra del video: NASA, incluidos en [three-globe](https://github.com/vasturiano/three-globe) (MIT)
- Contornos de países: [Natural Earth](https://www.naturalearthdata.com/), vía [world-atlas](https://github.com/topojson/world-atlas)
- Voz sintética: `es_MX-claude-high` de [HirCoir](https://huggingface.co/spaces/HirCoir/Piper-TTS-Spanish) para Piper (Apache 2.0)

Proyecto de fans con fines educativos. No está afiliado a Marvel ni a Disney.

## Licencia

MIT. Puedes usar, cambiar y compartir el código si conservas el aviso de `LICENSE`.
