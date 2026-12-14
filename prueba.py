""" num  = int(input("Ingreesa un numero: "))

if num > 0:
    print (f"El numero {num} es un numero positivo")
elif num < 0:
    print (f"El numero {num} es un numero negativo")
else: 
    print (f"El numero es cero") """

""" contar = 0

num = int(input("Ingresa un numero: "))


while num != 0:
    contar = contar + 1 
    num = int(input("Ingresa un numero: "))
print(contar) """

""" suma = 0
for i in range(1, 51):
    suma = suma + i
print(suma) """

""" frutas = ["mango", "pera", "uva", "fresa"]
for i in range (len(frutas)):
    print (i+1, frutas[i]) """

""" edades = {"Ana": 20, "luis": 17, "Sara": 25}

for nombre, edad in edades.items():
    if edad >= 18:
        print (nombre) """



""" edad = int(input("ingresa la edad: "))
licencia = input("Tiene licencia: S/N").lower()

if licencia == "s" and edad >= 18:
    print ("puede conducir")
else:
    print ("No puede conducir ") """

""" claveR = 1234
intento = 1

clave = int(input("Ingrese la clave: "))

while clave != claveR:
    intento = intento + 1
    clave = int(input("Ingrese la clave: "))

print (f"entraste en {intento} intentos") """

""" for i in range(1,31):
    if i % 3 == 0:
        print (i) """

""" nombre = []

for i in range(1,5):
    nom = input("ingresa tu nombre: ")
    nombre.append(nom)

print (nombre)
print(nombre[0])
print(nombre[3]) """

""" Precios = {"pan": 500, "leche": 3000, "huevo": 600}
total = 0

for producto, valor in Precios.items():
    
    print(producto, valor)
    total = total + valor

print(total) """



""" nota = int(input("ingrese una nota: "))
while nota >= 0 and nota <= 5:
    if nota >= 3.0:
        print("Aprobado")
    else:
        print("Reprobado")
    nota = int(input("ingrese una nota: "))
print("nota invalida") """


""" contador = 0
total = 0
Precio = int(input("ingrese el precio: "))

while Precio != 0:
    contador = contador + 1
    total = total + Precio
    Precio = int(input("ingrese el precio: "))


if total > 50000:
    print("Envio gratis")
else: 
    print("Envio $5.000")

print (f"Compro {contador} productos") """

""" contar = 0
for i in range(1, 101):
    if i % 7 == 0:
        contar = contar + 1
print (contar)
 """

""" temperatura = [22,31,28,35,19,30]
dias = 0
alta = 0

for i in temperatura:
    if i >= 30:
        dias = dias + 1
    if i > alta:
        alta = i
print (f"{dias} dias de mayor de 30 grados")
print (f"la temperatura mas alta fue de: {alta}") """

""" inventario = {"pan": 10, "leche": 0, "huevos": 5,"arroz": 0}
agotados = 0
for producto, cantidad in inventario.items():
    if cantidad == 0:
        agotados = agotados + 1
        print(producto)
print(f"agotados {agotados}") """







""" edad = int(input("Ingrese la edad: "))

while edad < 0  or edad > 120:
    print("Edad invalida")
    edad = int(input("Ingrese la edad: "))
if edad >= 18:
    print("Mayor de edad")
else: print("menor de edad") """


""" pregunta = input("Desea continuar. S/N ").lower()

while pregunta != "s" and pregunta != "n":
    print("Responde S o N ")
    pregunta = input("Desea continuar. S/N ").lower()
if pregunta == "s":
    print("elegiste Si")
else: 
    print("elegiste no")
 """

""" suma = 0
promedio = 0
cantidad = 0
for i in range (1,6):
    nota = float(input(f"ingresa la nota {i}: "))
    cantidad = cantidad + 1
    suma = suma + nota
    promedio = suma/cantidad

if promedio >= 3.0:
    print("Grupo aprobado")
else:
    print("Grupo en refuerzo")

print(f"Promedio del grupo {promedio}") """

""" palabras = ["sol", "computador", "pan", "python", "ok"]
y = 0
for i in palabras:
    contar = len(i) 
    if contar > 3:
        print(i)
        y = y + 1
print (f"existen {y} palbras") """

""" ventas= {"lunes": 120, "martes": 300, "miercoles": 90}

 total = 0
mayor = 0
for producto, precio in ventas.items():
    if precio > mayor:
        mayor = precio
        dia = producto
    total = total + precio

print(dia)

print(total) """











""" 
suma = 0
while True:
    num = input("Ingresa un número: ")
    if num == "salir":
        break                    # se corta ANTES de sumar
    suma = suma + int(num)       # se convierte a número solo si no es "salir"
print(f"Total: {suma}")

 """

""" for i in range(1,16):
    if i % 3 == 0:
        continue
    print (i) """

""" frase = input("Ingresa una frase: ")
mayuscula = frase.upper().replace(" ", "-")
cantidad = len(frase)
print(mayuscula)
print (cantidad)
 """

""" nombre = input("ingrese nombres seprados por comas: ").split(",")
nombre.sort()

print(nombre)
print(len(nombre)) """

""" compras = ["pan", "leche", "pan", "huevos"]

print (compras.count("pan"))
compras.remove("leche")
compras.insert(0, "arroz")
print (compras)
 """









""" contar = 0
total = 0
while True:
    
    precio = input("ingresa el precio: ")
    if precio == "fin":
        break

    total = total + int(precio)
    contar = contar + 1

print (f"total {total}")
print(contar) """


""" invitados = ["ana", "luis", "sara"]

nombre = input("ingresa un nombre: ").strip().lower()

if nombre in invitados:
    print(f"Bienveid@ {nombre}")
lo consulte en intenre una parte no sbai acomo era """


""" num = input("igresa varios numeros: ")
separadas = num.split()

suma = 0

for i in separadas:
    suma = int(i) + suma
print (f"suma {suma}")

consulte una parte 
 """

""" 
precios = {"pan": 500, "leche": 3000}

producto = input("ingresa un producto: ").lower()

if producto in precios:
    print(precios.get(producto))
else:
    print("El producto no existe")
 """


""" nota = [3.5, 2.0, 4.8, 3.0]

nota.append(4.0)

ordenadas = nota.sort()
print(ordenadas)

 """








""" tamaño = input("Ingresa un tamaño P, G, M ").lower()

if tamaño == "p":
    print ("tu cafe cuesta 3.000")
elif tamaño == "m":
    print ("tu cafe cuesta 4.500")
elif tamaño == "g":
    print ("tu cafe cuesta 6.000")
else: 
    print ("tamaño no valido")

 """

""" semana = 0
meta = 300000
total = 0 

while meta > total: 
    ahorro = int(input("Cuanto ahorro "))
    total = total + ahorro
    semana = semana + 1
print (f"lo lograste en {semana} semanas") """

""" tarea = ["lavar", "estudiar", "cocinar"]

tarea.append("comprar")
tarea[2] = ("cocinar arroz")
tarea.remove("lavar")
tareas = len(tarea)
print(f"tiene {tareas} tarea las cuales son {tarea}") """


""" inventario = {"cuaderno": 10, "lapices": 25, "borrador": 5}

inventario ["lapices"] = inventario["lapices"] + 15
del inventario ["borrador"]
inventario ["reglas"] = 8

print (inventario) """



""" for i in range (1,11):
    costo = i * 2500
    print(f"{i} empanada valen {costo}")
 """

""" nombre = input("ingresa tu nombre completo ").strip().lower()


usuario = (nombre.replace(" ", "_"))

print (f"Tu usuario es {usuario}")
print(len(nombre)) """

""" suma = 0
goles = []
for i in range (1, 6):
    gol = int(input(f"ingresa la cantidad de goles en el partido {i}: "))

    goles.append(gol)
    suma = suma + gol

    if gol == 0:


print (goles)
print (max(goles))
print (f"la cantidad de goles fue de {suma}")
print (goles.count(0))
 """

""" dias = ("lunes", "martes", "miercoles ", "jueves ", "viernes", "sabado")
 
dia = input("Ingresa el dia ").lower().strip()

if dia in dias:
     print ("Abierto")
else: 
    print ("cerrado")


cuantos = len(dias)
print (f"abrimos {cuantos} dias de la semana")

print(dias[0])
print(dias[-1])
 """











""" dia = input("ingresa que dia es hoy: ").strip().lower()
estudiante = input("Eres estudiante S/N: ").strip().lower()

if dia == "martes":
    valorPago = 12000 / 2
elif estudiante == "s":
    valorPago = 12000 - 12000 * 0.20
else:
    valorPago = 12000



print (f"Tu entrada cuesta {valorPago}") """

""" saldo = 200000

retiro = int(input("Valor a retirar: "))
while retiro > saldo or retiro <= 0:          # ¿está MAL?
    print("Monto inválido")
    retiro = int(input("Valor a retirar: "))

saldo = saldo - retiro                        # ya es válido: se resta UNA vez
print(f"Retiro exitoso. Saldo: ${saldo}")
 """

""" invitados = []

nombre = input("Ingresa el nombre del invitado FIN para terminar").upper()

while nombre != "FIN":
    invitados.append(nombre)

    nombre = input("Ingresa el nombre del invitado FIN para terminar").upper()

quitar = input("A quien desea quitar").upper()

if quitar in invitados:
    invitados.remove(quitar)
else:
    print("No está en la lista")

print(invitados)
print(f"Invitados: {len(invitados)}")
 """

""" contactos = {"ana": "3001234567", "luis": "3109876543"}

nombre = input("Ingresa un nombre: ").strip().lower()

if nombre in contactos:                       # buscar UNO: sin for
    print(contactos[nombre])
else:
    nuevo = input("No existe. Ingresa su número: ")
    contactos[nombre] = nuevo                 # agregar con =
    print("Contacto agregado")

for nombre, numero in contactos.items():      # mostrar TODOS: con for
    print(f"{nombre}: {numero}")
  """











""" mensualidad = 80000


mes = input("ingresa el mes ").lower().strip
estudiante = input("Eres estudiante S/N ").lower().strip()


if  estudiante == "s":
    descuento = mensualidad * 0.25
    valorpago = mensualidad - descuento
    

elif mes == "diciembre":
    valorpago = 50000

else:
    valorpago = mensualidad

print(f"Debes pagar {valorpago}") """

""" horas = int(input("cuantas horas desea alquilar la cacha "))

while horas < 0 or horas > 4:
    print("Cantidad invalida")

    horas = int(input("cuantas horas desea alquilar la cacha "))

total = horas * 30000
print(f"reserva de {horas} horas  valor ${total}")
 """

""" nombres = []
total = 0
aprendiz = int(input("ingrea la cantidad de aprendiz: "))
for i in range( aprendiz):
    nom = input(f"ingresa el nombre del aprndiz ").upper()
    tiem = int(input("ingresa el tiempo en minutos "))
    total = total + tiem
    if tiem <= 0:
        print("tiempo invalido ") 
        nombres.append(nom)
print(total)
print(nombres)
    
 """





""" nombre = input("ingrese nombres o fin para terminar ").lower()
nom = []
while nombre != "fin":
    nom.append(nombre)
    nombre = input("ingrese nombres o fin para terminar ").lower()
print(nom)
print(f"hay {len(nom)} nombres ") """

""" Not = []
for i in range (1, 5):
    notas = float(input("ingresa las notas: "))
    Not.append(notas)
print(Not)
print(f"la nota maxima fue {max(Not)}")
print(f"el promedio es de {sum(Not) / len(Not)}")
 """

""" contador = 0
numeros = input("Números separados por comas: ").split(",")
for n in numeros:
    if int(n) > 10:
        contador = contador + 1
print(contador)
 """

""" contador = 0
ventas = {"ana": 120000, "luis": 85000, "sara": 150000}

for clave, valor in ventas.items():
    contador = contador + valor
    print(f"{clave} {valor}")
print (f"total {contador}")
 """

""" 
precios = {"pan": 500, "leche": 3000, "huevos": 600}
suma = 0

for i in range(1,4):
    producto = input(f"ingresa el producto {i} ").lower().strip()

    if producto in precios:
        suma = suma + precios[producto]
    else:
            print("no existe") 


print(suma) """





""" precios = input("ingresa los precios seprados por coma ").split(",")
suma = 0
for i in precios:
    suma = suma + int(i)
print(suma) """

""" edad = int(input("Ingresa la edad "))
mayor = 0
menor = 0
while edad != 0:
    if edad < 18:
        menor = menor + 1
    else:
        mayor = mayor + 1
    edad = int(input("Ingresa la edad "))
print(f"{menor} son menores de edad; {mayor} son mayores de edad")
 """

""" numeros = [4, 15, 8, 23, 42, 7]
mayores = []
for i in numeros:
    if i > 10:
        mayores.append(i)

print(mayores)
print(len(mayores)) """

""" stock = {"pan": 0, "leche": 5, "huevo": 3, "arroz": 12}
suma = 0
lista = []

for clave, valor in stock.items():
    suma = suma + stock[clave]

    if valor < 6: 
        lista.append(clave)

print(lista)
print(suma) """

""" frase = input("ingresa una frase ").lower()
contador = 0

for letra in frase:
    if letra in "aeiou":
        contador = contador + 1
print(contador) """




""" notas = input("ingreesa las notas separadas por coma ").split(",")
mayor = 0
contador = 0 
for i in notas:
    if float(i) > mayor:
        mayor = float(i)

if float(i) >= 3.0:
    contador = contador + 1

print(mayor)
print(contador) """
""" aqui consutlae en intenrt y me aparece que tenia tres detalles los tneia ocm int y los tenei ue poner como float y en mayor = i lo tnia asi y habia que pone rel floa ttambein alli  y aprnid esa parte """


""" correos = input("ingresa un correo o fin para terminar ").lower()
lista = []
while correos != "fin":
    
    if correos in lista:
        print ("el correo ya existe")
    else:
        lista.append(correos)
        print("agregado correctamente ")

    correos = input("ingresa un correo o fin para terminar ").lower()

print(lista)
 """

""" notas = {"ana": 4.5, "luis": 2.8, "sara": 3.9, "pedro": 2.0}
reprobaron = []
suma = 0
contador = 0 
for clave, valor in notas.items():
    if valor >= 3.0:
        contador = contador + 1
        suma = suma + valor
        promedio = suma / contador
    else:
        reprobaron.append(clave)

print(promedio)
print(reprobaron) """

""" correo = input("ingresa un correo ").lower()
posicion = correo.index("@")
print(correo[:posicion])
print(correo[posicion + 1:]) """





""" def mayor(edad):
    if edad >= 18:
        edad = True
    else:
        edad = False
    return edad
print(mayor(20))
print(mayor(15))

    
def precio_final(precio, descuento):
   
    descuento = precio * (descuento /100)
    total = precio - descuento
    return total


print(precio_final(50000, 10))  
print(precio_final(20000, 0))      """





#ven, y cuentame la verdad,
#ten piedad, y dime porque 
#no no no
#¿como fue que me dejaste de amar?
#yo aun podia soportar..
#tu tanta falta de querer 



""" def contar_pares(lista):
    pares = 0
    for i in lista:
        if i % 2 == 0 :
            pares = pares + 1
    return pares
print(contar_pares([1, 2, 3, 4, 6]))   
print(contar_pares([1, 3, 5]))       

 """

""" def promedio_aprobados(notas):
    suma = 0
    contador = 0

    for i in notas: 
        if i >= 3:
            suma = suma + i 
            contador = contador + 1
    if contador == 0:
            return 0
    return suma / contador 

print(promedio_aprobados([4.0, 2.0, 3.0]))  
print(promedio_aprobados([1.0, 2.0]))        """



""" def buscar(lista, valor):
    for i in range(len(lista)):
        if lista[i] == valor:     
            return i               
    return -1                    

print (buscar(["pan", "leche", "huevo"], "leche"))   
print (buscar(["pan", "leche", "huevo"], "arroz"))  """ 














""" def con_iva(valor):
    iva = valor * 0.19
    total = valor + iva 

    return total

print (con_iva(10000)) """

""" def contar_vocales(texto):
    contador = 0
    for i in texto:
        if i in "aeiou":
            contador = contador + 1

    return contador
print (contar_vocales("Hola mundo")) """
    
""" def filtrar_mayores(lista, limite):
    mayor = []
    for i in lista:
        if i > limite:
            mayor.append(i)
    return mayor

print (filtrar_mayores([4, 15, 8, 23], 10))
 """

""" def total_carrito(carrito, precios):
    suma = 0   
    for produc, preci in diccio.items():
        if produc in diccio:
            suma = suma + preci
            lista.append(suma)
    return suma

print(total_carrito(["pan", "leche", "arroz"], {"pan": 500, "leche": 3000})) """


""" def lista_valida(numeros):
    if not numeros:
        return False
    for n in numeros:
        if n < 1 or n > 100:
            return False
    return True
print (lista_valida([])) """




""" def clasificar(nota):
    if nota < 1 or nota > 5:
        print ("Nota invalida")

    elif nota >= 4.5:
        print ("Excelente")
    elif nota >= 3.0:
        print ("Aprobado")
    else: 
        print ("Reprobado")
clasificar(4.8) 
clasificar(3.0) 
clasificar(2.5)
clasificar(7) """



""" def aprobados(notas):
    lista = []

    for nombre, nota in notas.items():
        if nota > 3.0:
            lista.append(nombre)
    return lista

print (aprobados({"ana": 4.5, "luis": 2.8, "sara": 3.9}))
 """




""" lista = []
suma = 0
num = int(input("ingrese numero; 0 para terminar: "))
while num != 0:
        lista.append(num)
        num = int(input("ingrese numero; 0 para terminar: "))
        

for i in lista:
        suma = suma + i


print(lista)
print(suma) """


""" 
def saludo(nombre, hora):
    if hora <12:
        return f"Buenos dias {nombre}"
    elif hora < 18:
        return f"Buenos tardes {nombre}"
    else: 
        return  ("Buenas noches")
        

print (saludo("yeiner", 9))
print (saludo("yeiner", 15))
print (saludo("yeiner", 20))  """

""" def tabla(numero):
    lista = []
    for i in range(1,11):
        lista.append(numero * i)
    return lista
print(tabla(3)) """

""" def contar_mayores(edades):
    contar = 0
    for i in edades:
        if i >= 18:
            contar = contar + 1
    return contar

print (contar_mayores([15, 20, 18, 10])) """

""" def buscar_precio(producto, precios):
    if producto in precios:
        return f"el producto existe"
    else:
        return f"el producto no existe"


print (buscar_precio("pan", {"pan": 500, "leche": 3000}))
print(buscar_precio("arroz", {"pan": 500, "leche": 3000})) """

""" def reves(texto):
    acumulador = ""
    for i in reversed(texto):
        acumulador = acumulador + i

    return acumulador
print (reves("hola")) """


def calcular(edad, estudiante):
    if edad <= 5 and estudiante == "s":
        precio = 0
    elif edad > 62:
        precio = 1500
    elif edad > 70 and estudiante == "n":
        precio = 1000
    else:
        precio = 2800

    return f"{precio}"


print(calcular(3, "s"))
print(calcular(20, "s")) 
print(calcular(70, "n"))
























