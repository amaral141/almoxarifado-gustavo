import hashlib
import secrets

from usuarios.papeis import PERMISSOES


class Usuario:
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis
        self.supervisor = supervisor
        self.situacao = "ativo"
        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    def tem_papel(self, papel):
        return papel in self.papeis