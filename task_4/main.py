import math

x = float(input("Введите x: "))
y = float(input("Введите y: "))
z = float(input("Введите z (от -1 до 1): "))

if -1 <= z <= 1:
    part1 = math.pow(x + math.pow(x, y + 2), 1/3)
    part2 = math.pow(math.asin(z), 2) - abs(x - y)
    beta = math.sqrt(10 * part1 * part2)
    print(f"Значение β: {beta}")
else:
    print("Ошибка: z должен быть в диапазоне от -1 до 1 для arcsin.")
