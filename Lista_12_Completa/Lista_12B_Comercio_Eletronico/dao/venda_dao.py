from dao.base_dao import BaseDAO
from dao.database import conectar
from model.venda import Venda
from model.venda_item import VendaItem

class VendaDAO(BaseDAO):
    _tabela = "venda"
    _ordem_padrao = "id DESC"

    @classmethod
    def _instanciar(cls, r):
        return Venda(r["idCliente"], r["data"], r["total"], r["id"])

    @classmethod
    def _dados_inserir(cls, venda):
        return (
            "INSERT INTO venda (idCliente, data, total) VALUES (?, ?, ?)",
            (venda.idCliente, venda.data.strftime("%d/%m/%Y %H:%M:%S"), venda.total)
        )

    @classmethod
    def _dados_atualizar(cls, venda):
        return (
            "UPDATE venda SET idCliente = ?, data = ?, total = ? WHERE id = ?",
            (venda.idCliente, venda.data.strftime("%d/%m/%Y %H:%M:%S"), venda.total, venda.id)
        )

    @classmethod
    def comprar(cls, id_cliente, itens):
        with conectar() as conexao:
            total = 0.0
            itens_validados = []
            for item in itens:
                registro = conexao.execute(
                    "SELECT id, descricao, preco, estoque FROM produto WHERE id = ?",
                    (item["idProduto"],)
                ).fetchone()
                if registro is None:
                    raise ValueError("Um produto do carrinho não está mais disponível.")
                if registro["estoque"] < int(item["quantidade"]):
                    raise ValueError(f"Estoque insuficiente para {registro['descricao']}.")
                venda_item = VendaItem(
                    None,
                    registro["id"],
                    registro["descricao"],
                    int(item["quantidade"]),
                    float(registro["preco"])
                )
                itens_validados.append(venda_item)
                total += venda_item.subtotal

            venda = Venda(id_cliente, total=round(total, 2))
            sql_venda, params_venda = cls._dados_inserir(venda)
            cursor = conexao.execute(sql_venda, params_venda)
            id_venda = cursor.lastrowid

            for venda_item in itens_validados:
                venda_item.idVenda = id_venda
                conexao.execute(
                    '''INSERT INTO venda_item
                       (idVenda, idProduto, descricaoProduto, quantidade, precoUnitario, subtotal)
                       VALUES (?, ?, ?, ?, ?, ?)''',
                    (venda_item.idVenda, venda_item.idProduto, venda_item.descricaoProduto,
                     venda_item.quantidade, venda_item.precoUnitario, venda_item.subtotal)
                )
                conexao.execute(
                    "UPDATE produto SET estoque = estoque - ? WHERE id = ?",
                    (venda_item.quantidade, venda_item.idProduto)
                )
            conexao.commit()
            return id_venda

    @classmethod
    def listar_por_cliente(cls, id_cliente):
        vendas = cls._consultar_todos(
            "SELECT id, idCliente, data, total FROM venda WHERE idCliente = ? ORDER BY id DESC",
            (id_cliente,)
        )
        resultado = []
        for venda in vendas:
            itens = cls._consultar_todos(
                '''SELECT descricaoProduto, quantidade, precoUnitario, subtotal
                   FROM venda_item WHERE idVenda = ?''',
                (venda["id"],)
            )
            resultado.append({"venda": dict(venda), "itens": [dict(i) for i in itens]})
        return resultado

    @classmethod
    def listar_todas(cls):
        vendas = cls._consultar_todos(
            '''SELECT venda.id, venda.data, venda.total, cliente.nome, cliente.email
               FROM venda JOIN cliente ON cliente.id = venda.idCliente
               ORDER BY venda.id DESC'''
        )
        resultado = []
        for venda in vendas:
            itens = cls._consultar_todos(
                '''SELECT descricaoProduto, quantidade, precoUnitario, subtotal
                   FROM venda_item WHERE idVenda = ?''',
                (venda["id"],)
            )
            resultado.append({"venda": dict(venda), "itens": [dict(i) for i in itens]})
        return resultado
