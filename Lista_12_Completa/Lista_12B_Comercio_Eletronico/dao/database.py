import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DADOS_DIR = BASE_DIR / "dados"
DADOS_DIR.mkdir(exist_ok=True)
DB_PATH = DADOS_DIR / "comercio.db"

def conectar():
    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao

def criar_tabelas():
    with conectar() as conexao:
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS cliente (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                fone TEXT NOT NULL,
                senha TEXT NOT NULL DEFAULT ''
            )
        ''')
        colunas = [r["name"] for r in conexao.execute("PRAGMA table_info(cliente)").fetchall()]
        if "senha" not in colunas:
            conexao.execute("ALTER TABLE cliente ADD COLUMN senha TEXT NOT NULL DEFAULT ''")
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS categoria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL
            )
        ''')
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS produto (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL,
                idCategoria INTEGER NOT NULL,
                FOREIGN KEY (idCategoria) REFERENCES categoria(id)
                    ON UPDATE CASCADE ON DELETE RESTRICT
            )
        ''')
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS venda (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idCliente INTEGER NOT NULL,
                data TEXT NOT NULL,
                total REAL NOT NULL,
                FOREIGN KEY (idCliente) REFERENCES cliente(id)
            )
        ''')
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS venda_item (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idVenda INTEGER NOT NULL,
                idProduto INTEGER NOT NULL,
                descricaoProduto TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                precoUnitario REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY (idVenda) REFERENCES venda(id) ON DELETE CASCADE,
                FOREIGN KEY (idProduto) REFERENCES produto(id)
            )
        ''')

criar_tabelas()
