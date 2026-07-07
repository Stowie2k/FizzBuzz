print("Welcome to FizzBuzz!")

def fizzbuzz(number):
    result = ""
    
    # Si es divisible por 3, agrega "Fizz"
    if number % 3 == 0:
        result += "Fizz"
        
    # Si es divisible por 7, agrega "Buzz" (se puede combinar con "Fizz")
    if number % 7 == 0:
        result += "Buzz"
        
    # Si no es múltiplo de 3 ni de 7
    if result == "":
        # Si contiene el dígito "3" (ej. 13), es "Almost Fizz"
        if "3" in str(number):
            result = "Almost Fizz"
        else:
            result = str(number) # Si no, se queda con el número
            
    return result

# Solicita al usuario el número límite para el juego
limit = int(input())

# Ejecuta el juego desde 1 hasta el límite incluido
for i in range(1, limit + 1):
    print(fizzbuzz(i))