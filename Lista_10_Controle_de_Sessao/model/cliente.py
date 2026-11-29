class Cliente:
    def __init__(self, nome, email, fone, senha="", id=None):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self.senha = senha
