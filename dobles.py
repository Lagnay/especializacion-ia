"""Dobles locales para comprobar la fundamentación."""


class ModeloFijo:
    def __init__(self, *textos):
        self.textos = textos

    def __call__(self, contexto):
        return self.textos
