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
        self.fundo = pygame.image.load(os.path.join(pasta, 'Haddonfield_noite_mapa.png')).convert()

        fileiras = [
            ['Casa 1.png', 'Casa 2.png', 'Casa3.png'],
            ['Casa 1.png', 'Casa3.png', 'SUS.png'],
            ['Casa 2.png', 'Departamento Policia.png'],
        ]
        self.construcoes = []
        self.colisoes = []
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
                self.construcoes.append((imagem, rect, nome))
                self.colisoes.extend(self._colisoes_construcao(nome, rect))

    def _colisoes_construcao(self, nome, rect):
        colisoes = []
        if 'Casa' in nome:
            # Colisao apenas na parte principal da casa, deixando jardim e calcada livres.
            colisoes.append(pygame.Rect(rect.x + int(rect.w * 0.22), rect.y + int(rect.h * 0.40),
                                        int(rect.w * 0.56), int(rect.h * 0.26)))
        elif 'Departamento' in nome or 'SUS' in nome:
            colisoes.append(pygame.Rect(rect.x + int(rect.w * 0.14), rect.y + int(rect.h * 0.22),
                                        int(rect.w * 0.72), int(rect.h * 0.46)))
        return colisoes

    def colidindo(self, rect):
        return any(area.colliderect(rect) for area in self.colisoes)

    def desenhar(self, tela, camera_x=0, camera_y=0):
        tela.blit(self.fundo, (-camera_x, -camera_y))
        for imagem, rect, _ in self.construcoes:
            tela.blit(imagem, (rect.x - camera_x, rect.y - camera_y))
