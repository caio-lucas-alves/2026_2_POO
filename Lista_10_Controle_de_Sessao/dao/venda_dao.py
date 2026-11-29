from datetime import datetime
from dao.database import conectar

class VendaDAO:
    @staticmethod
    def comprar(id_cliente, itens):
        with conectar() as conexao:
            total = 0.0
            for item in itens:
                registro = conexao.execute(
                    "SELECT id, descricao, preco, estoque FROM produto WHERE id = ?",
                    (item["idProduto"],)
                ).fetchone()
                if registro is None:
                    raise ValueError("Um produto do carrinho não está mais disponível.")
                if registro["estoque"] < item["quantidade"]:
                    raise ValueError(f"Estoque insuficiente para {registro['descricao']}.")
                item["descricao"] = registro["descricao"]
                item["preco"] = float(registro["preco"])
                item["subtotal"] = round(item["preco"] * item["quantidade"], 2)
                total += item["subtotal"]

            cursor = conexao.execute(
                "INSERT INTO venda (idCliente, data, total) VALUES (?, ?, ?)",
                (id_cliente, datetime.now().strftime("%d/%m/%Y %H:%M:%S"), round(total, 2))
            )
            id_venda = cursor.lastrowid

            for item in itens:
                conexao.execute(
                    """INSERT INTO venda_item
                       (idVenda, idProduto, descricaoProduto, quantidade, precoUnitario, subtotal)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (id_venda, item["idProduto"], item["descricao"], item["quantidade"],
                     item["preco"], item["subtotal"])
                )
                conexao.execute(
                    "UPDATE produto SET estoque = estoque - ? WHERE id = ?",
                    (item["quantidade"], item["idProduto"])
                )
            return id_venda

    @staticmethod
    def listar_por_cliente(id_cliente):
        with conectar() as conexao:
            vendas = conexao.execute(
                "SELECT id, idCliente, data, total FROM venda WHERE idCliente = ? ORDER BY id DESC",
                (id_cliente,)
            ).fetchall()
            resultado = []
            for venda in vendas:
                itens = conexao.execute(
                    """SELECT descricaoProduto, quantidade, precoUnitario, subtotal
                       FROM venda_item WHERE idVenda = ?""",
                    (venda["id"],)
                ).fetchall()
                resultado.append({"venda": dict(venda), "itens": [dict(i) for i in itens]})
            return resultado

    @staticmethod
    def listar_todas():
        with conectar() as conexao:
            vendas = conexao.execute(
                """SELECT venda.id, venda.data, venda.total, cliente.nome, cliente.email
                   FROM venda JOIN cliente ON cliente.id = venda.idCliente
                   ORDER BY venda.id DESC"""
            ).fetchall()
            resultado = []
            for venda in vendas:
                itens = conexao.execute(
                    """SELECT descricaoProduto, quantidade, precoUnitario, subtotal
                       FROM venda_item WHERE idVenda = ?""",
                    (venda["id"],)
                ).fetchall()
                resultado.append({"venda": dict(venda), "itens": [dict(i) for i in itens]})
            return resultado
