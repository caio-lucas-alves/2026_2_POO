class Produto:
    def __init__(self, descricao, preco, estoque, idCategoria, id=None):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.idCategoria = idCategoria

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        if valor is not None and int(valor) < 0:
            raise ValueError("O ID do produto não pode ser negativo.")
        self.__id = int(valor) if valor is not None else None

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("A descrição do produto não pode ser vazia.")
        self.__descricao = str(valor).strip()

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        try:
            preco_float = float(valor)
        except (TypeError, ValueError):
            raise ValueError("O preço do produto deve ser um número válido.")
        if preco_float <= 0:
            raise ValueError("O preço do produto deve ser maior que zero.")
        self.__preco = preco_float

    @property
    def estoque(self):
        return self.__estoque

    @estoque.setter
    def estoque(self, valor):
        try:
            estoque_int = int(valor)
        except (TypeError, ValueError):
            raise ValueError("O estoque do produto deve ser um número inteiro.")
        if estoque_int < 0:
            raise ValueError("O estoque do produto não pode ser negativo.")
        self.__estoque = estoque_int

    @property
    def idCategoria(self):
        return self.__idCategoria

    @idCategoria.setter
    def idCategoria(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValueError("A categoria do produto é obrigatória.")
        self.__idCategoria = int(valor)
