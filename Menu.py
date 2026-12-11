from pathlib import Path
import pygame
from Audio import tocar_trilha
from Inicio import Jogo, LARGURA, ALTURA, texto

BASE = Path(__file__).parent

class Rodando:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption('Arquivo: 666')
        self.relogio = pygame.time.Clock()
        self.fundo = pygame.transform.scale(pygame.image.load(str(BASE / 'fundo.jpg')).convert(), (LARGURA, ALTURA))
        self.estado = 'menu'
        tocar_trilha('menu')

    def rodar(self):
        executando = True
        while executando:
            self.relogio.tick(60)
            mouse = pygame.mouse.get_pos()
            opcoes = (['JOGAR', 'CREDITOS', 'SAIR'] if self.estado == 'menu' else
                      ['CARECA', 'COM CABELO', 'COM CHAPEU', 'VOLTAR'] if self.estado == 'escolha' else ['VOLTAR'])
            caixas = [pygame.Rect(LARGURA // 2 - 170, 215 + i * 79, 340, 60) for i in range(len(opcoes))]
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT: executando = False
                if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE: self.estado = 'menu'
                if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                    for i, caixa in enumerate(caixas):
                        if not caixa.collidepoint(ev.pos): continue
                        if self.estado == 'menu':
                            if i == 0: self.estado = 'escolha'
                            elif i == 1: self.estado = 'creditos'
                            else: executando = False
                        elif self.estado == 'escolha':
                            if i == 3: self.estado = 'menu'
                            else:
                                Jogo(self.tela, i).rodar()
                                self.estado = 'menu'
                                tocar_trilha('menu')
                        else: self.estado = 'menu'
            self.tela.blit(self.fundo, (0, 0))
            sombra = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
            sombra.fill((0, 0, 0, 145)); self.tela.blit(sombra, (0, 0))
            texto(self.tela, 'ARQUIVO: 666', LARGURA//2, 94, 54, (221, 62, 63), centro=True)
            if self.estado == 'escolha': texto(self.tela, 'ESCOLHA SEU JOHN', LARGURA//2, 175, 28, centro=True)
            if self.estado == 'creditos': texto(self.tela, 'Criado por Tallys - Python / Pygame', LARGURA//2, 178, 26, centro=True)
            for nome, caixa in zip(opcoes, caixas):
                pygame.draw.rect(self.tela, (88, 36, 41) if caixa.collidepoint(mouse) else (29, 35, 47), caixa, border_radius=7)
                pygame.draw.rect(self.tela, (198, 152, 98), caixa, 2, border_radius=7)
                texto(self.tela, nome, caixa.centerx, caixa.centery, 29, centro=True)
            pygame.display.flip()
        pygame.quit()
