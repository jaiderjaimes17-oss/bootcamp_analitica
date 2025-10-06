
def forandwhile():
    print("Usando ForAndWhile.... ")
    prom = 0    
    qNotas = int(input("Cuantas Notas desea calcular? "))
    for i in range(qNotas):
        n1 = int (input(f"Ingrese nota {i+1}: "))
        while n1> 5 or n1 < 0:
            n1 = int (input(f"Ingrese nota {i+1}: "))
        prom = prom=n1
    prom = prom / qNotas
    if prom>= 3:
        print(f"Aprobado su promedio es: {prom:.2f}")
    else:
        print(f"Reprobado su promedio es {prom:.2f}")

def forsencillo():

    prom = 0
    qNotas = int(input("Cuantas Notas desea calcular? "))
    for i in range(qNotas):
        n1 = int (input(f"Ingrese nota {i+1}: "))
        prom = prom=n1
    prom = prom / qNotas
    if prom>= 3:
        print(f"Aprobado su promedio es: {prom:.2f}")
    else:
        print(f"Reprobado su promedio es {prom:.2f}")

def usandotry():
    prom = 0
    qNotas = int(input("Cuantas Notas desea calcular? "))
    for i in range(qNotas):                
        try:
            n1 = int (input(f"Ingrese nota {i+1}: "))
            prom = prom=n1
        except:
            print("Los Valores ingresados No son Numericos")        
    prom = prom / qNotas
    if prom>= 3:
        print(f"Aprobado su promedio es: {prom:.2f}")
    else:
        print(f"Reprobado su promedio es {prom:.2f}")

forandwhile()
