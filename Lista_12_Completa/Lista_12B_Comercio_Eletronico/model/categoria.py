class Categoria:
    def __init__(self, descricao, id=None):
        self.id = id
        self.descricao = descricao

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        if valor is not None and int(valor) < 0:
            raise ValueError("O ID da categoria não pode ser negativo.")
        self.__id = int(valor) if valor is not None else None

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("A descrição da categoria não pode ser vazia.")
        self.__descricao = str(valor).strip()
