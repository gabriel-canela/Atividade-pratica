class ClasseGuerreiro:
    habilidades = {"ataque":10, "defesa":8}
    
    def apresentar(cls):
        print (f"Eu sou um bravo guerreiro! Meu ataque é de {cls.habilidades["ataque"]},"
               f"e minha defesa, {cls.habilidades["defesa"]}!")
    

class ClasseMago:
    habilidades = {"ataque": 15, "defesa":3}
    def apresentar(cls):
        print (f"Sou um poderoso mago! Meu ataque é de {cls.habilidades["ataque"]},"
               f"e minha defesa, {cls.habilidades["defesa"]}!")





def criar_personagem(classe):
    classes = {"guerreiro":ClasseGuerreiro, "mago":ClasseMago}
    personagem = classes.get(classe)
    if not personagem:
        raise ValueError(f"Classe {classe} não existe!")
    return personagem()


personagem1 = criar_personagem("guerreiro")
personagem2 = criar_personagem("mago")


personagem1.apresentar()
personagem2.apresentar()

personagem3 = criar_personagem("druida")