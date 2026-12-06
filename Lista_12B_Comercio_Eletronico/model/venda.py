from datetime import datetime

class Venda:
    def __init__(self, idCliente, data=None, total=0.0, id=None):
        self.id = id
        self.idCliente = idCliente
        self.data = data if data is not None else datetime.now()
        self.total = total

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        if valor is not None and int(valor) < 0:
            raise ValueError("O ID da venda não pode ser negativo.")
        self.__id = int(valor) if valor is not None else None

    @property
    def idCliente(self):
        return self.__idCliente

    @idCliente.setter
    def idCliente(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValueError("O cliente da venda é obrigatório.")
        self.__idCliente = int(valor)

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, valor):
        if isinstance(valor, str):
            try:
                dt = datetime.strptime(valor, "%d/%m/%Y %H:%M:%S")
            except ValueError:
                raise ValueError("Formato de data inválido para a venda.")
        elif isinstance(valor, datetime):
            dt = valor
        else:
            raise ValueError("Data da venda inválida.")
        if dt > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = dt

    @property
    def total(self):
        return self.__total

    @total.setter
    def total(self, valor):
        total_float = float(valor)
        if total_float < 0:
            raise ValueError("O total da venda não pode ser negativo.")
        self.__total = total_float
