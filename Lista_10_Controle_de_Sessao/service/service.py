import hashlib
import hmac
from model.cliente import Cliente
from model.categoria import Categoria
from model.produto import Produto
from dao.cliente_dao import ClienteDAO
from dao.categoria_dao import CategoriaDAO
from dao.produto_dao import ProdutoDAO
from dao.venda_dao import VendaDAO

class Service:
    @staticmethod
    def _senha_hash(senha):
        return hashlib.sha256(senha.encode("utf-8")).hexdigest()

    @staticmethod
    def autenticar(email, senha):
        cliente = ClienteDAO.buscar_email(email)
        if cliente is None or not hmac.compare_digest(cliente.senha, Service._senha_hash(senha)):
            return None
        return {
            "id": cliente.id,
            "nome": cliente.nome,
            "email": cliente.email,
            "perfil": "admin" if cliente.email.lower() == "admin" else "cliente"
        }

    @staticmethod
    def abrir_conta(nome, email, fone, senha):
        if not all([nome.strip(), email.strip(), fone.strip(), senha]):
            raise ValueError("Preencha todos os campos.")
        if email.strip().lower() == "admin":
            raise ValueError("Esse e-mail é reservado ao administrador.")
        if ClienteDAO.buscar_email(email):
            raise ValueError("Já existe uma conta com esse e-mail.")
        cliente = Cliente(nome.strip(), email.strip(), fone.strip(), Service._senha_hash(senha))
        return ClienteDAO.inserir(cliente)

    @staticmethod
    def cliente_inserir(nome, email, fone, senha=""):
        if not all([nome.strip(), email.strip(), fone.strip()]):
            raise ValueError("Preencha todos os campos.")
        if ClienteDAO.buscar_email(email):
            raise ValueError("Já existe um cliente com esse e-mail.")
        cliente = Cliente(nome.strip(), email.strip(), fone.strip(), Service._senha_hash(senha) if senha else "")
        return ClienteDAO.inserir(cliente)

    @staticmethod
    def cliente_listar():
        return ClienteDAO.listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        cliente = Cliente(nome.strip(), email.strip(), fone.strip(), "", id)
        return ClienteDAO.atualizar(cliente)

    @staticmethod
    def cliente_excluir(id):
        return ClienteDAO.excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        return CategoriaDAO.inserir(Categoria(descricao.strip()))

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        return CategoriaDAO.atualizar(Categoria(descricao.strip(), id))

    @staticmethod
    def categoria_excluir(id):
        return CategoriaDAO.excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, idCategoria):
        return ProdutoDAO.inserir(Produto(descricao.strip(), float(preco), int(estoque), int(idCategoria)))

    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, idCategoria):
        produto = Produto(descricao.strip(), float(preco), int(estoque), int(idCategoria), id)
        return ProdutoDAO.atualizar(produto)

    @staticmethod
    def produto_excluir(id):
        return ProdutoDAO.excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        percentual = float(percentual)
        if percentual <= -100:
            raise ValueError("O percentual não pode ser igual ou menor que -100%.")
        ProdutoDAO.reajustar(percentual)

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")
        return VendaDAO.comprar(id_cliente, carrinho)

    @staticmethod
    def compras_cliente(id_cliente):
        return VendaDAO.listar_por_cliente(id_cliente)

    @staticmethod
    def vendas_listar():
        return VendaDAO.listar_todas()
