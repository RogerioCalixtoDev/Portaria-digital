"""Regras de negócio do controle de encomendas."""
from datetime import datetime
from repositorio import ARQUIVO, carregar, salvar


def agora():
    return datetime.now().strftime('%d/%m/%Y %H:%M:%S')


def cadastrar(morador, residencia, transportadora, informada, recebida, arquivo=ARQUIVO):
    campos = [morador.strip(), residencia.strip(), transportadora.strip()]
    if not all(campos):
        raise ValueError('Preencha todos os campos de texto.')
    if recebida <= 0 or (informada is not None and informada <= 0):
        raise ValueError('As quantidades devem ser maiores que zero.')
    registros = carregar(arquivo)
    registro = {
        'id': max((r['id'] for r in registros), default=0) + 1,
        'morador': campos[0], 'residencia': campos[1],
        'transportadora': campos[2], 'informada': informada,
        'recebida': recebida, 'entrada': agora(),
        'status': 'Pendente', 'retirada': None, 'recebedor': None,
    }
    registros.append(registro)
    salvar(registros, arquivo)
    return registro


def listar(arquivo=ARQUIVO):
    return carregar(arquivo)


def consultar(residencia, arquivo=ARQUIVO):
    return [r for r in carregar(arquivo)
            if r['residencia'].casefold() == residencia.strip().casefold()]


def confirmar_retirada(codigo, recebedor, arquivo=ARQUIVO):
    if not recebedor.strip():
        raise ValueError('Informe o nome de quem retirou.')
    registros = carregar(arquivo)
    for registro in registros:
        if registro['id'] == codigo:
            if registro['status'] == 'Retirada':
                raise ValueError('Encomenda já retirada.')
            registro['status'] = 'Retirada'
            registro['retirada'] = agora()
            registro['recebedor'] = recebedor.strip()
            salvar(registros, arquivo)
            return registro
    raise ValueError('Código não encontrado.')


def divergencia(registro):
    if registro['informada'] is None:
        return 'Não informada'
    diferenca = registro['recebida'] - registro['informada']
    if diferenca == 0:
        return 'Sem divergência'
    if diferenca < 0:
        return f'Faltam {abs(diferenca)} volume(s) em relação ao informado'
    return f'{diferenca} volume(s) a mais que o informado'
