class Animal:
    def __init__(self, name, idade):
        self.name = name
        self.idade = idade

    def emitir_som(self):
        print("O Animal emitiu um som genérico")

class Cachorro(Animal):
    def emitir_som(self):
        print("O cachorro latiu")

class Gato(Animal):
    def emitir_som(self):
        print("O gato miou")


cachorro = Cachorro("Luxray", 5)
gato = Gato("Meowth", 3)

print(f"Cachorro: {cachorro.name} Idade: {cachorro.idade}")
cachorro.emitir_som()

print(f"Gato: {gato.name} Idade: {gato.idade}")
gato.emitir_som()