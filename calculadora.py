import math

def area_cuadrado(lado):
    return lado * lado

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    return math.pi * radio * radio

print("=== Calculadora de Figuras ===")
print("Cuadrado (lado=5):", area_cuadrado(5))
print("Rectangulo (4x6):", area_rectangulo(4, 6))
print("Circulo (radio=3):", area_circulo(3))