import getpass
from service.service import Service
from dao.cliente_dao import ClienteDAO
from model.cliente import Cliente

if __name__ == "__main__":
    if ClienteDAO.buscar_email("admin"):
        print("O usuário Admin já está cadastrado.")
    else:
        nome = input("Nome do administrador: ").strip() or "Administrador"
        fone = input("Telefone: ").strip() or "Não informado"
        senha = getpass.getpass("Senha do administrador: ")
        confirmar = getpass.getpass("Confirme a senha: ")
        if senha != confirmar or len(senha) < 4:
            print("As senhas não conferem ou possuem menos de 4 caracteres.")
        else:
            admin = Cliente(nome, "admin", fone, Service._senha_hash(senha))
            ClienteDAO.inserir(admin)
            print("Administrador cadastrado. Entre na aplicação com e-mail admin.")
