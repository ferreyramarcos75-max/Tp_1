secret = 8 
intentos = 3

while intentos > 0:

    num = int (print("Introduce un numero (1-20): "))
    
    if num == secret:
        print("CORRECTO")
        break

    elif num < secret:
        print ("mas alto")

    else:
        print ("numero mas bajo")

        intentos -=1
        print ("intentos restantes: ", intentos)

        if intentos == 0:
            print("PERDISTEE LOCO, EL NUMERO ERA: ", secret)


