import os
import pygame

# A porta original do predio de policia foi informada como 13 pixels.
# Multiplicador que faz a porta medir 96 pixels na tela.
ESCALA = 96 / 13
LARGURA_MAPA = 3650
ALTURA_MAPA = 3650

class Mapa:
    def __init__(self):
        pasta = os.path.join(os.path.dirname(__file__), 'Artes')
        # Artes originais organizadas nas tres fileiras solicitadas.
        fileiras = [
            ['Casa 1.png', 'Casa 2.png', 'Casa3.png'],
            ['Casa 1.png', 'Casa3.png', 'SUS.png'],
            ['Casa 2.png', 'Departamento Policia.png'],
        ]
        self.construcoes = []
        margem_x, margem_y = 160, 170
        largura_celula = 1100
        altura_celula = 1150
        for linha, nomes in enumerate(fileiras):
            for coluna, nome in enumerate(nomes):
                imagem = pygame.image.load(os.path.join(pasta, nome)).convert_alpha()
                w = round(imagem.get_width() * ESCALA)
                h = round(imagem.get_height() * ESCALA)
                imagem = pygame.transform.scale(imagem, (w, h))
                x = margem_x + coluna * largura_celula
                y = margem_y + linha * altura_celula
                rect = imagem.get_rect(topleft=(x, y))
                self.construcoes.append((imagem, rect))

    def colidindo(self, rect):
        # Nenhuma construcao bloqueia a movimentacao do protagonista.
        return False

    def desenhar(self, tela, camera_x=0, camera_y=0):
        tela.fill((54, 91, 68))
        # Ruas horizontais entre as fileiras
        for y in (1220, 2370):
            pygame.draw.rect(tela, (66, 66, 72),
                             (0 - camera_x, y - camera_y, LARGURA_MAPA, 170))
        for imagem, rect in self.construcoes:
            tela.blit(imagem, (rect.x - camera_x, rect.y - camera_y))
