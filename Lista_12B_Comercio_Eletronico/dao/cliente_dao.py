from dao.base_dao import BaseDAO
from model.cliente import Cliente

class ClienteDAO(BaseDAO):
    _tabela = "cliente"
    _ordem_padrao = "nome"

    @classmethod
    def _instanciar(cls, r):
        return Cliente(r["nome"], r["email"], r["fone"], r["senha"], r["id"])

    @classmethod
    def _dados_inserir(cls, cliente):
        return (
            "INSERT INTO cliente (nome, email, fone, senha) VALUES (?, ?, ?, ?)",
            (cliente.nome, cliente.email, cliente.fone, cliente.senha)
        )

    @classmethod
    def _dados_atualizar(cls, cliente):
        return (
            "UPDATE cliente SET nome = ?, email = ?, fone = ? WHERE id = ?",
            (cliente.nome, cliente.email, cliente.fone, cliente.id)
        )

    @classmethod
    def buscar_email(cls, email):
        r = cls._consultar_um(
            "SELECT * FROM cliente WHERE email = ? COLLATE NOCASE",
            (email.strip(),)
        )
        return cls._instanciar(r) if r is not None else None

    @classmethod
    def possui_vendas(cls, id):
        return cls._contar(
            "SELECT COUNT(*) FROM venda WHERE idCliente = ?",
            (id,)
        ) > 0
