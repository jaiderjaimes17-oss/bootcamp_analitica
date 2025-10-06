nota1 = float(input("Ingresa Primera Nota: "))
nota2 = float(input("Ingresa Segunda Nota: "))
nota3 = float(input("Ingresa Tercera Nota: "))

totalnota = nota1+nota2+nota3
prom = totalnota/3

if prom >=3:
    print(f"Aprobo, su promedido es de: {prom:.2f}")
else:
    print(f"No Aprobo, Lo sentimos su promedido es de: {prom:.2f}")