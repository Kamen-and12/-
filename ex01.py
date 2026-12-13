#площадь треугольника
def triangle(x1, y1, x2, y2, x3, y3):
    return 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
x1, y1 = map(float, input("Координаты первой точки = ").split())
x2, y2 = map(float, input("Координаты второй точки = ").split())
x3, y3 = map(float, input("Координаты третьей точки = ").split())
S = triangle(x1, y1, x2, y2, x3, y3)
print(f"Площадь = {S}")