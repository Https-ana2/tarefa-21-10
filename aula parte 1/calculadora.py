def calculadora():

    valor1 = int(input("Digite o valor 1: "))
    operador = input('Informe a operação desejada (+,-,/,*): ')
    valor2 = int(input("Digite o valor 2: "))

    if operador == "+":

        resultado = valor1 + valor2
        return resultado
    
    elif operador == "-":

        resultado = valor1 - valor2
        return resultado
    
    elif operador == "*":

        resultado = valor1 * valor2
        return resultado
    
    elif operador == "/":

        if valor2 == 0:
            print('Não é possivel dividir por zero.')
        else:
            resultado = valor1 / valor2
            return resultado
        
    else:

        print('Operação não reconhecida.')

    

print(calculadora())
