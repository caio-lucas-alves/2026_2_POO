from dao.base_dao import BaseDAO
from model.categoria import Categoria

class CategoriaDAO(BaseDAO):
    _tabela = "categoria"
    _ordem_padrao = "descricao"

    @classmethod
    def _instanciar(cls, r):
        return Categoria(r["descricao"], r["id"])

    @classmethod
    def _dados_inserir(cls, categoria):
        return (
            "INSERT INTO categoria (descricao) VALUES (?)",
            (categoria.descricao,)
        )

    @classmethod
    def _dados_atualizar(cls, categoria):
        return (
            "UPDATE categoria SET descricao = ? WHERE id = ?",
            (categoria.descricao, categoria.id)
        )

    @classmethod
    def buscar_descricao(cls, descricao):
        r = cls._consultar_um(
            "SELECT * FROM categoria WHERE descricao = ? COLLATE NOCASE",
            (descricao.strip(),)
        )
        return cls._instanciar(r) if r is not None else None

    @classmethod
    def possui_produtos(cls, id):
        return cls._contar(
            "SELECT COUNT(*) FROM produto WHERE idCategoria = ?",
            (id,)
        ) > 0
