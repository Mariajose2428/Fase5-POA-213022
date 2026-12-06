# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Curso: Fundamentos de Programación (213022)
Grupo: 213022B
Estudiante: Mariajose Bermudez Bejarano
Tutor: Pablo Francisco Hernandez
Actividad: Fase 5 - Evaluación Final POA (Problema 4: Videoteca Digital)
"""


def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta la cantidad de títulos en la matriz del catálogo que cumplen
    simultáneamente con una calificación mayor o igual al umbral definido
    y un año de lanzamiento mayor o igual al año límite establecido.
    """
    contador = 0
    titulos_seleccionados = []

    for fila in catalogo:
        anio_lanzamiento = fila[1]
        calificacion = fila[2]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1
            titulos_seleccionados.append(fila)

    return contador, titulos_seleccionados


def mostrar_catalogo(catalogo):
    """Muestra en consola todos los títulos registrados en la matriz."""
    print("=" * 72)
    print("CATÁLOGO ACTUAL DE LA VIDEOTECA DIGITAL")
    print("=" * 72)
    print(f"{'Título':<36} {'Año':<8} {'Calif.':<10} {'Género':<18}")
    print("-" * 72)
    for fila in catalogo:
        print(f"{fila[0]:<36} {fila[1]:<8} {fila[2]:<10.1f} {fila[3]:<18}")
    print("=" * 72)


def solicitar_float(mensaje, minimo, maximo):
    """Valida que el usuario ingrese un número decimal dentro de un rango."""
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: Ingrese un valor entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: Debe ingresar un valor numérico válido.")


def solicitar_entero(mensaje, minimo, maximo):
    """Valida que el usuario ingrese un número entero dentro de un rango."""
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: Ingrese un año entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")


def main():
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.9, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["La Sociedad de la Nieve", 2023, 7.9, "Drama"],
        ["Intensa-Mente 2", 2024, 7.8, "Animación"],
        ["Matrix", 1999, 8.7, "Ciencia Ficción"]
    ]

    mostrar_catalogo(catalogo_videoteca)

    print("\n--- CONFIGURACIÓN DE CRITERIOS DE BÚSQUEDA ---")
    umbral_calificacion = solicitar_float(
        "Ingrese el umbral mínimo de calificación (1.0 a 10.0): ", 1.0, 10.0
    )
    anio_limite = solicitar_entero(
        "Ingrese el año límite mínimo de lanzamiento (ej. 2020): ", 1900, 2026
    )

    total_cumplen, lista_cumplen = contar_titulos_destacados(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    print("\n" + "=" * 72)
    print("RESULTADO DE LA EVALUACIÓN DEL CATÁLOGO")
    print("=" * 72)
    print(f"Criterios aplicados: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Número total de títulos que cumplen ambos criterios: {total_cumplen}")

    if total_cumplen > 0:
        print("\nDetalle de títulos que cumplen:")
        for item in lista_cumplen:
            print(f" - {item[0]} ({item[1]}) | Calificación: {item[2]} | Género: {item[3]}")
    print("=" * 72)


if __name__ == "__main__":
    main()