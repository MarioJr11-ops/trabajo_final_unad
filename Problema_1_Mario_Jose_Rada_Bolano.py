"""Fase 5, problema 1: clasificación del compromiso de sesiones."""

# Cada fila contiene [ID del cliente, duración en segundos, número de clics].
SESIONES = [
    [101, 220, 12],
    [102, 45, 7],
    [103, 120, 5],
    [104, 181, 9],
    [105, 60, 3],
    [106, 200, 2],
    [107, 180, 8],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve Alto, Bajo o Medio según los límites."""
    if duracion < 60 or clics < 3:
        return "Bajo"
    if duracion > 180 and clics > 8:
        return "Alto"
    return "Medio"


def mostrar_informe(sesiones):
    print("INFORME DE COMPROMISO DE SESIONES")
    print("ID del cliente | Compromiso")
    for sesion in sesiones:
        cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{cliente:<14} | {nivel}")


if __name__ == "__main__":
    mostrar_informe(SESIONES)
