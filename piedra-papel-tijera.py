#Juego "Piedra, Papel y Tijeras"

nombre1= input ("¿Cómo se llamará el jugador 1?:  ")
nombre2 = input("¿Cómo se llamará el jugador 2?:  ")

seguir = "si"
ronda = 1

while seguir== "si":
     print("Ronda:", ronda)

     jugador1= input("¡Hola " + nombre1 + "! ¿Qué eliges? ¿Piedra, papel o tijeras?:").lower()
     jugador2= input ("¡Hola " + nombre2 + "! ¿Qué eliges? ¿Piedra, papel o tijeras?:").lower()
     print(nombre1, "eligió:", jugador1)
     print(nombre2, "elihió:", jugador2)
     
     condicion1= jugador1 == "piedra" and jugador2 == "tijeras"
     condicion2= jugador1 == "papel" and jugador2 == "piedra"
     condicion3= jugador1 == "tijeras" and jugador2 == "papel"
     
     if jugador1 == jugador2:
          print("Ha sido un empate!")
     elif(jugador1== "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
          print("Ha ganando: ", nombre1)
     else:
          print("Ha ganado: ", nombre2)
     seguir= input ("¿Quieren jugar otra vez? (si/no):  ").lower()

     ronda +=1

    