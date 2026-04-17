"""
TP integrador – Repetitivas- Condicionales y Secuenciales.

Ejercicio 1— “Caja del Kiosco”

Objetivo: Simular una compra con validaciones y cálculo de total.

Requisitos
1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
2. Pedir cantidad de productos a comprar (número entero positivo, validar con .isdigit() en while).
3. Por cada producto (usar for):
    o Pedir precio (entero, validar .isdigit()).
    o Pedir si tiene descuento S/N (validar con while, aceptar s o n en cualquier mayuscula/minuscula).
    o Si tiene descuento: aplicar 10% al precio de ese producto.
4. Al final mostrar:
    o Total sin descuentos
    o Total con descuentos
    o Ahorro total
    o Promedio por producto (usar float y formatear con :.2f, ejem:
                                                                    x = 3.14159 print(f"{x:.2f}"))
Validaciones obligatorias
    • Sin try/except.
    • No aceptar vacío en nombre (si queda vacío, es error).
    • Cantidad > 0 (si ingresa 0, volver a pedir).
    
Salida esperada (ejemplo)
Cliente: Ana
Cantidad de productos: 3
Producto 1 - Precio: 100  Descuento (S/N): s
Producto 2 - Precio: 50   Descuento (S/N): n
Producto 3 - Precio: 200  Descuento (S/N): s
Total sin descuentos: $350
Total con descuentos: $320.00
Ahorro: $30.00
Promedio por producto: $106.67"""


numeroProducto = 0
valorTotalSinDescuento = 0
valorTotalConDescuento = 0
precioFinal = 0
valorTotalAntesDelDescuento = 0
ValorfinalConDescuento = 0
ValorFinalSinDecuento = 0
productos = [] 

nombreCliente = input("Ingrese su nombre: ")
while not  nombreCliente.isalpha() :
    print("Error, su nombre contiene caracteres que no son letras")
    nombreCliente = input("Ingrese su nombre nuevamente: ")

cantidadDeProducto = input("ingrese la cantidad de productos: ")
while not cantidadDeProducto.isdigit() or int(cantidadDeProducto) < 0:
    print("Error, ingrese un numero mayor que 0")
    cantidadDeProducto = input("ingrese la cantidad de productos nuevamente: ")
        


cantidadDeProducto = int(cantidadDeProducto)
for i in range(0,cantidadDeProducto):
    numeroProducto+=1
    precioProducto = input("Ingrese el precio del producto: ")
    if precioProducto.isdigit():
        tieneDescuento = input("Ingrese 's' si el producto tiene descuento, de lo contrario ingrese 'n': ")
        while tieneDescuento == "s" or tieneDescuento == "S":
            precioProducto = int(precioProducto)
            valorTotalAntesDelDescuento += precioProducto
            valorTotalConDescuento = valorTotalAntesDelDescuento - valorTotalAntesDelDescuento * 0.1
          
            break
        while tieneDescuento == "n" or tieneDescuento == "N":
            precioProducto = int(precioProducto)
            precioFinal = precioProducto
            valorTotalSinDescuento += precioProducto 
            break
        productos.append((int(precioProducto), tieneDescuento)) 
        
ValorfinalSinDescuento = valorTotalSinDescuento + valorTotalAntesDelDescuento
ValorFinalConDecuento = valorTotalConDescuento  + valorTotalSinDescuento

ahorro = ValorfinalSinDescuento - ValorFinalConDecuento
promedio = ValorFinalConDecuento / cantidadDeProducto

print(f"Cliente: {nombreCliente}")
print(f"Cantidad de productos: {cantidadDeProducto}")
for idx, (precio, desc) in enumerate(productos, 1):
    print(f"Producto {idx} - Precio: {precio}  Descuento (S/N): {desc}")
print(f"Total sin descuentos: ${ValorfinalSinDescuento}")
print(f"Total con descuentos: ${ValorFinalConDecuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


"""
    Ejercicio 2 — “Acceso al Campus y Menú Seguro” Objetivo: Login con intentos + menú de acciones con validación estricta. Requisitos
    1. Definir credenciales fijas en el código: o usuario correcto: "alumno" o clave correcta: "python123"
    2. Permitir máximo 3 intentos para ingresar usuario y clave.
    3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
    4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
        1. Ver estado de inscripción (mostrar “Inscripto”)
        2. Cambiar clave (pedir nueva clave y confirmación; deben coincidir)
        3. Mostrar mensaje motivacional (1 frase)
        4. Salir
        5. Validación del menú:
        o Debe ser número (.isdigit()) o Debe estar entre 1 y 4
        Cambio de clave
        • La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no,
        rechazar.
        Salida esperada
        Intento 1/3 - Usuario: alumno
        Clave: xxx
        Error: credenciales inválidas.
        Intento 2/3 - Usuario: alumno
        Clave: python123
        Acceso concedido.
        
    1) Estado  2) Cambiar clave  3) Mensaje  4) Salir
    Opción: a
    Error: ingrese un número válido.
    Opción: 5
    Error: opción fuera de rango.
    Opción: 2
    Nueva clave: 123
    Error: mínimo 6 caracteres. ...

"""

UsuarioCorrecto = "alumno"
ClaveCorrecta = "python123"

intentos = 0
while intentos < 3:
    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")
    if usuario == UsuarioCorrecto and clave == ClaveCorrecta:
        print(f"intento {intentos}/3 - Usuario: {usuario}\n Clave: {clave}\n - Acceso concedido.")
        break
    else:
        intentos += 1
        print(f"intento {intentos}/3 - Usuario: {usuario}\n Clave: {clave}\n - Error: credenciales inválidas.")
else:
    print("Cuenta bloqueada.")


while opcionMenu != "4":
    print("1) Estado   2) Cambiar clave  3) Mensaje  4) Salir")
    opcionMenu = input("Opción: ")
    if not opcionMenu.isdigit() or int(opcionMenu) < 1 or int(opcionMenu) > 4:
        print("Error: ingrese un número válido.")
        continue
    opcionMenu = int(opcionMenu)
    
    if opcionMenu == 1:
        print("Inscripto")
    elif opcionMenu == 2:
        nuevaClave = input("Nueva clave: ")
        if len(nuevaClave) < 6:
            print("Error: mínimo 6 caracteres.")
        else:
            ClaveCorrecta = nuevaClave
            print("Clave cambiada exitosamente.")
    elif opcionMenu == 3:
        print("¡Sigue adelante, estás haciendo un gran trabajo!")


"""
✅ Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
Contexto
Hay 2 días de atención: Lunes y Martes.
Cada día tiene cupos fijos:
• Lunes: 4 turnos
• Martes: 3 turnos Reglas
1. Pedir nombre del operador (solo letras).
2. Menú repetitivo hasta salir:
1. Reservar turno
2. Cancelar turno (por nombre) 3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
3. Reservar:
o Elegir día (1=Lunes, 2=Martes).
o Pedir nombre del paciente (solo letras).
o Verificar que no esté repetido en ese día (comparando con las variables
ya cargadas).
o Guardar en el primer espacio libre (ej. lunes1, lunes2...).
4. Cancelar:
o Elegir día.
o Pedir nombre del paciente (solo letras).
o Si existe, cancelar y dejar el espacio vacío (""). 5. Ver agenda del día:
o Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si está vacío.
6. Resumen general:
o Turnos ocupados y disponibles por día. o Día con más turnos (o empate).
Restricciones
• ❌ No listas, no diccionarios, no sets, no tuplas.
• ✅ Se permite usar "" como “vacío”.
• ✅ Validaciones con .isalpha() y .isdigit() (sin try/except).
"""

nombreOperador = input("Ingrese el nombre del operador: ")
while not nombreOperador.isalpha():
    print("Error, su nombre contiene caracteres que no son letras")
    nombreOperador = input("Ingrese el nombre del operador nuevamente: ")

while opcionMenu > 0 and opcionMenu < 6:
    print("1) Reservar turno\n2) Cancelar turno (por nombre)\n3) Ver agenda del día\n4) Ver resumen general\n5) Cerrar sistema")
    opcionMenu = input("Opción: ")
    if not opcionMenu.isdigit() or int(opcionMenu) < 1 or int(opcionMenu) > 5:
        print("Error: ingrese un número válido.")
        continue
    opcionMenu = int(opcionMenu)
    
    if opcionMenu == 1:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while dia not in ["1", "2"]:
            print("Error: ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")
        
        nombrePaciente = input("Ingrese el nombre del paciente: ")
        while not nombrePaciente.isalpha():
            print("Error, su nombre contiene caracteres que no son letras")
            nombrePaciente = input("Ingrese el nombre del paciente nuevamente: ")
        
        if dia == "1":
            if nombrePaciente in [lunes1, lunes2, lunes3, lunes4]:
                print("Error: paciente ya tiene turno reservado el Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = nombrePaciente
                elif lunes2 == "":
                    lunes2 = nombrePaciente
                elif lunes3 == "":
                    lunes3 = nombrePaciente
                elif lunes4 == "":
                    lunes4 = nombrePaciente
                else:
                    print("No hay turnos disponibles el Lunes.")
        else:
            if nombrePaciente in [martes1, martes2, martes3]:
                print("Error: paciente ya tiene turno reservado el Martes.")
            else:
                if martes1 == "":
                    martes1 = nombrePaciente
                elif martes2 == "":
                    martes2 = nombrePaciente
                elif martes3 == "":
                    martes3 = nombrePaciente
                else:
                    print("No hay turnos disponibles el Martes.")       
    elif opcionMenu == 2:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while dia not in ["1", "2"]:
            print("Error: ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")
        
        nombrePaciente = input("Ingrese el nombre del paciente a cancelar: ")
        while not nombrePaciente.isalpha():
            print("Error, su nombre contiene caracteres que no son letras")
            nombrePaciente = input("Ingrese el nombre del paciente a cancelar nuevamente: ")
        
        if dia == "1":
            if nombrePaciente == lunes1:
                lunes1 = ""
                print("Turno cancelado exitosamente.")
            elif nombrePaciente == lunes2:
                lunes2 = ""
                print("Turno cancelado exitosamente.")
            elif nombrePaciente == lunes3:
                lunes3 = ""
                print("Turno cancelado exitosamente.")
            elif nombrePaciente == lunes4:
                lunes4 = ""
                print("Turno cancelado exitosamente.")
            else:
                print("Error: paciente no tiene turno reservado el Lunes.")
        else:
            if nombrePaciente == martes1:
                martes1 = ""
                print("Turno cancelado exitosamente.")
            elif nombrePaciente == martes2:
                martes2 = ""
                print("Turno cancelado exitosamente.")
            elif nombrePaciente == martes3:
                martes3 = ""
                print("Turno cancelado exitosamente.")
            else:
                print("Error: paciente no tiene turno reservado el Martes.")
    elif opcionMenu == 3:
        dia = input("Elegir día para ver agenda (1=Lunes, 2=Martes): ")
        while dia not in ["1", "2"]:
            print("Error: ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día para ver agenda (1=Lunes, 2=Martes): ")
        
        if dia == "1":
            print(f"Agenda del Lunes:\nTurno 1: {lunes1 if lunes1 else '(libre)'}\nTurno 2: {lunes2 if lunes2 else '(libre)'}\nTurno 3: {lunes3 if lunes3 else '(libre)'}\nTurno 4: {lunes4 if lunes4 else '(libre)'}")
        else:
            print(f"Agenda del Martes:\nTurno 1: {martes1 if martes1 else '(libre)'}\nTurno 2: {martes2 if martes2 else '(libre)'}\nTurno 3: {martes3 if martes3 else '(libre)'}")
    elif opcionMenu == 4:     
        turnosLunesOcupados = sum(1 for turno in [lunes1, lunes2, lunes3, lunes4] if turno != "")
        turnosMartesOcupados = sum(1 for turno in [martes1, martes2, martes3] if turno != "")
        print(f"Resumen general:\nLunes - Turnos ocupados: {turnosLunesOcupados}, Turnos disponibles: {4 - turnosLunesOcupados}\nMartes - Turnos ocupados: {turnosMartesOcupados}, Turnos disponibles: {3 - turnosMartesOcupados}")
        if turnosLunesOcupados > turnosMartesOcupados:
            print("Día con más turnos ocupados: Lunes")
        elif turnosMartesOcupados > turnosLunesOcupados:
            print("Día con más turnos ocupados: Martes")
        else:
            print("Empate en cantidad de turnos ocupados entre Lunes y Martes.")
            

"""
Ejercicio 4 — “Escape Room: La Bóveda” Historia
Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados.
Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.
Variables iniciales (NO se piden por teclado)
• energia = 100
• tiempo = 12
• cerraduras_abiertas = 0
• alarma = False
• codigo_parcial = ""
Validaciones obligatorias
• No usar try/except.
• Pedir nombre del agente y validar con .isalpha() en un while.
• Validar opciones del menú y cualquier número pedido con .isdigit() en un
while.
• El juego debe funcionar con estructuras secuenciales, condicionales y
repetitivas (puede usar funciones propias del lenguaje como .lower(), len(), formateo, etc.).
Regla anti-spam (muy importante)
Para evitar que el jugador gane eligiendo “Forzar cerradura” 3 veces seguidas al
iniciar:
✅ Si el jugador elige Forzar cerradura (opción 1) 3 veces seguidas, entonces:
• se cobra el costo normal (-20 energía, -2 tiempo),
• NO abre cerradura, y
• se activa la alarma automáticamente (alarma = True) porque “la cerradura se
trabó”.
Si el jugador elige opción 2 o 3, se corta la racha de “forzar seguidas”.
Menú de acciones (se repite mientras el juego siga)
El juego continúa mientras:
• energia > 0, tiempo > 0, cerraduras_abiertas < 3
• y no esté bloqueado por alarma.
En cada turno mostrar el estado y el siguiente menú:
1. Forzar cerradura (costo: -20 energía, -2 tiempo)
o Si la energía está por debajo de 40, hay “riesgo de alarma”:
▪ pedir un número 1-3 (validado). Si elige 3 → alarma=True.
o Si no hay alarma, abre 1 cerradura.
o Regla anti-spam: si es la 3ra vez seguida forzando, se activa alarma y
no abre.
2. Hackear panel (costo: -10 energía, -3 tiempo)
o Debe usar un for de 4 pasos mostrando progreso.
o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”).
o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si
todavía faltan.
3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)
Regla de bloqueo por alarma
• Si alarma == True y tiempo <= 3 y todavía no se abrió la bóveda, el sistema se bloquea y se pierde.
Condiciones de fin
• Si cerraduras_abiertas == 3 → VICTORIA
• Si energia <= 0 o tiempo <= 0 → DERROTA
• Si se bloquea por alarma → DERROTA (bloqueo)
          
"""
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""


NombreAgente = input("Ingrese el nombre del agente: ")
while not NombreAgente.isalpha():
    print("Error, su nombre contiene caracteres que no son letras")
    NombreAgente = input("Ingrese el nombre del agente nuevamente: ")

while opcionMenu != "4":
    print(f"Estado actual - Energía: {energia}, Tiempo: {tiempo}, Cerraduras abiertas: {cerraduras_abiertas}, Alarma: {'ON' if alarma else 'OFF'}")
    print("1) Forzar cerradura\n2) Hackear panel\n3) Descansar\n4) Salir")
    opcionMenu = input("Opción: ")
    if not opcionMenu.isdigit() or int(opcionMenu) < 1 or int(opcionMenu) > 4:
        print("Error: ingrese un número válido.")
        continue
    opcionMenu = int(opcionMenu)
    
    if opcionMenu == 1: 
        energia -= 20
        tiempo -= 2
        if energia < 40:        
            riesgoAlarma = input("Riesgo de alarma: elija un número del 1 al 3: ")
            while not riesgoAlarma.isdigit() or int(riesgoAlarma) < 1 or int(riesgoAlarma) > 3:
                print("Error: ingrese un número válido del 1 al 3.")
                riesgoAlarma = input("Riesgo de alarma: elija un número del 1 al 3: ")
            if int(riesgoAlarma) == 3:
                alarma = True
                print("¡Alarma activada! La cerradura se trabó y no se abrió.")
            else:
                if not alarma:
                    cerraduras_abiertas += 1
                    print("Cerradura forzada exitosamente.")
        else:
            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura forzada exitosamente.")
    elif opcionMenu == 2:
            energia -= 10
            tiempo -= 3
            for paso in range(1, 5):
                codigo_parcial += "A"
                print(f"Hackeando... Progreso: {paso}/4")
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("Cerradura abierta automáticamente por hackeo.")

    elif opcionMenu == 3:
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("Descansaste, pero la alarma está ON, energía reducida extra.")
        else:
            print("Descansaste y recuperaste energía.") 
            
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("¡Sistema bloqueado por alarma! DERROTA (bloqueo).")
        break
    if cerraduras_abiertas == 3:
        print("¡VICTORIA! Has abierto la bóveda.")
        break
    if energia <= 0 or tiempo <= 0:
        print("DERROTA. Te has quedado sin energía o tiempo.")
        break   
    
    
    
"""
Ejercicio 5 — “Escape Room:"La Arena del Gladiador"
1. Descripción del Escenario
Vas a desarrollar un simulador de batalla por turnos en Python. El programa enfrentará a un usuario (Gladiador) contra un oponente controlado por la computadora (Enemigo). El objetivo es reducir los puntos de vida del oponente a cero antes de que él lo haga contigo. Este ejercicio evalúa el uso de variables (int, float, string, boolean), estructuras de control (if/elif/else), ciclos (while y for) y validación de datos estricta.
2. Requerimientos Técnicos
A. Tipos de Datos
Debes utilizar obligatoriamente los siguientes tipos de datos para las variables del juego:
• • String: Para el nombre del jugador.
• • Int: Para los Puntos de Vida (HP) y cantidad de pociones.
• • Float: Para el cálculo del daño (ej: un golpe crítico multiplica el ataque por 1.5).


• • Boolean: Para controlar si el juego sigue activo o quién tiene el turno.
B. Reglas de Validación (¡Importante!)
• • No está permitido usar bloques try / except.
• • Para validar texto, debes usar el método .isalpha() dentro de un ciclo while.
• • Para validar números, debes usar el método .isdigit() dentro de un ciclo while.
3. Flujo del Programa
Paso 1: Configuración del Personaje
El programa inicia pidiendo el nombre del Gladiador.
• • Validación: El nombre solo puede contener letras. Si el usuario ingresa números, símbolos o lo deja vacío, el programa debe decir "Error: Solo se permiten letras" y volver a preguntar hasta que sea válido.
Paso 2: Inicialización de Estadísticas

El programa debe definir las variables iniciales (sin preguntar al usuario):
• • Vida del Gladiador: 100 (int)
• • Vida del Enemigo: 100 (int)
• • Pociones de Vida: 3 (int)
• • Daño base "Ataque Pesado": 15 (int)
• • Daño base del enemigo: 12 (int)
• • Turno Gladiador : True (booleano)
Paso 3: El Ciclo de Combate
El juego entra en un ciclo que se repite mientras ambos combatientes tengan más de 0 puntos de vida.
Turno del Jugador:
Muestra la vida actual de ambos y las pociones restantes. Luego, ofrece un menú con 3 opciones:
1. Ataque Pesado
2. Ráfaga Veloz (Requiere uso de for)
3. Curar
• Validación del Menú: El programa debe pedir la opción al usuario. 1. Verificar que lo ingresado sea un número (.isdigit()).
2. Verificar que el número sea 1, 2 o 3.
o Si falla alguna validación, mostrar mensaje de error y volver a pedir.
Lógica de las Acciones:
Acción A: Ataque Pesado (Opción 1)
• • Calcula el daño final. Si la vida del enemigo es menor a 20 puntos, el jugador realiza un "Golpe Crítico" multiplicando su daño base por 1.5 (resultado float).
• • Resta el daño a la vida del enemigo.
• • Muestra un mensaje: "¡Atacaste al enemigo por X puntos de daño!"
Acción B: Ráfaga Veloz (Opción 2)
• • Esta acción realiza una serie de golpes rápidos. Debes implementar un bucle for.
• • El bucle debe repetirse 3 veces (usando range).
• • Dentro del bucle, en cada repetición: 1. Resta 5 puntos de daño a la vida del enemigo.
    • 2. Muestra el mensaje: " > Golpe conectado por 5 de daño". •
Acción C: Curar (Opción 3)
• • Si tienes pociones (> 0): Suma 30 puntos a tu vida y resta 1 poción.
• • Si NO tienes pociones: Muestra "¡No quedan pociones!" y pierdes el turno (el
enemigo ataca igual).
Turno del Enemigo:
Justo después de tu acción, el enemigo ataca automáticamente.
• • Resta el daño base del enemigo (12) a tu vida.
• • Muestra un mensaje: "¡El enemigo te atacó por 12 puntos de daño!"
Paso 4: Fin del Juego
Cuando el ciclo termine (porque la vida de alguno llegó a 0 o menos), debes evaluar:
• • Si vida_jugador > 0: Mostrar "¡VICTORIA! [Nombre] ha ganado la batalla."
• • Si vida_jugador <= 0: Mostrar "DERROTA. Has caído en combate." 4. Ejemplo de Ejecución (Consola)
Plaintext
--- BIENVENIDO A LA ARENA ---
Nombre del Gladiador: Leonidas1
Error: Solo se permiten letras.
Nombre del Gladiador: Leonidas
=== INICIO DEL COMBATE ===
Leonidas (HP: 100) vs Enemigo (HP: 100) | Pociones: 3 Elige acción:
1. Ataque Pesado
2. Ráfaga Veloz
3. Curar
Opción: A
Error: Ingrese un número válido. Opción: 2
>> ¡Inicias una ráfaga de golpes! > Golpe conectado por 5 de daño
> Golpe conectado por 5 de daño
> Golpe conectado por 5 de daño
>> ¡El enemigo contraataca por 12 puntos!
=== NUEVO TURNO ===
Leonidas (HP: 88) vs Enemigo (HP: 85) | Pociones: 3 ...
"""

nombreGladiador = input("Ingrese el nombre del Gladiador: ")
while not nombreGladiador.isalpha():
    print("Error: Solo se permiten letras.")
    nombreGladiador = input("Ingrese el nombre del Gladiador nuevamente: ")
    
vidaGladiador = 100
vidaEnemigo = 100
PocionesDeVida = 3
AtaquePesado = 15
DañoBaseEnemigo = 12
turnoGladiador = True   

while vidaGladiador > 0 and vidaEnemigo > 0:
    print(f"{nombreGladiador} (HP: {vidaGladiador}) vs Enemigo (HP: {vidaEnemigo}) | Pociones: {PocionesDeVida}")
    print("Elige acción:\n1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")
    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número válido.")
        opcion = input("Opción: ")
    opcion = int(opcion)
    
    if opcion == 1:
        dañoFinal = AtaquePesado * 1.5 if vidaEnemigo < 20 else AtaquePesado
        vidaEnemigo -= dañoFinal
        print(f"¡Atacaste al enemigo por {dañoFinal:.2f} puntos de daño!")
    elif opcion == 2:
        print("¡Inicias una ráfaga de golpes!")
        for _ in range(3):
            vidaEnemigo -= 5
            print(" > Golpe conectado por 5 de daño")
    elif opcion == 3:
        if PocionesDeVida > 0:
            vidaGladiador += 30
            PocionesDeVida -= 1
            print("¡Usaste una poción y recuperaste vida!")
        else:
            print("¡No quedan pociones! Pierdes el turno.")
    
    if vidaEnemigo > 0:
        vidaGladiador -= DañoBaseEnemigo
        print(f"¡El enemigo te atacó por {DañoBaseEnemigo} puntos de daño!")
    print("=== NUEVO TURNO ===")    
if vidaGladiador > 0:
    print(f"¡VICTORIA! {nombreGladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.") 

