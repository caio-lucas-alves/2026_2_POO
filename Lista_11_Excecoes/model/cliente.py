class Cliente:
    def __init__(self, nome, email, fone, senha="", id=None, validar_senha=False):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self._validar_senha = validar_senha
        self.senha = senha

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        if valor is not None and int(valor) < 0:
            raise ValueError("O ID do cliente não pode ser negativo.")
        self.__id = int(valor) if valor is not None else None

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("O nome do cliente não pode ser vazio.")
        self.__nome = str(valor).strip()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("O e-mail do cliente não pode ser vazio.")
        self.__email = str(valor).strip()

    @property
    def fone(self):
        return self.__fone

    @fone.setter
    def fone(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("O telefone do cliente não pode ser vazio.")
        self.__fone = str(valor).strip()

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, valor):
        if getattr(self, "_validar_senha", False) and (valor is None or not str(valor).strip()):
            raise ValueError("A senha do cliente não pode ser vazia.")
        self.__senha = str(valor) if valor is not None else ""
