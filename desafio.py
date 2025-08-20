try:
    name_check = False
    salary_check = False
    bonus_check = False

    while not name_check:
        nome = input('Digite seu nome: ')

        if nome.isdigit():
            print('Nome invalido')
            # exit()
        elif len(nome) == 0:
            print('Voce nao digitou nada')
            # exit()
        elif nome.isspace():
            print('Voce digitou so espaco')
            # exit()
        else:
            name_check = True

    while not salary_check:
        salario = float(input('Digite seu salario: '))

        if salario < 1:
            print('Voce digitou um valor invalido')
            # exit()
        else:
            salary_check = True

    while not bonus_check:
        bonus = float(input('Digite seu bonus: '))

        if bonus < 0:
            print('Voce digitou um valor invalido')
            # exit()
        else:
            bonus_check = True

    calculo = 1000+salario*bonus

    print(calculo)

except ValueError:
    print('Parece que voce inseriu um valor nao valido')