import math

def area_cuadrado(lado):
    return lado * lado

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    return math.pi * radio * radio

def area_triangulo(base, altura):
    return (base * altura) / 2

def area_trapecio(base_mayor, base_menor, altura):
    return ((base_mayor + base_menor) * altura) / 2

print("=== Calculadora de Figuras v2.0 PRO ===")
print("Cuadrado (lado=5):", area_cuadrado(5))
print("Rectangulo (4x6):", area_rectangulo(4, 6))
print("Circulo (radio=3):", area_circulo(3))
print("Triangulo (base=4, altura=6):", area_triangulo(4, 6))
print("Trapecio (8, 4, altura=5):", area_trapecio(8, 4, 5))
print("Desarrollado por jhonnycami443")