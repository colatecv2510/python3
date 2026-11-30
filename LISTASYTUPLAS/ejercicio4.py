premiado = []
for i in range(6):
    premiado.append(int(input(f"Introduce el número ganador {i + 1}: ")))
premiado.sort()
print(f"Los números ganadores son {premiado}")