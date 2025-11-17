"""
Taller: Paradigma de programación funcional
Unidad 2 - Actividad 2
"""

# ========== EJERCICIO 1 ==========
# Calcular factorial de un número
def factorial(n):
    """Calcula el factorial de un número n"""
    if n == 0 or n == 1:
        return 1
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def ejercicio1():
    """Pide un número y calcula su factorial"""
    print("\n=== EJERCICIO 1: Factorial ===")
    n = int(input("Ingrese un número para calcular su factorial: "))
    resultado = factorial(n)
    print(f"El factorial de {n} es: {resultado}")


# ========== EJERCICIO 2 ==========
# Calcular área de un rectángulo
def calcular_area_rectangulo(ancho, alto):
    """Calcula el área de un rectángulo"""
    return ancho * alto


def ejercicio2():
    """Pide dimensiones y calcula área del rectángulo"""
    print("\n=== EJERCICIO 2: Área de Rectángulo ===")
    ancho = float(input("Ingrese la anchura del rectángulo: "))
    alto = float(input("Ingrese la altura del rectángulo: "))
    area = calcular_area_rectangulo(ancho, alto)
    print(f"El área del rectángulo es: {area}")


# ========== EJERCICIO 3 ==========
# Función lambda con filter para números positivos
def ejercicio3():
    """Usa lambda y filter para obtener números positivos"""
    print("\n=== EJERCICIO 3: Números Positivos ===")
    print("Ingrese números (ingrese 'fin' para terminar):")
    
    numeros = []
    while True:
        entrada = input("Ingrese un número: ").strip()
        if entrada.lower() == 'fin':
            break
        try:
            numero = float(entrada)
            numeros.append(numero)
        except ValueError:
            print("Por favor ingrese un número válido o 'fin' para terminar.")
    
    if numeros:
        print(f"\nLista ingresada: {numeros}")
        
        # Lambda que verifica si un número es positivo
        es_positivo = lambda x: x > 0
        
        # Filtrar números positivos
        positivos = list(filter(es_positivo, numeros))
        print(f"Números positivos: {positivos}")
    else:
        print("No se ingresaron números.")


# ========== EJERCICIO 4 ==========
# Generador de números pares
def pares(n, m):
    """
    Generador que retorna todos los números pares entre n y m.
    Precondiciones: n > 0, m > 0, n < m
    """
    # Validar condiciones
    if not (n > 0 and m > 0 and n < m):
        raise Exception("No es posible continuar con la operación")
    
    # Generar números pares
    for numero in range(n, m + 1):
        if numero % 2 == 0:
            yield numero


def ejercicio4():
    """Solicita valores y demuestra el uso del generador de números pares"""
    print("\n=== EJERCICIO 4: Generador de Pares ===")
    try:
        n = int(input("Ingrese el valor de n (debe ser > 0): "))
        m = int(input("Ingrese el valor de m (debe ser > n): "))
        
        print(f"\nNúmeros pares entre {n} y {m}:")
        for par in pares(n, m):
            print(par, end=" ")
        print()
    except Exception as e:
        print(f"Error: {e}")


# ========== EJERCICIO 5 ==========
# Decorador para imprimir resultado de operación
def imprimir_resultado(func):
    """Decorador que imprime el resultado de una función"""
    def wrapper(*args, **kwargs):
        resultado = func(*args, **kwargs)
        print(f"El resultado de la operación es: {resultado}")
        return resultado
    return wrapper


@imprimir_resultado
def suma(a, b):
    """Suma dos números"""
    return a + b


@imprimir_resultado
def multiplicacion(a, b):
    """Multiplica dos números"""
    return a * b


def ejercicio5():
    """Demuestra el uso del decorador"""
    print("\n=== EJERCICIO 5: Decorador ===")
    suma(5, 3)
    multiplicacion(4, 7)


# ========== EJERCICIO 6 ==========
# Función recursiva para sumar de 1 a n
def suma_recursiva(n):
    """Calcula la suma de números de 1 a n de forma recursiva"""
    if n == 1:
        return 1
    return n + suma_recursiva(n - 1)


def ejercicio6():
    """Demuestra la función recursiva"""
    print("\n=== EJERCICIO 6: Suma Recursiva ===")
    n = int(input("Ingrese un número n para sumar de 1 a n: "))
    resultado = suma_recursiva(n)
    print(f"La suma de 1 a {n} es: {resultado}")


# ========== EJERCICIO 7 ==========
# Generador de identificadores para socios de un club
def validar_dni(dni):
    """Valida que el DNI tenga 7 u 8 dígitos"""
    return dni.isdigit() and (len(dni) == 7 or len(dni) == 8)


def generar_identificador(nombre_completo, dni):
    """
    Genera un identificador único para un socio.
    Formato: primer_nombre + cantidad_letras_apellido + primeros_3_digitos_dni
    """
    partes = nombre_completo.strip().split()
    primer_nombre = partes[0]
    apellido = partes[-1]
    
    identificador = f"{primer_nombre}{len(apellido)}{dni[:3]}"
    return identificador


def ejercicio7():
    """Solicita datos de socios y genera identificadores"""
    print("\n=== EJERCICIO 7: Identificadores de Socios ===")
    print("Ingrese los datos de los socios (nombre vacío para terminar)")
    
    while True:
        nombre = input("\nNombre completo: ").strip()
        
        # Condición de salida
        if nombre == "":
            print("Finalizando registro de socios.")
            break
        
        # Validar DNI
        while True:
            dni = input("Número de DNI: ").strip()
            if validar_dni(dni):
                break
            else:
                print("DNI inválido. Debe tener 7 u 8 dígitos. Intente nuevamente.")
        
        # Generar y mostrar identificador
        identificador = generar_identificador(nombre, dni)
        print(f"Identificador generado: {identificador}")


# ========== EJERCICIO 8 ==========
# Validar dirección de email
def es_email_valido(email):
    """Verifica si un email es válido (contiene @)"""
    return "@" in email


def ejercicio8():
    """Solicita email y valida si es correcto"""
    print("\n=== EJERCICIO 8: Validación de Email ===")
    email = input("Ingrese su dirección de email: ").strip()
    
    if es_email_valido(email):
        print("La dirección de email es válida.")
    else:
        print("La dirección de email NO es válida.")


# ========== EJERCICIO 9 ==========
# Análisis de código con conjuntos (sets)
def ejercicio9():
    """Responde preguntas sobre el código dado"""
    print("\n=== EJERCICIO 9: Análisis de Código ===")
    
    def agregar_elemento(set1, elemento):
        set1.add(elemento)
    
    def eliminar_elemento(set1, elemento):
        set1.discard(elemento)
    
    conjunto = {1, 2, 3}
    agregar_elemento(conjunto, 4)
    eliminar_elemento(conjunto, 2)
    resultado = conjunto
    
    print(f"Resultado: {resultado}")
    print("\nRespuestas:")
    print("1. ¿Qué retorna el bloque de código?")
    print("   R: No retorna nada explícitamente, pero la variable 'resultado' contiene {1, 3, 4}")
    print("\n2. ¿Cuántas funciones se declararon?")
    print("   R: Se declararon 2 funciones: agregar_elemento y eliminar_elemento")
    print("\n3. ¿Qué imprime en consola?")
    print("   R: No imprime nada en consola, solo guarda el resultado en la variable.")


# ========== EJERCICIO 10 ==========
# Análisis de map() con lambda
def ejercicio10():
    """Demuestra y explica el uso de map() con lambda"""
    print("\n=== EJERCICIO 10: Map con Lambda ===")
    
    # Datos a usar
    lista1 = [1, 2, 3]
    lista2 = [4, 5, 6]
    lista3 = [7, 8, 9]
    
    # Operación con map() y lambda
    resultado = map(lambda x, y, z: x + y + z, lista1, lista2, lista3)
    
    print(f"Lista 1: {lista1}")
    print(f"Lista 2: {lista2}")
    print(f"Lista 3: {lista3}")
    print(f"\nResultado: {list(resultado)}")
    
    print("\nExplicación paso a paso:")
    print("1. La función lambda recibe 3 parámetros: x, y, z")
    print("2. La función map() toma elementos de las 3 listas en paralelo:")
    print("   - Iteración 1: lambda(1, 4, 7) = 1 + 4 + 7 = 12")
    print("   - Iteración 2: lambda(2, 5, 8) = 2 + 5 + 8 = 15")
    print("   - Iteración 3: lambda(3, 6, 9) = 3 + 6 + 9 = 18")
    print("3. El resultado es [12, 15, 18]")


# ========== MENÚ PRINCIPAL ==========
def menu_principal():
    """Menú para ejecutar cada ejercicio"""
    opciones = {
        "1": ("Factorial", ejercicio1),
        "2": ("Área de rectángulo", ejercicio2),
        "3": ("Números positivos (lambda + filter)", ejercicio3),
        "4": ("Generador de números pares", ejercicio4),
        "5": ("Decorador", ejercicio5),
        "6": ("Suma recursiva", ejercicio6),
        "7": ("Identificadores de socios", ejercicio7),
        "8": ("Validación de email", ejercicio8),
        "9": ("Análisis de código con sets", ejercicio9),
        "10": ("Map con lambda", ejercicio10),
        "11": ("Ejecutar todos los ejercicios", None),
        "0": ("Salir", None)
    }
    
    while True:
        print("\n" + "="*50)
        print("TALLER: PARADIGMA DE PROGRAMACIÓN FUNCIONAL")
        print("="*50)
        for key, (desc, _) in opciones.items():
            print(f"{key}. {desc}")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "0":
            print("¡Hasta luego!")
            break
        elif opcion == "11":
            ejecutar_todos()
        elif opcion in opciones and opciones[opcion][1] is not None:
            try:
                opciones[opcion][1]()
            except Exception as e:
                print(f"Error al ejecutar el ejercicio: {e}")
        else:
            print("Opción inválida. Intente nuevamente.")


def ejecutar_todos():
    """Ejecuta todos los ejercicios de demostración"""
    print("\n" + "="*50)
    print("EJECUTANDO TODOS LOS EJERCICIOS")
    print("="*50)
    
    # Ejercicio 1
    print("\n=== EJERCICIO 1: Factorial ===")
    print(f"Factorial de 5: {factorial(5)}")
    print(f"Factorial de 0: {factorial(0)}")
    print(f"Factorial de 10: {factorial(10)}")
    
    # Ejercicio 3
    ejercicio3()
    
    # Ejercicio 4
    ejercicio4()
    
    # Ejercicio 5
    ejercicio5()
    
    # Ejercicio 6
    ejercicio6()
    
    # Ejercicio 9
    ejercicio9()
    
    # Ejercicio 10
    ejercicio10()
    
    print("\n" + "="*50)
    print("Los ejercicios 2, 7 y 8 requieren entrada del usuario.")
    print("Puede ejecutarlos individualmente desde el menú.")
    print("="*50)


if __name__ == "__main__":
    menu_principal()
