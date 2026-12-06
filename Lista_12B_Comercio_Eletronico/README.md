# POO – Lista 12B – Comércio Eletrônico (Herança na Persistência)

Refatoração da camada de persistência (`dao/`) do Sistema de Comércio Eletrônico aplicando o conceito de **herança** e **polimorfismo** através da classe abstrata genérica `BaseDAO`.

## Diagrama de Classes da Camada de Persistência (`dao/`)

O diagrama visual também está disponível no arquivo `diagrama_persistencia.png`.

```mermaid
classDiagram
    class BaseDAO {
        <<abstract>>
        #_tabela: str
        #_ordem_padrao: str
        #_executar(sql: str, params: tuple) int
        #_consultar_um(sql: str, params: tuple) Row
        #_consultar_todos(sql: str, params: tuple) list~Row~
        #_contar(sql: str, params: tuple) int
        #_instanciar(registro: Row)* object
        #_dados_inserir(entidade: object)* tuple~str, tuple~
        #_dados_atualizar(entidade: object)* tuple~str, tuple~
        +inserir(entidade: object) int
        +listar() list
        +listar_id(id: int) object
        +atualizar(entidade: object) bool
        +excluir(id: int) bool
    }

    class CategoriaDAO {
        #_tabela = "categoria"
        #_ordem_padrao = "descricao"
        #_instanciar(registro: Row) Categoria
        #_dados_inserir(categoria: Categoria) tuple
        #_dados_atualizar(categoria: Categoria) tuple
        +buscar_descricao(descricao: str) Categoria
        +possui_produtos(id: int) bool
    }

    class ClienteDAO {
        #_tabela = "cliente"
        #_ordem_padrao = "nome"
        #_instanciar(registro: Row) Cliente
        #_dados_inserir(cliente: Cliente) tuple
        #_dados_atualizar(cliente: Cliente) tuple
        +buscar_email(email: str) Cliente
        +possui_vendas(id: int) bool
    }

    class ProdutoDAO {
        #_tabela = "produto"
        #_ordem_padrao = "descricao"
        #_instanciar(registro: Row) Produto
        #_dados_inserir(produto: Produto) tuple
        #_dados_atualizar(produto: Produto) tuple
        +buscar_descricao(descricao: str) Produto
        +possui_vendas(id: int) bool
        +reajustar(percentual: float) None
        +atualizar_estoque(id: int, quantidade: int) bool
    }

    class VendaDAO {
        #_tabela = "venda"
        #_ordem_padrao = "id DESC"
        #_instanciar(registro: Row) Venda
        #_dados_inserir(venda: Venda) tuple
        #_dados_atualizar(venda: Venda) tuple
        +comprar(id_cliente: int, itens: list) int
        +listar_por_cliente(id_cliente: int) list~dict~
        +listar_todas() list~dict~
    }

    BaseDAO <|-- CategoriaDAO
    BaseDAO <|-- ClienteDAO
    BaseDAO <|-- ProdutoDAO
    BaseDAO <|-- VendaDAO
```

## Como executar

1. Instale Python.
2. No terminal, dentro desta pasta, execute `pip install -r requirements.txt`.
3. Para criar o administrador inicial, execute `python criar_admin.py`.
4. Execute `streamlit run app.py`.
