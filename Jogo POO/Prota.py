
class Protagonista:
    def __init__(self):
        self.vigor = 3
        self.Inteligencia = 1
        self.sabedoria = 1
        self.agilidade = 1
        self.forca = 1

        # Conferir Formula de Vida e Esforco depois
        self.vida = self.vigor * 10
        self.esforco = self.sabedoria * 5
        self.velocidade = 2 + self.agilidade * 2

        self.folego_max = (4 + self.vigor) * 60
        self.folego = self.folego_max

        self.tamanho = 40

        self.x = 800 // 2 - self.tamanho // 2

        self.y = 600 // 2 - self.tamanho // 2


prota = Protagonista()