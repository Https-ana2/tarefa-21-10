def calculadora():

    valor1 = float(input("Digite o valor 1: "))
    operador = input('Informe a operação desejada (+,-,/,*): ')
    valor2 = float(input("Digite o valor 2: "))

    
    if operador == "+":

        resultado = valor1 + valor2
        return (f'{valor1} {operador} {valor2} = {resultado: .2f}')
    
    elif operador == "-":

        resultado = valor1 - valor2
        return (f'{valor1} {operador} {valor2} = {resultado: .2f}')
    
    elif operador == "*":

        resultado = valor1 * valor2
        return (f'{valor1} {operador} {valor2} = {resultado: .2f}')
        
    elif operador == "/":

        if valor2 == 0:
            print('Não é possivel dividir por zero.')
        else:
            resultado = valor1 / valor2
            return (f'{valor1} {operador} {valor2} = {resultado: .2f}')
        
    else:

        print('Operação não reconhecida.')

print(calculadora())
