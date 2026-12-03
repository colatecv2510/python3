abecedario = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

for i in range(len(abecedario) - 1, -1, -1):
    posicion = i + 1
    if posicion % 3 == 0:
        del abecedario[i]

print(abecedario)