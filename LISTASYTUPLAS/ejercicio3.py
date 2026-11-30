asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []
for asignatura in asignaturas:
    nota = input(f"Introduce la nota obtenida en {asignatura}: ")
    notas += [nota]
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado {notas[i]}.")