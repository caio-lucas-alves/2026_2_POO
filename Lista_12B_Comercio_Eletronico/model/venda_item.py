class VendaItem:
    def __init__(self, idVenda, idProduto, descricaoProduto, quantidade, precoUnitario, id=None):
        self.id = id
        self.idVenda = idVenda
        self.idProduto = idProduto
        self.descricaoProduto = descricaoProduto
        self.quantidade = quantidade
        self.precoUnitario = precoUnitario

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        if valor is not None and int(valor) < 0:
            raise ValueError("O ID do item da venda não pode ser negativo.")
        self.__id = int(valor) if valor is not None else None

    @property
    def idVenda(self):
        return self.__idVenda

    @idVenda.setter
    def idVenda(self, valor):
        if valor is not None and int(valor) <= 0:
            raise ValueError("A venda do item é inválida.")
        self.__idVenda = int(valor) if valor is not None else None

    @property
    def idProduto(self):
        return self.__idProduto

    @idProduto.setter
    def idProduto(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValueError("O produto do item é obrigatório.")
        self.__idProduto = int(valor)

    @property
    def descricaoProduto(self):
        return self.__descricaoProduto

    @descricaoProduto.setter
    def descricaoProduto(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("A descrição do produto no item não pode ser vazia.")
        self.__descricaoProduto = str(valor).strip()

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, valor):
        qtd = int(valor)
        if qtd <= 0:
            raise ValueError("A quantidade do item deve ser maior que zero.")
        self.__quantidade = qtd

    @property
    def precoUnitario(self):
        return self.__precoUnitario

    @precoUnitario.setter
    def precoUnitario(self, valor):
        preco = float(valor)
        if preco < 0:
            raise ValueError("O preço unitário do item não pode ser negativo.")
        self.__precoUnitario = preco

    @property
    def subtotal(self):
        return round(self.quantidade * self.precoUnitario, 2)
