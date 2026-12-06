from abc import ABC, abstractmethod
from dao.database import conectar

class BaseDAO(ABC):
    _tabela = ""
    _ordem_padrao = "id"

    @classmethod
    def _executar(cls, sql, params=()):
        with conectar() as conexao:
            cursor = conexao.execute(sql, params)
            conexao.commit()
            return cursor.lastrowid if sql.strip().upper().startswith("INSERT") else cursor.rowcount

    @classmethod
    def _consultar_um(cls, sql, params=()):
        with conectar() as conexao:
            return conexao.execute(sql, params).fetchone()

    @classmethod
    def _consultar_todos(cls, sql, params=()):
        with conectar() as conexao:
            return conexao.execute(sql, params).fetchall()

    @classmethod
    def _contar(cls, sql, params=()):
        registro = cls._consultar_um(sql, params)
        return registro[0] if registro is not None else 0

    @classmethod
    @abstractmethod
    def _instanciar(cls, registro):
        pass

    @classmethod
    @abstractmethod
    def _dados_inserir(cls, entidade):
        pass

    @classmethod
    @abstractmethod
    def _dados_atualizar(cls, entidade):
        pass

    @classmethod
    def inserir(cls, entidade):
        sql, params = cls._dados_inserir(entidade)
        entidade.id = cls._executar(sql, params)
        return entidade.id

    @classmethod
    def listar(cls):
        registros = cls._consultar_todos(
            f"SELECT * FROM {cls._tabela} ORDER BY {cls._ordem_padrao}"
        )
        return [cls._instanciar(r) for r in registros]

    @classmethod
    def listar_id(cls, id):
        r = cls._consultar_um(f"SELECT * FROM {cls._tabela} WHERE id = ?", (id,))
        return cls._instanciar(r) if r is not None else None

    @classmethod
    def atualizar(cls, entidade):
        sql, params = cls._dados_atualizar(entidade)
        return cls._executar(sql, params) > 0

    @classmethod
    def excluir(cls, id):
        return cls._executar(f"DELETE FROM {cls._tabela} WHERE id = ?", (id,)) > 0
