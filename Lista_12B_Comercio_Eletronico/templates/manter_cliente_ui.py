import streamlit as st
import pandas as pd
from service.service import Service

class ManterClienteUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de clientes")
        abas = st.tabs(["Inserir", "Listar", "Atualizar", "Excluir"])

        with abas[0]:
            with st.form("inserir_cliente"):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                senha = st.text_input("Senha inicial", type="password")
                enviar = st.form_submit_button("Cadastrar cliente")
                if enviar:
                    try:
                        Service.cliente_inserir(nome, email, fone, senha)
                        st.success("Cliente cadastrado com sucesso.")
                    except ValueError as erro:
                        st.error(str(erro))

        with abas[1]:
            clientes = Service.cliente_listar()
            if clientes:
                st.dataframe(pd.DataFrame([
                    {"ID": c.id, "Nome": c.nome, "E-mail": c.email, "Telefone": c.fone}
                    for c in clientes
                ]), use_container_width=True, hide_index=True)
            else:
                st.info("Não existem clientes cadastrados.")

        with abas[2]:
            clientes = Service.cliente_listar()
            if clientes:
                opcoes = {f"{c.id} - {c.nome}": c.id for c in clientes}
                selecionado = st.selectbox("Cliente", list(opcoes), key="cliente_atualizar")
                cliente = Service.cliente_listar_id(opcoes[selecionado])
                with st.form("atualizar_cliente"):
                    nome = st.text_input("Nome", value=cliente.nome)
                    email = st.text_input("E-mail", value=cliente.email)
                    fone = st.text_input("Telefone", value=cliente.fone)
                    enviar = st.form_submit_button("Salvar alterações")
                    if enviar:
                        try:
                            Service.cliente_atualizar(cliente.id, nome, email, fone)
                            st.success("Cliente atualizado com sucesso.")
                        except ValueError as erro:
                            st.error(str(erro))
            else:
                st.info("Não existem clientes cadastrados.")

        with abas[3]:
            clientes = Service.cliente_listar()
            if clientes:
                opcoes = {f"{c.id} - {c.nome}": c.id for c in clientes}
                selecionado = st.selectbox("Cliente", list(opcoes), key="cliente_excluir")
                if st.button("Excluir cliente"):
                    try:
                        id_logado = st.session_state.usuario["id"] if st.session_state.get("usuario") else None
                        carrinho = st.session_state.get("carrinho", [])
                        Service.cliente_excluir(opcoes[selecionado], id_logado, carrinho)
                        st.success("Cliente excluído com sucesso.")
                    except ValueError as erro:
                        st.error(str(erro))
                    except Exception:
                        st.error("Não é possível excluir um cliente que possui compras ou carrinho.")
            else:
                st.info("Não existem clientes cadastrados.")
