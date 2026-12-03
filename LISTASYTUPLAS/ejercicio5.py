numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(1, 11):
    if i < 10:
        print(numbers[-i], end=", ")
    else:
        print(numbers[-i])