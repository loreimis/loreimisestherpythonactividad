nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))


if any(n < 0 or n > 5 for n in [nota1, nota2, nota3]):
    print("Error: Las notas deben estar entre 0.0 y 5.0")
else:
    nf = (nota1 * 0.30) + (nota2 * 0.30) + (nota3 * 0.40)
    print(f"Nota final: {nf:.2f} - ", end="")

    if 1.0 <= nf <= 1.9:
        print("Deficiente")
    elif 2.0 <= nf <= 2.9:
        print("Insuficiente")
    elif 3.0 <= nf <= 3.9:
        print("Aceptable")
    elif 4.0 <= nf <= 5.0:
        print("Destacado")
    else:
        print("Sin clasificación")
