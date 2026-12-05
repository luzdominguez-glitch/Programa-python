"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Solución al Problema 5: Cálculo de horas semanales y clasificación de jornada laboral.
"""

UMBRAL_HORAS_SEMANALES = 40.0


def calcular_total_y_clasificacion(registro_recurso: list) -> tuple[float, str]:
    """
    Recibe una fila con formato [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes].
    Retorna una tupla con (total_horas_semanales, clasificacion_jornada).
    """
    horas_dias = registro_recurso[1:]
    total_horas = 0.0

    for hora in horas_dias:
        total_horas += float(hora)

    if total_horas > UMBRAL_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def generar_reporte_jornadas(matriz_horas: list) -> None:
    """
    Procesa la matriz de recursos y muestra el reporte de horas y clasificación.
    """
    print("=" * 65)
    print(f"{'RECURSO':<22} | {'HORAS SEM.':<12} | {'CLASIFICACIÓN'}")
    print("=" * 65)

    for recurso in matriz_horas:
        nombre = recurso[0]
        total_horas, clasificacion = calcular_total_y_clasificacion(recurso)
        print(f"{nombre:<22} | {total_horas:<12.1f} | {clasificacion}")

    print("=" * 65)


def main() -> None:
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    horas_equipo = [
        ["Ana Gómez", 8, 8, 8, 8, 8],
        ["Carlos Ruiz", 9, 8.5, 9, 8, 8],
        ["Laura Mendoza", 7, 8, 7.5, 8, 6],
        ["Diego Torres", 8, 9, 8, 8.5, 8],
    ]

    generar_reporte_jornadas(horas_equipo)


if __name__ == "__main__":
    main()
