class Usuario:
    def __init__(self, id, nome, email, ativo=True):
        self.id = id
        self.nome = nome
        self.email = email
        self.ativo = ativo

    def toDict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "ativo": self.ativo,
        }
