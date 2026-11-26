"""
Universidad Nacional Abierta y a Distancia - UNAD
Escuela de Ciencias Básicas, Tecnología e Ingeniería - ECBTI
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación (Código: 213022)
Modalidad: Individual
Actividad: Fase 5 - Evaluación Final POA
Estudiante: Lady Yadira Cuadros Villa
Problema seleccionado: Problema 1 - Evaluación del nivel de compromiso de sesiones
"""


def cargar_sesiones() -> list:
    """
    Crea y retorna la matriz de sesiones de clientes (mínimo 5 sesiones).
    Formato por fila: [ID del Cliente, Duración de la sesión (s), Número de clics]
    """
    matriz_sesiones = [
        ["CLI-101", 240, 12],
        ["CLI-102", 45, 6],
        ["CLI-103", 120, 5],
        ["CLI-104", 190, 2],
        ["CLI-105", 180, 8],
        ["CLI-106", 310, 15],
    ]
    return matriz_sesiones


def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """
    Calcula la clasificación de compromiso de una sesión según duración y clics:
    - 'Alto': Duración > 180 segundos y Clics > 8
    - 'Bajo': Duración < 60 segundos o Clics < 3
    - 'Medio': En cualquier otro caso
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones: list) -> None:
    """
    Recorre la matriz e imprime el ID del cliente
    y su clasificación final de compromiso.
    """
    print("=" * 62)
    print("   INFORME DE COMPROMISO DE SESIONES - PLATAFORMA DIGITAL   ")
    print("=" * 62)
    print(f"{'ID Cliente':<15} {'Duración (s)':<15} {'Clics':<10} {'Clasificación':<15}")
    print("-" * 62)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {duracion:<15} {clics:<10} {clasificacion:<15}")

    print("=" * 62)


def main() -> None:
    """
    Función principal que ejecuta la solución estructurada.
    """
    sesiones = cargar_sesiones()
    generar_informe_compromiso(sesiones)


if __name__ == "__main__":
    main()
    
