NOMBRE_ESTUDIANTE = "Juan Pablo Mora Diaz"
CURSO = "Estructura de Datos"


#Dicionario de servicios con su respectivo precio
servicios = {
    1: ("Corte y cepillado", 60000), #tupla con el nombre del servicio y su precio
    2: ("Corte, cepillado y uñas", 90000),
    3: ("Uñas en acrílico y cejas", 100000),
    4: ("Uñas en acrílico, maquillaje y cejas", 140000)
}

def validar_contrasena():
    clave = input("Ingrese la contraseña: ")
    return clave == "1793"

def obtener_descuento(estrato):
    if estrato in [1, 2]:
        return 0.15
    elif estrato in [3, 4]:
        return 0.10
    else:
        return 0.05

print("====================================")
print("SIMULADOR SPA ROBLES")
print("====================================")
print(f"Estudiante: {NOMBRE_ESTUDIANTE}")
print(f"Curso: {CURSO}")
print("====================================\n")

if not validar_contrasena():
    print("Contraseña incorrecta. Acceso denegado.")
    exit()

print("Acceso permitido\n")

cedula = input("Ingrese su cédula: ")
nombre = input("Ingrese su nombre completo: ")

while True:
    try:
        estrato = int(input("Ingrese su estrato socioeconómico (1-6): "))
        if estrato >= 1:
            break
        else:
            print("Ingrese un estrato válido.")
    except:
        print("Entrada inválida.")

print("\nSeleccione un servicio:")
for key, value in servicios.items():
    print(f"{key}. {value[0]} - ${value[1]:,}")

while True:
    try:
        opcion = int(input("Ingrese el número del servicio: "))
        if opcion in servicios:
            servicio_nombre, precio = servicios[opcion]
            break
        else:
            print("Opción inválida.")
    except:
        print("Entrada inválida.")

descuento = obtener_descuento(estrato)
valor_descuento = precio * descuento
total_pagar = precio - valor_descuento

print("\n====================================")
print("RESULTADO FINAL")
print("====================================")
print(f"Cédula: {cedula}")
print(f"Nombre: {nombre}")
print(f"Estrato: {estrato}")
print(f"Servicio: {servicio_nombre}")
print(f"Valor servicio: ${precio:,.0f}")
print(f"Descuento aplicado: ${valor_descuento:,.0f}")
print(f"TOTAL A PAGAR: ${total_pagar:,.0f}")
print("====================================")





# ==============================
# SIMULADOR SPA ROBLES
# ==============================
# El programa hará:

# Mostrar encabezado (seguridad inicial)
# Solicitar contraseña
# Validar acceso
# Capturar datos del usuario
# Mostrar menú de servicios
# Calcular descuento según estrato
# Mostrar resultados finales



