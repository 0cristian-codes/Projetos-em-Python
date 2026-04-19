print('==== CONTROLE DE GASTOS ====')
print('')
gastos = []
while True:
    print(' [ 1 ]  Adicionar gastos ')
    print(' [ 2 ]  Verificar gastos ')
    print(' [ 3 ]  Sair ')
    print('')
    opcao = int(input('Digite a opção que deseja: '))
    print('')
    if opcao == 1:
        categoria = str(input('Categoria: '))
        descricao = str(input('Descrição: '))
        valor = float(input('Valor: R$'))
        gasto = {
            'categoria': categoria,
            'descrição': descricao,
            'valor': valor
        }
        gastos.append(gasto)
        print('\nGasto adicionado com sucesso!')
        print('')
    elif opcao == 2:
        print('\n---- LISTA DE GASTOS ----')
        print('')
        total = 0
        for gasto in gastos:
            print('Categoria: {}'.format(gasto['categoria']))
            print('Descrição: {}'.format(gasto['descrição']))
            print('Valor: R${}'.format(gasto['valor']))
            print('-'*20)
            total += gasto["valor"]
        print('TOTAL dos gastos: R${}'.format(total))
        print('')
    else:
        print('Encerrando o programa...')
        break
