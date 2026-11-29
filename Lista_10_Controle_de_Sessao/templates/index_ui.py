import streamlit as st
from service.service import Service
from templates.manter_cliente_ui import ManterClienteUI
from templates.manter_categoria_ui import ManterCategoriaUI
from templates.manter_produto_ui import ManterProdutoUI
from templates.reajustar_produto_ui import ReajustarProdutoUI
from templates.cliente_ui import ClienteUI

class IndexUI:
    @staticmethod
    def Main():
        st.set_page_config(page_title="Comércio Eletrônico", page_icon="🛒", layout="wide")
        if "usuario" not in st.session_state:
            st.session_state.usuario = None
        if "carrinho" not in st.session_state:
            st.session_state.carrinho = []

        if st.session_state.usuario is None:
            IndexUI._visitante()
        else:
            IndexUI._autenticado()

    @staticmethod
    def _visitante():
        st.title("Sistema de Comércio Eletrônico")
        entrar, abrir = st.tabs(["Entrar no sistema", "Abrir conta"])

        with entrar:
            with st.form("login"):
                email = st.text_input("E-mail")
                senha = st.text_input("Senha", type="password")
                enviar = st.form_submit_button("Entrar")
                if enviar:
                    usuario = Service.autenticar(email, senha)
                    if usuario:
                        st.session_state.usuario = usuario
                        st.session_state.carrinho = []
                        st.rerun()
                    else:
                        st.error("E-mail ou senha inválidos.")

        with abrir:
            with st.form("abrir_conta"):
                nome = st.text_input("Nome completo")
                email_novo = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                senha_nova = st.text_input("Senha", type="password")
                confirmar = st.text_input("Confirmar senha", type="password")
                enviar = st.form_submit_button("Criar conta")
                if enviar:
                    if senha_nova != confirmar:
                        st.error("As senhas não conferem.")
                    elif len(senha_nova) < 4:
                        st.error("A senha deve ter pelo menos 4 caracteres.")
                    else:
                        try:
                            Service.abrir_conta(nome, email_novo, fone, senha_nova)
                            st.success("Conta criada. Agora você já pode entrar.")
                        except ValueError as erro:
                            st.error(str(erro))

    @staticmethod
    def _autenticado():
        usuario = st.session_state.usuario
        admin = usuario["perfil"] == "admin"
        st.sidebar.title("Comércio Eletrônico")
        st.sidebar.write(f"Olá, {usuario['nome']}!")
        st.sidebar.caption("Administrador" if admin else "Cliente")

        if admin:
            paginas = [
                "Início", "Manter clientes", "Manter categorias",
                "Manter produtos", "Reajustar preços", "Listar vendas"
            ]
        else:
            paginas = [
                "Início", "Listar produtos", "Visualizar carrinho", "Minhas compras"
            ]

        pagina = st.sidebar.selectbox("Menu", paginas)
        if st.sidebar.button("Sair do sistema"):
            st.session_state.usuario = None
            st.session_state.carrinho = []
            st.rerun()

        if pagina == "Início":
            st.title("Sistema de Comércio Eletrônico")
            st.write(f"Bem-vindo(a), {usuario['nome']}!")
        elif pagina == "Manter clientes" and admin:
            ManterClienteUI.Main()
        elif pagina == "Manter categorias" and admin:
            ManterCategoriaUI.Main()
        elif pagina == "Manter produtos" and admin:
            ManterProdutoUI.Main()
        elif pagina == "Reajustar preços" and admin:
            ReajustarProdutoUI.Main()
        elif pagina == "Listar vendas" and admin:
            ClienteUI.listar_vendas()
        elif pagina == "Listar produtos" and not admin:
            ClienteUI.listar_produtos()
        elif pagina == "Visualizar carrinho" and not admin:
            ClienteUI.visualizar_carrinho()
        elif pagina == "Minhas compras" and not admin:
            ClienteUI.minhas_compras()
