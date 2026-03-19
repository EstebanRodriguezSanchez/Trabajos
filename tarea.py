def suma_digitos(n):
    if n < 10:
        return n
    return (n % 10) + suma_digitos(n // 10)

try:
    n = int(input("Ingresa un número entero positivo: "))

    if n <= 0:
        print("Error: debes ingresar un número entero positivo mayor que 0.")
    else:
        resultado = suma_digitos(n)
        print("La suma de los dígitos es:", resultado)

except ValueError:
    print("Error: debes ingresar un número válido.")