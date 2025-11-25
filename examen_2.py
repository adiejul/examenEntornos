try:
    num= int(input("Indroduzca un numero entero positivo: "))
    cont = 0.0
    i = 2
    
    if num%2 ==0:
       
        for i in range(1, num):
            i += 2
            cont += 1
        print(f"Hay un total de {cont} numeros pares entre 1 y {num}")
        
    else:
        for i in range(1, num):
            i += 2
            cont +=1
            print(f"Hay un total de {cont} numeros pares entre 1 y {num}")
    
    
       
    
except ValueError:
    print("ERROR: introduzca un valor válido")