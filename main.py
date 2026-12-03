"""Interface do sistema Portaria Digital."""
from encomendas import cadastrar, consultar, listar, confirmar_retirada, divergencia


def mostrar(registros):
    if not registros:
        print('\nNenhum registro encontrado.')
    for r in registros:
        informada = r['informada'] if r['informada'] is not None else 'Não informada'
        print(f"\nCódigo: {r['id']} | {r['status']}")
        print(f"Morador: {r['morador']} | Residência: {r['residencia']}")
        print(f"Transportadora: {r['transportadora']}")
        print(f"Volumes informados: {informada} | Recebidos: {r['recebida']}")
        print(f"Conferência: {divergencia(r)}")
        print(f"Entrada: {r['entrada']}")
        if r['retirada']:
            print(f"Retirada: {r['retirada']} por {r['recebedor']}")
        print('-' * 45)


def menu():
    while True:
        print('\n' + '=' * 45)
        print('          PORTARIA DIGITAL')
        print('=' * 45)
        print('1 - Cadastrar encomenda')
        print('2 - Consultar por residência')
        print('3 - Listar todas as encomendas')
        print('4 - Confirmar retirada')
        print('5 - Listar encomendas pendentes')
        print('0 - Sair')
        opcao = input('Escolha uma opção: ').strip()
        try:
            if opcao == '1':
                morador = input('Nome do morador: ')
                residencia = input('Casa/apartamento: ')
                transportadora = input('Transportadora: ')
                informado = input('Volumes informados (Enter se não souber): ').strip()
                informada = int(informado) if informado else None
                recebida = int(input('Volumes realmente recebidos: '))
                registro = cadastrar(morador, residencia, transportadora, informada, recebida)
                print('Encomenda cadastrada com sucesso!')
                mostrar([registro])
            elif opcao == '2':
                mostrar(consultar(input('Casa/apartamento: ')))
            elif opcao == '3':
                mostrar(listar())
            elif opcao == '4':
                codigo = int(input('Código da encomenda: '))
                recebedor = input('Nome de quem retirou todos os volumes do registro: ')
                mostrar([confirmar_retirada(codigo, recebedor)])
                print('Retirada confirmada!')
            elif opcao == '5':
                mostrar([r for r in listar() if r['status'] == 'Pendente'])
            elif opcao == '0':
                print('Sistema encerrado.')
                break
            else:
                print('Opção inválida.')
        except ValueError as erro:
            print(f'Entrada ou operação inválida: {erro}')
        except OSError as erro:
            print(f'Não foi possível acessar os dados: {erro}')


if __name__ == '__main__':
    menu()
