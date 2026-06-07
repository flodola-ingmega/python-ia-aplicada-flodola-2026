# Registramos los datos de una participante del curso
nombre   = "Laura Méndez"     # texto: str
edad     = 34                 # número entero: int
puntaje  = 87.5               # número decimal: float
aprobada = True               # verdadero / falso: bool

print("✓ Datos registrados.")
     

# type() nos dice exactamente qué tipo contiene cada variable
tipo_nombre   = type(nombre)
tipo_edad     = type(edad)
tipo_puntaje  = type(puntaje)
tipo_aprobada = type(aprobada)

print(f"nombre    → {tipo_nombre}")
print(f"edad      → {tipo_edad}")
print(f"puntaje   → {tipo_puntaje}")
print(f"aprobada  → {tipo_aprobada}")
     

# Los formularios web siempre devuelven texto, aunque el campo sea numérico
# Esto es un caso muy frecuente en sistemas reales
edad_como_texto = "34"

# Convertimos el texto a entero para poder operar matemáticamente
edad_como_numero = int(edad_como_texto)

# Ahora sí podemos calcular
edad_en_diez_anios = edad_como_numero + 10

print(f"Tipo original  : {type(edad_como_texto)}")
print(f"Tipo convertido: {type(edad_como_numero)}")
print(f"En diez años   : {edad_en_diez_anios}")

# ─── Espacio de práctica ──────────────────────────────────────────────────────
#
# Creá variables para representar a una persona real o ficticia:
#   - nombre completo      (str)
#   - ciudad de origen     (str)
#   - años de experiencia  (int)
#   - salario mensual      (float)
#   - ¿trabaja actualmente? (bool)
#
# Luego imprimí cada variable junto con su tipo usando type().
# Podés pedirle a un LLM que genere los datos si querés.
#
# ─────────────────────────────────────────────────────────────────────────────    
nombre_completo = "Juan Ferrara"
ciudad_origen = "Lincoln"
anos_experiencia = 10
salario_mensual = 1500.50
trabaja_actualmente = True

print(f"nombre_completo → {type(nombre_completo)}")
print(f"ciudad_origen → {type(ciudad_origen)}")
print(f"anos_xperiencia → {type(anos_experiencia)}")
print(f"salario_mensual → {type(salario_mensual)}")
print(f"trabaja_actualmente → {type(trabaja_actualmente)}")

# Decidimos si Laura puede avanzar al siguiente módulo
puntaje_minimo = 70

if puntaje >= puntaje_minimo:
    print("✓ Puntaje suficiente. La participante avanza al siguiente módulo.")
else:
    print("✗ Puntaje insuficiente. Se recomienda refuerzo antes de avanzar.")
     

# Con elif podemos manejar más de dos casos posibles
if puntaje >= 90:
    categoria = "Excelente"
elif puntaje >= 70:
    categoria = "Aprobada/o"
elif puntaje >= 50:
    categoria = "En proceso"
else:
    categoria = "Requiere refuerzo"

print(f"Participante : {nombre}")
print(f"Puntaje      : {puntaje}")
print(f"Categoría    : {categoria}")

# ─── Espacio de práctica ──────────────────────────────────────────────────────
#
# Usá la variable edad que definiste en la práctica anterior.
# Escribí un condicional que clasifique a la persona según su rango etario:
#   - Menor de 18       → "Joven"
#   - Entre 18 y 35     → "Adulto joven"
#   - Entre 36 y 60     → "Adulto"
#   - Mayor de 60       → "Senior"
#
# Imprimí el rango resultante con un mensaje claro.
#
# ─────────────────────────────────────────────────────────────────────────────

if edad > 60:
    etario = "Senior"
elif edad >= 36:
    etario = "Adulto"
elif edad >= 18:
    etario = "Adulto joven"
else:
    etario = "Joven"

print(f"Participante : {nombre}")
print(f"Edad         : {edad}")
print(f"Etario       : {etario}")

# Lista de participantes registrados en el encuentro
participantes = ["Laura Méndez", "Sergio Vargas", "Marta Ríos", "Diego Paz", "Camila Torres"]

# Saludamos a cada participante por su nombre
for nombre_participante in participantes:
    print(f"Bienvenida/o, {nombre_participante}.")
     
# Puntajes en el mismo orden que la lista de participantes
puntajes = [87.5, 63.0, 91.0, 48.5, 75.0]

# Recorremos ambas listas usando un índice numérico
for indice in range(len(participantes)):
    nombre_actual  = participantes[indice]   # nombre en la posición actual
    puntaje_actual = puntajes[indice]        # puntaje en la misma posición

    # Clasificamos según el puntaje
    if puntaje_actual >= 70:
        estado = "Aprobada/o"
    else:
        estado = "Refuerzo recomendado"

    print(f"{nombre_actual:20} | Puntaje: {puntaje_actual:5.1f} | {estado}")

    # ─── Espacio de práctica ──────────────────────────────────────────────────────
#
# Extendé el ejemplo anterior:
#   1. Contá cuántos participantes aprobaron (puntaje >= 70)
#   2. Calculá el puntaje promedio del grupo
#   3. Mostrá ambos resultados al final del recorrido
#
# Pista: usá una variable acumuladora que empiece en 0 antes del for.
#
# ─────────────────────────────────────────────────────────────────────────────

# Recorremos ambas listas usando un índice numérico
aprobados = 0
suma_puntajes = 0

for indice in range(len(participantes)):
    nombre_actual  = participantes[indice]   # nombre en la posición actual
    puntaje_actual = puntajes[indice]        # puntaje en la misma posición
    suma_puntajes += puntajes[indice]        # acumulamos el puntaje para el promedio
    # Clasificamos según el puntaje
    if puntaje_actual >= 70:
        estado = "Aprobada/o"
        aprobados += 1
    else:
        estado = "Refuerzo recomendado"

    #print(f"{nombre_actual:20} | Puntaje: {puntaje_actual:5.1f} | {estado}")
promedio = suma_puntajes / len(participantes)
print(f"\nTotal de participantes: {len(participantes)}")
print(f"Total aprobados      : {aprobados}")        
print(f"Promedio del grupo   : {promedio:5.1f}")

# Definimos una función: en este momento solo existe, todavía no hace nada
def saludar_participante(nombre_persona):
    saludo = f"Bienvenida/o al Encuentro 2, {nombre_persona}."
    return saludo

print("✓ Función definida. Existe, pero no se ejecutó todavía.")
     

# Llamamos a la función — ahora sí se ejecuta
mensaje_laura  = saludar_participante("Laura Méndez")
mensaje_sergio = saludar_participante("Sergio Vargas")

print(mensaje_laura)
print(mensaje_sergio)
     

# Una función más completa: recibe nombre y puntaje, devuelve un informe
def evaluar_participante(nombre_persona, puntaje_obtenido):
    # Determinamos la categoría según el puntaje
    if puntaje_obtenido >= 90:
        categoria_obtenida = "Excelente"
    elif puntaje_obtenido >= 70:
        categoria_obtenida = "Aprobada/o"
    else:
        categoria_obtenida = "Refuerzo recomendado"

    # Armamos el informe y lo devolvemos
    informe = f"{nombre_persona}: {puntaje_obtenido} pts → {categoria_obtenida}"
    return informe

print("✓ Función definida.")
     

# Aplicamos la función a todos los participantes usando el for del bloque anterior
for indice in range(len(participantes)):
    nombre_actual  = participantes[indice]
    puntaje_actual = puntajes[indice]

    # La función encapsula toda la lógica: si cambia el criterio, lo cambiamos en un solo lugar
    resultado = evaluar_participante(nombre_actual, puntaje_actual)
    print(resultado)
     
# ─── Espacio de práctica ──────────────────────────────────────────────────────
#
# Escribí una función llamada calcular_promedio que:
#   - Reciba una lista de números como parámetro
#   - Sume todos los valores usando un for (sin usar sum() todavía)
#   - Calcule y devuelva el promedio redondeado a 2 decimales
#
# Llamá a la función con la lista de puntajes y mostrá el resultado.
#
# Bonus: modificá la función para que también devuelva el puntaje máximo
#        y el mínimo del grupo.
#
# ─────────────────────────────────────────────────────────────────────────────
def calcular_promedio(lista_numeros):
    suma = 0
    for num in lista_numeros:
        suma += num
    return round(suma / len(lista_numeros), 2)

lista_puntajes = [87.51, 63.23, 91.14, 48.50, 75.79]
promedio_calculado = calcular_promedio(lista_puntajes)
print(f"El promedio calculado es: {promedio_calculado}")      
