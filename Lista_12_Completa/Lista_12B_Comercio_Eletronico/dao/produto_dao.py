from dao.base_dao import BaseDAO
from model.produto import Produto

class ProdutoDAO(BaseDAO):
    _tabela = "produto"
    _ordem_padrao = "descricao"

    @classmethod
    def _instanciar(cls, r):
        return Produto(r["descricao"], r["preco"], r["estoque"], r["idCategoria"], r["id"])

    @classmethod
    def _dados_inserir(cls, produto):
        return (
            "INSERT INTO produto (descricao, preco, estoque, idCategoria) VALUES (?, ?, ?, ?)",
            (produto.descricao, produto.preco, produto.estoque, produto.idCategoria)
        )

    @classmethod
    def _dados_atualizar(cls, produto):
        return (
            "UPDATE produto SET descricao = ?, preco = ?, estoque = ?, idCategoria = ? WHERE id = ?",
            (produto.descricao, produto.preco, produto.estoque, produto.idCategoria, produto.id)
        )

    @classmethod
    def buscar_descricao(cls, descricao):
        r = cls._consultar_um(
            "SELECT * FROM produto WHERE descricao = ? COLLATE NOCASE",
            (descricao.strip(),)
        )
        return cls._instanciar(r) if r is not None else None

    @classmethod
    def possui_vendas(cls, id):
        return cls._contar(
            "SELECT COUNT(*) FROM venda_item WHERE idProduto = ?",
            (id,)
        ) > 0

    @classmethod
    def reajustar(cls, percentual):
        cls._executar(
            "UPDATE produto SET preco = ROUND(preco * (1 + ? / 100.0), 2)",
            (percentual,)
        )

    @classmethod
    def atualizar_estoque(cls, id, quantidade):
        return cls._executar(
            "UPDATE produto SET estoque = estoque - ? WHERE id = ? AND estoque >= ?",
            (quantidade, id, quantidade)
        ) > 0
