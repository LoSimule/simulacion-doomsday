"""
Simulación: ¿funcionarían los cañones de Avengers: Doomsday?

Cómo correrla:  python simulacion_doomsday.py
Dependencias:   ninguna (solo Python 3)

Modelo: dos Tierras iguales que parten quietas, separadas por la distancia
Tierra-Luna. Solo actúa la gravedad. Los cañones dan un empujón instantáneo.
"""
import math

# ---------- Constantes físicas ----------
G = 6.674e-11            # constante de gravitación universal
MASA = 5.972e24          # masa de la Tierra, en kg
RADIO = 6.371e6          # radio de la Tierra, en metros
DISTANCIA_LUNA = 3.844e8 # distancia Tierra-Luna, en metros

# ---------- Lo que puedes cambiar ----------
HORAS_ANTES = 36         # cuántas horas antes del choque disparan
POTENCIAS = [0.5, 0.8, 0.9, 1.02]  # fracción de la velocidad necesaria


def aceleracion(distancia):
    """Qué tan rápido se acercan. Lleva un 2 porque las dos Tierras se jalan."""
    return -2 * G * MASA / distancia**2


def avanzar(distancia, velocidad, dt):
    """Avanza la simulación un paso de dt segundos (método leapfrog).

    Media velocidad, posición completa, media velocidad: este orden evita
    que la simulación gane o pierda energía por errores de redondeo.
    """
    velocidad += aceleracion(distancia) * dt / 2
    distancia += velocidad * dt
    velocidad += aceleracion(distancia) * dt / 2
    return distancia, velocidad


def simular_caida():
    """Sin cañones: guarda cada segundo hasta que las superficies se tocan."""
    distancia, velocidad, historial = DISTANCIA_LUNA, 0.0, []
    while distancia > 2 * RADIO:      # los centros quedan a 2 radios al tocarse
        distancia, velocidad = avanzar(distancia, velocidad, 1)
        historial.append((distancia, velocidad))
    return historial


def simular_disparo(distancia, velocidad, dias_max=120):
    """Después del disparo: regresa los días hasta el choque, o None."""
    dt = 5
    for paso in range(int(dias_max * 86400 / dt)):
        distancia, velocidad = avanzar(distancia, velocidad, dt)
        if distancia <= 2 * RADIO:
            return paso * dt / 86400
    return None


# ---------- 1. Sin cañones ----------
historial = simular_caida()
print("SIN CAÑONES")
print(f"  Chocan en {len(historial) / 3600:.1f} horas")
print(f"  Velocidad de choque: {-historial[-1][1] / 1000:.1f} km/s")

# ---------- 2. El momento del disparo ----------
# Revisión: no se puede disparar antes de que empiece la simulación.
if HORAS_ANTES * 3600 >= len(historial):
    raise SystemExit("Chocan antes de ese momento: baja HORAS_ANTES o sube DISTANCIA_LUNA.")

distancia, velocidad = historial[len(historial) - HORAS_ANTES * 3600 - 1]

# Para no volver a juntarse hay que cancelar la caída Y alcanzar la
# velocidad de escape. Cada Tierra aporta la mitad del cambio.
escape = math.sqrt(4 * G * MASA / distancia)
cambio_total = -velocidad + escape
empujon = cambio_total / 2

energia = 0.5 * MASA * empujon**2               # energía cinética por Tierra
destruir = 0.6 * G * MASA**2 / RADIO            # energía que mantiene unida a la Tierra
oceanos = 1.4e21 * (4186 * 85 + 2.26e6)         # calentar a 100 °C y evaporar
humanidad = 6e20                                # consumo mundial anual, en joules

print(f"\nFALTAN {HORAS_ANTES} HORAS")
print(f"  Distancia: {distancia / 1000:,.0f} km")
print(f"  Marea: {MASA / 7.342e22 * (DISTANCIA_LUNA / distancia)**3:.0f} veces la de la Luna")
print(f"  Empujón por planeta: {empujon * 3.6:,.0f} km/h")
print(f"  Energía por planeta: {energia:.1e} J")
print(f"  Años de consumo humano (ambos): {2 * energia / humanidad:.1e}")
print(f"  Destruir la Tierra cuesta {destruir / energia:.0f} veces más")
print(f"  Evaporar los océanos: {oceanos / energia * 100:.3f} % del empujón")

# ---------- 3. Probar distintas potencias ----------
print("\nRESULTADO SEGÚN LA POTENCIA")
for p in POTENCIAS:
    dias = simular_disparo(distancia, velocidad + cambio_total * p)
    texto = f"chocan {dias:.1f} días después" if dias else "no chocan en 120 días"
    print(f"  {p * 100:.0f} % de la velocidad: {texto}")
