from dao.database import conectar
from model.cliente import Cliente

class ClienteDAO:
    @staticmethod
    def inserir(cliente):
        with conectar() as conexao:
            cursor = conexao.execute(
                "INSERT INTO cliente (nome, email, fone, senha) VALUES (?, ?, ?, ?)",
                (cliente.nome, cliente.email, cliente.fone, cliente.senha)
            )
            cliente.id = cursor.lastrowid
            conexao.commit()
            return cliente.id

    @staticmethod
    def listar():
        with conectar() as conexao:
            registros = conexao.execute(
                "SELECT id, nome, email, fone, senha FROM cliente ORDER BY nome"
            ).fetchall()
            return [Cliente(r["nome"], r["email"], r["fone"], r["senha"], r["id"]) for r in registros]

    @staticmethod
    def listar_id(id):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT id, nome, email, fone, senha FROM cliente WHERE id = ?", (id,)
            ).fetchone()
            if r is None:
                return None
            return Cliente(r["nome"], r["email"], r["fone"], r["senha"], r["id"])

    @staticmethod
    def buscar_email(email):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT id, nome, email, fone, senha FROM cliente WHERE email = ? COLLATE NOCASE",
                (email.strip(),)
            ).fetchone()
            if r is None:
                return None
            return Cliente(r["nome"], r["email"], r["fone"], r["senha"], r["id"])

    @staticmethod
    def possui_vendas(id):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT COUNT(*) AS total FROM venda WHERE idCliente = ?",
                (id,)
            ).fetchone()
            return r["total"] > 0

    @staticmethod
    def atualizar(cliente):
        with conectar() as conexao:
            cursor = conexao.execute(
                "UPDATE cliente SET nome = ?, email = ?, fone = ? WHERE id = ?",
                (cliente.nome, cliente.email, cliente.fone, cliente.id)
            )
            conexao.commit()
            return cursor.rowcount > 0

    @staticmethod
    def excluir(id):
        with conectar() as conexao:
            cursor = conexao.execute("DELETE FROM cliente WHERE id = ?", (id,))
            conexao.commit()
            return cursor.rowcount > 0
