import streamlit as st
import pandas as pd
from service.service import Service

class ClienteUI:
    @staticmethod
    def listar_produtos():
        st.title("Produtos disponíveis")
        produtos = Service.produto_listar()
        categorias = {c.id: c.descricao for c in Service.categoria_listar()}
        if not produtos:
            st.info("Não existem produtos cadastrados.")
            return

        for produto in produtos:
            with st.container(border=True):
                col1, col2, col3 = st.columns([3, 1, 1])
                col1.subheader(produto.descricao)
                col1.caption(f"Categoria: {categorias.get(produto.idCategoria, 'Não encontrada')}")
                col2.write(f"R$ {produto.preco:.2f}")
                col2.caption(f"Estoque: {produto.estoque}")
                quantidade = col3.number_input(
                    "Quantidade", min_value=1, max_value=max(1, produto.estoque),
                    value=1, step=1, key=f"qtd_produto_{produto.id}",
                    disabled=produto.estoque <= 0
                )
                if produto.estoque <= 0:
                    col3.warning("Sem estoque")
                elif col3.button("Adicionar", key=f"adicionar_{produto.id}"):
                    existente = next(
                        (item for item in st.session_state.carrinho
                         if item["idProduto"] == produto.id), None
                    )
                    nova_qtd = quantidade + (existente["quantidade"] if existente else 0)
                    if nova_qtd > produto.estoque:
                        st.error("Quantidade maior que o estoque disponível.")
                    elif existente:
                        existente["quantidade"] = nova_qtd
                        st.success("Quantidade atualizada no carrinho.")
                    else:
                        st.session_state.carrinho.append(
                            {"idProduto": produto.id, "descricao": produto.descricao,
                             "preco": produto.preco, "quantidade": quantidade}
                        )
                        st.success("Produto adicionado ao carrinho.")

    @staticmethod
    def visualizar_carrinho():
        st.title("Meu carrinho")
        carrinho = st.session_state.carrinho
        if not carrinho:
            st.info("Seu carrinho está vazio.")
            return

        total = 0.0
        for indice, item in enumerate(carrinho):
            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
            col1.write(item["descricao"])
            col2.write(f"R$ {item['preco']:.2f}")
            nova_qtd = col3.number_input(
                "Quantidade", min_value=1, value=int(item["quantidade"]),
                step=1, key=f"carrinho_qtd_{item['idProduto']}"
            )
            item["quantidade"] = nova_qtd
            subtotal = item["preco"] * nova_qtd
            total += subtotal
            col4.write(f"R$ {subtotal:.2f}")
            if st.button("Remover", key=f"remover_{item['idProduto']}"):
                st.session_state.carrinho.pop(indice)
                st.rerun()

        st.subheader(f"Total: R$ {total:.2f}")
        if st.button("Comprar carrinho", type="primary"):
            try:
                Service.comprar_carrinho(st.session_state.usuario["id"], carrinho)
                st.session_state.carrinho = []
                st.success("Compra realizada com sucesso!")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def minhas_compras():
        st.title("Minhas compras")
        compras = Service.compras_cliente(st.session_state.usuario["id"])
        if not compras:
            st.info("Você ainda não realizou compras.")
            return
        for compra in compras:
            venda = compra["venda"]
            with st.expander(f"Pedido #{venda['id']} - {venda['data']} - R$ {venda['total']:.2f}"):
                st.dataframe(
                    pd.DataFrame(compra["itens"]),
                    use_container_width=True,
                    hide_index=True
                )

    @staticmethod
    def listar_vendas():
        st.title("Vendas realizadas")
        vendas = Service.vendas_listar()
        if not vendas:
            st.info("Ainda não existem vendas.")
            return
        for compra in vendas:
            venda = compra["venda"]
            with st.expander(
                f"Pedido #{venda['id']} - {venda['nome']} ({venda['email']}) - R$ {venda['total']:.2f}"
            ):
                st.write(f"Data: {venda['data']}")
                st.dataframe(
                    pd.DataFrame(compra["itens"]),
                    use_container_width=True,
                    hide_index=True
                )
