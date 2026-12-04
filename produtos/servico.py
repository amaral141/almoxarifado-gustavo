# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Entrada de estoque: só quem movimenta o estoque
def entrada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    # o entrada() do Almoxarifado devolve False se o produto não existe
    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    return repo.buscar(codigo).listar_produtos()


# Saída de estoque: confere permissão, produto e saldo
def saida(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")

    # o saida() do Produto devolve False quando falta saldo
    if not produto.saida(qtd):
        raise recusado("Saldo insuficiente: há " + str(produto.quantidade) + " em estoque.")

    return produto.listar_produtos()