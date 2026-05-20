while True:
    print("1. suma")
    print("2. resta")
    print("3. multiplica")
    print("4. division")
    print("5. exit")
    opcion = input("elige una opcion: ")
    if opcion == "1":
        a = int(input("elige el valor del primer numero: "))
        b = int(input("elige el valor del segundo nummero el cual sumara al primer numero: "))
        print(a+b)
    elif opcion == "2":
        a = int(input("elige el valor del primer numero: "))
        b = int(input("elige el valor del segundo numero el cual restara el primer numero: "))
        print(a-b)
    elif opcion == "3":
        a = int(input("elige el valor del primer numero: "))
        b = int(input("elige el valor del segundo numero el cual multiplicara el primer numero: "))
        print(a*b)
    elif opcion == "4":
        a = int(input("elige el valor del primer numero: "))
        b = int(input("elige el valor del segundo numero el cual dividira el primer numero: "))
        print(a/b)
        if b == 0:
            print("no se puede dividir entre cero")
    elif opcion == "5":
        print("saliendo del programa")
        break

    else:
        print("reintroduzca su opcion")