"""
Estudiante: OLMER JESÚS ACEROS VARGAS
Grupo: 213022A_2204
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación
Problema: Anexo 4 - Problema 5
Código fuente: autoría propia

Calcula las horas semanales de cuatro recursos y clasifica su jornada.
"""

# Matriz: [Nombre, lunes, martes, miércoles, jueves, viernes]
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 8, 8, 9, 8],
    ["María", 7, 8, 7, 8, 8],
    ["Andrés", 10, 9, 8, 9, 8]
]


def calcular_total_horas(registro):
    """Suma las horas de lunes a viernes para un recurso."""
    total = 0
    for dia in range(1, len(registro)):
        total += registro[dia]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el umbral de 40 horas semanales."""
    if total_horas > 40:
        return "Sobretiempo"
    return "Horario estándar"


def generar_reporte(matriz_recursos):
    """Presenta el total semanal y la clasificación de cada recurso."""
    print("=" * 62)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 62)
    print(f'{"Recurso":<18} {"Total de horas":<18} Clasificación')
    print("-" * 62)
    for registro in matriz_recursos:
        nombre = registro[0]
        total = calcular_total_horas(registro)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<18} {total:<18} {clasificacion}")
    print("=" * 62)


generar_reporte(recursos)
