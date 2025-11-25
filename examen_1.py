from pyfiglet import figlet_format
try: 
    num = 0
    num=int(input("Introduce un numero entero mayor a 0: "))

    while num != 0:
    
        if num > 0:
            print(figlet_format("num"))
            num=int(input("Introduce un numero entero mayor a 0: "))

        else:
            print(figlet_format("invalido"))
            num=int(input("Introduce un numero entero mayor a 0: "))
        
    if num ==0:
        print(figlet_format("Finalizado")) 
except ValueError:
    print("ERROR: introduzca un valor válido")    
   
