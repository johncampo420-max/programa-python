# ============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por un equipo durante la semana
# Estudiante: John Fredy Campo Dagua
# ============================================================

# Constante: límite de horas para una jornada estándar
LIMITE_HORAS = 40

# Matriz con 4 recursos.
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Ana Gómez",     8, 8, 8, 8, 8],    # 40 horas
    ["Carlos Ruiz",   9, 10, 8, 9, 10],  # 46 horas
    ["María López",   7, 8, 6, 8, 7],    # 36 horas
    ["Jorge Díaz",    10, 9, 9, 8, 8],   # 44 horas
]


def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de un recurso."""
    total = 0
    # Se recorre desde la posición 1 porque la posición 0 es el nombre
    for dia in range(1, len(fila)):
        total = total + fila[dia]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales."""
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 58)
    print("     INFORME SEMANAL DE HORAS TRABAJADAS POR RECURSO")
    print("=" * 58)
    print(f"{'Nombre':<18}{'Total horas':>12}   {'Clasificación':<20}")
    print("-" * 58)

    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<18}{total:>12}   {clasificacion:<20}")

    print("=" * 58)


# Programa principal
mostrar_informe(horas_equipo)
