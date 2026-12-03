asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]

for subject in asignaturas[:]:
    nota = float(input(f"¿Qué nota has sacado en {subject}? "))
    if nota >= 5:
        asignaturas.remove(subject)

print("Tienes que repetir:", asignaturas)