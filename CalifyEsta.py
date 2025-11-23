
# Programa para capturar calificaciones y obtener estadísticas

# Datos iniciales
estudiantes = int(input("¿Cuántos estudiantes tiene el grupo? "))
materias = int(input("¿Cuántas materias tienen? "))

# Matriz para almacenar calificaciones
calificaciones = []

print("\n--- Captura de calificaciones ---")
for i in range(estudiantes):
    fila = []
    print(f"\nEstudiante {i + 1}:")
    for j in range(materias):
        while True:
            nota = float(input(f"  Calificación de la materia {j + 1}: "))
            if 0 <= nota <= 100:
                fila.append(nota)
                break
            else:
                print("  ❌ La calificación debe estar entre 0 y 100.")
    calificaciones.append(fila)


# Cálculos
# Promedio de cada estudiante
promedio_estudiantes = [sum(fila) / materias for fila in calificaciones]

# Promedio de cada materia
promedio_materias = []
for j in range(materias):
    suma = 0
    for i in range(estudiantes):
        suma += calificaciones[i][j]
    promedio_materias.append(suma / estudiantes)

# Calificación más alta y más baja
maxima = max(max(fila) for fila in calificaciones)
minima = min(min(fila) for fila in calificaciones)


# Resultados

print("\n=== RESULTADOS ===")

print("\nPromedio por estudiante:")
for i, prom in enumerate(promedio_estudiantes, start=1):
    print(f"  Estudiante {i}: {prom:.2f}")

print("\nPromedio por materia:")
for j, prom in enumerate(promedio_materias, start=1):
    print(f"  Materia {j}: {prom:.2f}")

print("\nCalificaciones generales:")
print(f"  Calificación más alta: {maxima}")
print(f"  Calificación más baja: {minima}")

print("\n-----------------------")
