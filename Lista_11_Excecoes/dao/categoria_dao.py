from dao.database import conectar
from model.categoria import Categoria

class CategoriaDAO:
    @staticmethod
    def inserir(categoria):
        with conectar() as conexao:
            cursor = conexao.execute(
                "INSERT INTO categoria (descricao) VALUES (?)",
                (categoria.descricao,)
            )
            categoria.id = cursor.lastrowid
            conexao.commit()
            return categoria.id

    @staticmethod
    def listar():
        with conectar() as conexao:
            registros = conexao.execute(
                "SELECT id, descricao FROM categoria ORDER BY descricao"
            ).fetchall()
            return [Categoria(r["descricao"], r["id"]) for r in registros]

    @staticmethod
    def listar_id(id):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT id, descricao FROM categoria WHERE id = ?", (id,)
            ).fetchone()
            if r is None:
                return None
            return Categoria(r["descricao"], r["id"])

    @staticmethod
    def buscar_descricao(descricao):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT id, descricao FROM categoria WHERE descricao = ? COLLATE NOCASE",
                (descricao.strip(),)
            ).fetchone()
            if r is None:
                return None
            return Categoria(r["descricao"], r["id"])

    @staticmethod
    def possui_produtos(id):
        with conectar() as conexao:
            r = conexao.execute(
                "SELECT COUNT(*) AS total FROM produto WHERE idCategoria = ?",
                (id,)
            ).fetchone()
            return r["total"] > 0

    @staticmethod
    def atualizar(categoria):
        with conectar() as conexao:
            cursor = conexao.execute(
                "UPDATE categoria SET descricao = ? WHERE id = ?",
                (categoria.descricao, categoria.id)
            )
            conexao.commit()
            return cursor.rowcount > 0

    @staticmethod
    def excluir(id):
        with conectar() as conexao:
            cursor = conexao.execute("DELETE FROM categoria WHERE id = ?", (id,))
            conexao.commit()
            return cursor.rowcount > 0
