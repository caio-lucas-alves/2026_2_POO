# POO – Lista 10 – Controle de Sessão

Continuação do Sistema de Comércio Eletrônico da Lista 09, desenvolvido em Python com Streamlit, Programação Orientada a Objetos e arquitetura em camadas.

## Perfis de acesso

- Visitante: pode criar uma conta e entrar no sistema.
- Admin: cliente cadastrado com e-mail `admin`; gerencia clientes, categorias e produtos, reajusta preços e consulta vendas.
- Cliente: consulta produtos, adiciona ao carrinho, visualiza o carrinho, compra e consulta o próprio histórico.

## Como executar

1. Instale Python.
2. No terminal, dentro desta pasta, execute `pip install -r requirements.txt`.
3. Execute `streamlit run app.py`.

## Persistência

O SQLite grava os dados em `dados/comercio.db`. A aplicação cria as tabelas necessárias automaticamente e atualiza a tabela de clientes para incluir senha. Se a base da Lista 09 estiver na pasta `dados`, os cadastros anteriores são mantidos.

## Primeiro acesso do administrador

O enunciado define que o Admin é um cliente cujo e-mail é `admin`. Para habilitar o primeiro acesso, cadastre um cliente com e-mail `admin` diretamente pelo cadastro administrativo/registro inicial, definindo uma senha, ou utilize a instrução de criação inicial abaixo.

Para criar o Admin inicial, execute no terminal:
`python criar_admin.py`

O script solicitará nome, telefone e senha e criará o cliente Admin caso ainda não exista.

## Observação

As senhas são armazenadas como resumo SHA-256, não em texto aberto. O carrinho fica na sessão enquanto o usuário estiver autenticado; as compras confirmadas são persistidas no banco de dados.
