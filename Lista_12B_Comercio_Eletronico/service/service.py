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
        if not email or not email.strip() or not senha:
            raise ValueError("Informe o e-mail e a senha.")
        cliente = ClienteDAO.buscar_email(email)
        if cliente is None or not hmac.compare_digest(cliente.senha, Service._senha_hash(senha)):
            raise ValueError("E-mail ou senha inválidos.")
        return {
            "id": cliente.id,
            "nome": cliente.nome,
            "email": cliente.email,
            "perfil": "admin" if cliente.email.lower() == "admin" else "cliente"
        }

    @staticmethod
    def abrir_conta(nome, email, fone, senha, confirmar_senha):
        if senha != confirmar_senha:
            raise ValueError("As senhas não conferem.")
        if not senha or len(senha) < 4:
            raise ValueError("A senha deve ter pelo menos 4 caracteres.")
        cliente = Cliente(nome, email, fone, senha, validar_senha=True)
        if cliente.email.lower() == "admin":
            raise ValueError("Esse e-mail é reservado ao administrador.")
        if ClienteDAO.buscar_email(cliente.email):
            raise ValueError("Já existe uma conta cadastrada com esse e-mail.")
        cliente.senha = Service._senha_hash(senha)
        return ClienteDAO.inserir(cliente)

    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        if not senha or len(senha) < 4:
            raise ValueError("A senha deve ter pelo menos 4 caracteres.")
        cliente = Cliente(nome, email, fone, senha, validar_senha=True)
        if ClienteDAO.buscar_email(cliente.email):
            raise ValueError("Já existe um cliente cadastrado com esse e-mail.")
        cliente.senha = Service._senha_hash(senha)
        return ClienteDAO.inserir(cliente)

    @staticmethod
    def cliente_listar():
        return ClienteDAO.listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        atual = ClienteDAO.listar_id(id)
        if atual is None:
            raise ValueError("Cliente não encontrado.")
        if atual.email.lower() == "admin" and email.strip().lower() != "admin":
            raise ValueError("Não é permitido alterar o e-mail do administrador.")
        cliente = Cliente(nome, email, fone, atual.senha, id)
        existente = ClienteDAO.buscar_email(cliente.email)
        if existente is not None and existente.id != id:
            raise ValueError("Já existe outro cliente cadastrado com esse e-mail.")
        return ClienteDAO.atualizar(cliente)

    @staticmethod
    def cliente_excluir(id, id_usuario_logado=None, carrinho=None):
        cliente = ClienteDAO.listar_id(id)
        if cliente is None:
            raise ValueError("Cliente não encontrado.")
        if cliente.email.lower() == "admin":
            raise ValueError("Não é permitido excluir o usuário administrador.")
        if id_usuario_logado == id and carrinho:
            raise ValueError("Não é possível excluir um cliente que possui produtos no carrinho.")
        if ClienteDAO.possui_vendas(id):
            raise ValueError("Não é possível excluir um cliente que possui vendas cadastradas.")
        return ClienteDAO.excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        categoria = Categoria(descricao)
        if CategoriaDAO.buscar_descricao(categoria.descricao):
            raise ValueError("Já existe uma categoria cadastrada com essa descrição.")
        return CategoriaDAO.inserir(categoria)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        if CategoriaDAO.listar_id(id) is None:
            raise ValueError("Categoria não encontrada.")
        categoria = Categoria(descricao, id)
        existente = CategoriaDAO.buscar_descricao(categoria.descricao)
        if existente is not None and existente.id != id:
            raise ValueError("Já existe outra categoria cadastrada com essa descrição.")
        return CategoriaDAO.atualizar(categoria)

    @staticmethod
    def categoria_excluir(id):
        if CategoriaDAO.listar_id(id) is None:
            raise ValueError("Categoria não encontrada.")
        if CategoriaDAO.possui_produtos(id):
            raise ValueError("Não é possível excluir uma categoria que possui produtos cadastrados.")
        return CategoriaDAO.excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, idCategoria):
        if CategoriaDAO.listar_id(idCategoria) is None:
            raise ValueError("Categoria selecionada não encontrada.")
        produto = Produto(descricao, preco, estoque, idCategoria)
        if ProdutoDAO.buscar_descricao(produto.descricao):
            raise ValueError("Já existe um produto cadastrado com essa descrição.")
        return ProdutoDAO.inserir(produto)

    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, idCategoria):
        if ProdutoDAO.listar_id(id) is None:
            raise ValueError("Produto não encontrado.")
        if CategoriaDAO.listar_id(idCategoria) is None:
            raise ValueError("Categoria selecionada não encontrada.")
        produto = Produto(descricao, preco, estoque, idCategoria, id)
        existente = ProdutoDAO.buscar_descricao(produto.descricao)
        if existente is not None and existente.id != id:
            raise ValueError("Já existe outro produto cadastrado com essa descrição.")
        return ProdutoDAO.atualizar(produto)

    @staticmethod
    def produto_excluir(id, carrinho=None):
        if ProdutoDAO.listar_id(id) is None:
            raise ValueError("Produto não encontrado.")
        if carrinho and any(item["idProduto"] == id for item in carrinho):
            raise ValueError("Não é possível excluir um produto incluído no carrinho.")
        if ProdutoDAO.possui_vendas(id):
            raise ValueError("Não é possível excluir um produto que já foi vendido.")
        return ProdutoDAO.excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        try:
            percentual_float = float(percentual)
        except (TypeError, ValueError):
            raise ValueError("Informe um percentual numérico válido.")
        if percentual_float == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual_float <= -100:
            raise ValueError("O percentual não pode ser igual ou menor que -100%.")
        if not ProdutoDAO.listar():
            raise ValueError("Não existem produtos cadastrados para reajustar.")
        ProdutoDAO.reajustar(percentual_float)

    @staticmethod
    def adicionar_ao_carrinho(carrinho, id_produto, quantidade):
        produto = ProdutoDAO.listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado.")
        qtd = int(quantidade)
        if qtd <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        if produto.estoque <= 0:
            raise ValueError("Produto sem estoque disponível.")
        existente = next((item for item in carrinho if item["idProduto"] == id_produto), None)
        nova_qtd = qtd + (existente["quantidade"] if existente else 0)
        if nova_qtd > produto.estoque:
            raise ValueError("Quantidade solicitada maior que o estoque disponível.")
        if existente:
            existente["quantidade"] = nova_qtd
        else:
            carrinho.append({
                "idProduto": produto.id,
                "descricao": produto.descricao,
                "preco": produto.preco,
                "quantidade": qtd
            })

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")
        if ClienteDAO.listar_id(id_cliente) is None:
            raise ValueError("Cliente não encontrado.")
        return VendaDAO.comprar(id_cliente, carrinho)

    @staticmethod
    def compras_cliente(id_cliente):
        return VendaDAO.listar_por_cliente(id_cliente)

    @staticmethod
    def vendas_listar():
        return VendaDAO.listar_todas()
