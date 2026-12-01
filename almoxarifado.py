# almoxarifado.py — a classe Almoxarifado guarda os produtos de uma unidade

class Almoxarifado:
    # Construtor: o almoxarifado nasce com o nome da unidade e sem produtos
    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []

    # Guarda um objeto Produto no fim da lista
    def adicionar(self, produto):
        self.produtos.append(produto)

    # 1. Procura um produto pelo código
    # Devolve o objeto Produto, ou None se não achar
    def buscar(self, codigo):
        for p in self.produtos:          # olha produto por produto
            if p.codigo == codigo:       # achou o código certo
                return p
        return None                      # passou por todos e não achou

    # 2. Entrada de estoque
    # Devolve False se o produto não existe, True se deu certo
    def entrada(self, codigo, qtd):
        p = self.buscar(codigo)          # usa o buscar() para achar o produto
        if p is None:                    # não achou
            return False
        p.entrada(qtd)                   # chama a entrada() do Produto
        return True

    # 3. Saída de estoque
    # Devolve False se não existe ou se faltou estoque, True se tirou
    def saida(self, codigo, qtd):
        p = self.buscar(codigo)          # usa o buscar() para achar o produto
        if p is None:                    # não achou
            return False
        return p.saida(qtd)              # devolve o que o Produto responder

    # 4. Lista de dicionários, um para cada produto
    def listar(self):
        lista = []                       # começa a lista vazia
        for p in self.produtos:
            lista.append(p.listar_produtos())
        return lista

    # 5. Só os produtos que não estão OK (Repor ou Em falta)
    def solicitacao_compra(self):
        pedido = []
        for p in self.produtos:
            if p.situacao() != "OK":     # Repor ou Em falta
                pedido.append({
                    "codigo": p.codigo,
                    "nome": p.nome,
                    "situacao": p.situacao(),
                })
        return pedido

    # 6. Soma de quantidade x preço de todos os produtos
    def valor_estoque(self):
        total = 0                        # começa o total em zero
        for p in self.produtos:
            total = total + p.quantidade * p.preco
        return total

    # 7. O almoxarifado inteiro em um dicionário
    def para_dicionario(self):
        return {
            "unidade": self.unidade,
            "total_produtos": len(self.produtos),
            "produtos": self.listar(),
        }
