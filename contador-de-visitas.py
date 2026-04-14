class ContadorVisitas:
    _instancia = None
    _contador = 0
   


    @classmethod
    def visitar(cls):
        cls._contador += 1

    @classmethod
    def get(cls):
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia
    def total(cls):
        total_visitas = cls._contador
        return total_visitas



contador1 = ContadorVisitas.get()
contador2 = ContadorVisitas.get()
print (contador1.total())

contador1.visitar()
contador2.visitar()
print(contador1.total())
print(contador2.total())