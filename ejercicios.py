#ejercicio #1 ---------

nota1 = int(input("Escriba la nota #1: "))
nota2 = int(input("Escriba la nota #2: "))
nota3 = int(input("Escriba la nota #3: "))
nota4 = int(input("Escriba la nota #4: "))
suma = nota1 + nota2 + nota3 + nota4

promedio = suma / 4

print("El promedio del estudiante es: ", promedio)

#ejercicio #2 ---------

altura = int(input("Escribe la altura:"))
base = int(input("Escribe la base:"))
area = base * altura

print(" El area obtenida es : " , area)

#ejercicio #3 ---------

# Entradas
B = float(input("Ingrese la base (B): "))
A = float(input("Ingrese la altura total (A): "))
C = float(input("Ingrese la altura del rectángulo (C): "))

# Cálculos
AT = (B * (A - C)) / 2  
AR = B * C               
area = AT + AR           

# Se imprimen resultados 
print("Área del triángulo:", AT)
print("Área del rectángulo:", AR)
print("Área total de la figura:", area)


# ejercicio #4 ---------

import math

H = float(input("Ingrese la hipotenusa (H): "))
R = float(input("Ingrese el radio (R): "))

# cateto faltante
cateto_faltante = math.sqrt(H**2 - R**2)

# area de triángulo
area_triangulo = (R * cateto_faltante) / 2

# dos triángulos
area_triangulos = 2 * area_triangulo

# are de semicircunferencia
area_semicirculo = (math.pi * R**2) / 2

# Área total
area_total = area_triangulos + area_semicirculo

# Se imprimen las respuestas 
print(f"Cateto faltante: {cateto_faltante:.2f}")
print(f"Área total de los triángulos: {area_triangulos:.2f}")
print(f"Área de la parte semicircular: {area_semicirculo:.2f}")
print(f"Área total de la figura: {area_total:.2f}")



#ejercicio #5 ---------

litros = float(input("Ingrese la cantidad de litros producidos: "))
precio_galon = float(input("Ingrese el precio por galón: "))

# Cálculos
galones = litros / 3.785
total = galones * precio_galon

# se imprimen resultados 
print(f"\nCantidad en galones: {galones:.2f}")
print(f"Total a recibir: ${total:.2f}")

#ejercicio #6 ---------

precio = float(input("Ingrese el precio del traje: "))

if precio > 2500:
    descuento = precio * 0.15
else:
    descuento = precio * 0.08

precio_final = precio - descuento

# se imprimen respuestas 
print(f"\nDescuento aplicado: ${descuento:.2f}")
print(f"Precio final a pagar: ${precio_final:.2f}")


#ejercicio #7 ---------

personas = int(input("Ingrese el número de personas: "))

if personas <= 200:
    costo_por_persona = 95
elif personas <= 300:
    costo_por_persona = 85
else:
    costo_por_persona = 75

# Calcular presupuesto total
presupuesto = personas * costo_por_persona

# se imprimen resultados
print(f"\nCosto por persona: ${costo_por_persona:.2f}")
print(f"Presupuesto total: ${presupuesto:.2f}")