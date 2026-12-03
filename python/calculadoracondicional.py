from click import option


print("===========================================================")
print("=============mi calculadora de la marca verity=============")
print("===========================================================")

while True:
    print("")
    print("elije la operacion que quieras")
    print("a.sumar")
    print("b.restar")
    print("c.multiplicacion")
    print("d.divicion")
    print("e.potencia")
    print("f.radicacion")
    print("g.adiosito falsity")
    print("------------------------------")

    option =input("elige una opsion: ")

    if (option =="a"):
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1) 
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)

    elif (option =="b"):
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la diferencia es:",num1-num2)

    elif option == "c":
        num1 = input("ingresa el primer numero:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:  ")
        num2 = int(num2)
        print("el resultado de la multiplicacion es:",num1*num2)

    elif option == "d":
        num1 = input("ingresa el primer numero:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:  ")
        num2 = int(num2)
        print("el resultado de la divicion es:",num1/num2)
    
    elif option == "e":
        num1 = input("ingresa el primer numero:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:  ")
        num2 = int(num2)
        print("el resultado de la divicion es:",num1**num2)

    elif option == "f":
        num1 = input("ingresa el primer numero:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:  ")
        num2 = int(num2)
        print("el resultado de la divicion es:",num1**(1/num2))

    elif option == "g":
        print("grasias por usar mi calculadora de la marca verity (:")
        break

    else:
        print("fallaste jajajajajajajajajajajjajajajajajajajajajaja")
        
print("===================================================")
print("==================adiosito falsity=================")
print("===================================================")
        