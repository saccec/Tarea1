def ingresar_calificaciones():
    asignaturas = []
    notas = []
    print("Por favor, ingresar Calificaciones")
    while True:
        while True:
            asignatura = input("\nIngresar el nombre de la asignatura: ").strip()
            if asignatura:
                break
            print("Error: Debe ingresar al menos una asignatura.")
        while True:
            entrada = input(f"Ingrese la nota para: '{asignatura}' [0 - 10]: ").strip()
            try:
                nota = float(entrada)
                if 0.0 <= nota <= 10.0:
                    break
                else:
                    print("Error: Nota fuera de rango [0 - 10].")
            except ValueError:
                print("Error: Nota debe ser un número.")
        asignaturas.append(asignatura)
        notas.append(nota)
        while True:
            continuar = input("¿Desea ingresar otra asignatura? (s/n): ").strip().lower()
            if continuar in ("s", "si", "sí", "n", "no", "S", "Si", "Sí", "N", "No", "SI", "NO"): 
                break
            print("Error: Responda con 's' para sí o 'n' para no.")
        if continuar in ("n", "no", "N", "No", "NO"):
            break
    return asignaturas, notas

def calcular_promedio(notas):
    if not notas:
        return 0.0
    return sum(notas) / len(notas)

def determinar_estado(notas, umbral=5.0):   
    aprobadas = []
    reprobadas = []
    for i, nota in enumerate(notas):
        if nota >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)
    return aprobadas, reprobadas

def encontrar_extremos(notas):   
    if not notas:
        return None, None
    i_max = 0
    i_min = 0
    for i in range(1, len(notas)):
        if notas[i] > notas[i_max]:
            i_max = i
        if notas[i] < notas[i_min]:
            i_min = i
    return i_max, i_min

def main():
    asignaturas, notas = ingresar_calificaciones()
    print("\n" + "=" * 45)
    print(" Resumen De Califiaciones")
    print("=" * 45)  
    if not asignaturas:
        print("No se ingresaron asignaturas.")
    else:
        print("\nListado general:")
        for i in range(len(asignaturas)):
            print(f"  - {asignaturas[i]}: {notas[i]:.2f}")
        promedio = calcular_promedio(notas)
        print(f"\nPromedio general: {promedio:.2f}")
        i_aprobadas, i_reprobadas = determinar_estado(notas, umbral=5.0)
        print(f"\nAsignaturas aprobadas ({len(i_aprobadas)}):")
        if i_aprobadas:
            for i in i_aprobadas:
                print(f"  * {asignaturas[i]} ({notas[i]:.2f})")
        else:
            print("  Ninguna")
        print(f"\nAsignaturas reprobadas ({len(i_reprobadas)}):")
        if i_reprobadas:
            for i in i_reprobadas:
                print(f"  * {asignaturas[i]} ({notas[i]:.2f})")
        else:
            print("  Ninguna")
        i_max, i_min = encontrar_extremos(notas)
        print("\nLímites Rendimiento:")
        print(f"  + Mejor calificación: {asignaturas[i_max]} ({notas[i_max]:.2f})")
        print(f"  - Peor calificación:  {asignaturas[i_min]} ({notas[i_min]:.2f})")
    print("\n" + "=" * 45)
    print("Listo.")

if __name__ == "__main__":
    main()
