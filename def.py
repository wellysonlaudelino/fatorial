def validor (num):
    '''
    Docstring para validador:

    def que valida se o numero é positivo ou negativo.

    :param num: Numero passado no Main, parametro da função do validador
    
    '''
    if num < 0:
        return False
    else:
        return True

def fatorial (num):
    '''
    Docstring para fatorial:

    def que calcula o fatorial de um numero "num" inteiro.

    :param num: Numero passado no Main, parametro da função do fatorial

    '''
    x = 1
    if not validor(num):
        return 'Fatorial não existe para numeros negativos'
    while (num > 1):
        x *= num
        num -= 1
    return (x)

#main
numero = int(input('digite um numero inteiro: '))
print(f'{numero}! = {fatorial(numero)}')
