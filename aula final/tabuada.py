def tabuada():

    valor = int(input('Digite o valor a ser multiplicado: '))

    for i in range(1 , 11):
        print(f'{valor} x {i} = {valor*i}')

print(tabuada())