"""Investigacao, dialogos e combate simples de Arquivo: 666."""
from pathlib import Path
import random
import pygame
from Audio import tocar_trilha, parar_trilha

from Mapa import Mapa, LARGURA_MAPA, ALTURA_MAPA
from Prota import Protagonista

LARGURA, ALTURA = 840, 608
BASE = Path(__file__).parent
ARTES = BASE / 'Artes'
BRANCO = (240, 233, 211)

# Indices comecam em zero; cada quadro da folha mede 64 x 64.
QUADROS_JOHN = {
    'cima': (0, 1, 2, 3),       # sprites 1 a 4
    'baixo': (4, 5, 6, 7),      # sprites 5 a 8
    'direita': (10, 11, 12, 13), # sprites 11 a 14
}
TAMANHO_QUADRO = 64
DURACAO_QUADRO = 8  # ticks do jogo a 60 FPS

def texto(tela, msg, x, y, tamanho=23, cor=BRANCO, centro=False):
    fonte = pygame.font.SysFont('consolas', tamanho, bold=True)
    imagem = fonte.render(msg, True, cor)
    rect = imagem.get_rect(center=(x, y)) if centro else imagem.get_rect(topleft=(x, y))
    tela.blit(imagem, rect)

def linhas(frase, limite=67):
    palavras = frase.split(); saida = []; atual = ''
    for palavra in palavras:
        if len(atual) + len(palavra) + 1 > limite:
            saida.append(atual); atual = palavra
        else: atual = (atual + ' ' + palavra).strip()
    if atual: saida.append(atual)
    return saida

def carregar(nome, tamanho=None):
    imagem = pygame.image.load(str(ARTES / nome)).convert_alpha()
    if tamanho: imagem = pygame.transform.scale(imagem, tamanho)
    return imagem

class Jogo:
    def __init__(self, tela=None, aparencia=0):
        pygame.init()
        self.tela = tela or pygame.display.set_mode((LARGURA, ALTURA))
        self.clock = pygame.time.Clock()
        self.mapa = Mapa()
        self.john = Protagonista()
        nomes = ['Jonh careca.png', 'Jonh sem chapeu.png', 'Jonh com chapeu.png']
        self.folha = carregar(nomes[aparencia])
        # A esquerda usa os mesmos quatro quadros da direita, espelhados.
        self.sprites_john = {
            direcao: [pygame.transform.scale(
                self.folha.subsurface((indice * TAMANHO_QUADRO, 0,
                                       TAMANHO_QUADRO, TAMANHO_QUADRO)),
                (self.john.tamanho, self.john.tamanho))
                for indice in indices]
            for direcao, indices in QUADROS_JOHN.items()
        }
        self.sprites_john['esquerda'] = [
            pygame.transform.flip(sprite, True, False)
            for sprite in self.sprites_john['direita']
        ]
        self.michael_folha = carregar('Michael Myes completo.png')
        self.corpo = carregar('Corpo encontrado 64x64.png', (96, 96))
        self.icone_notas = carregar('nota_sprite.png', (50, 50))
        self.icone_notas_grande = carregar('nota_sprite.png', (118, 118))
        self.npcs = [
            dict(nome='Agente Oliveira', x=570, y=1450, arte=carregar('NPC policial 96x96.png'), dica=0),
            dict(nome='Atendente Clara', x=1130, y=1370, arte=carregar('NPC atendente 96x96.png'), dica=1),
            dict(nome='Testemunha Raul', x=1570, y=2400, arte=carregar('NPC testemunha 96x96.png'), dica=2),
            dict(nome='Dr. Samuel J. Loomis', x=1090, y=2540, arte=carregar('Dr Samuel Loomis.png', (96, 96)), dica=3),
            dict(nome='Agente Ferreira', x=600, y=2490, arte=carregar('NPC investigador 96x96.png'), dica=4),
        ]
        # Michael fica no gramado atras da delegacia, fora da arte do predio.
        self.michael_x, self.michael_y = 2050, 2330
        self.corpo_x, self.corpo_y = 1600, 2230
        self.notas = False; self.dialogo = None; self.pagina = 0
        self.estado = 'mapa'; self.descobertas = set(); self.turno = 'john'
        self.frame = 0; self.direcao = 'cima'; self.vida_michael = 55
        self.frame_john = 0
        self.andando = False
        self.vida_john = 50; self.defendendo = False
        self.mensagem = 'Investigue os arredores. Fale com NPCs pressionando E.'
        self.registro = ['CASO 01 - HALLOWEEN', 'Investigue os relatos na cidade.', 'Encontre o suspeito no departamento de policia.']
        self.botao_notas = pygame.Rect(LARGURA - 82, 10, 60, 60)

    def falas(self, pessoa):
        indice = pessoa['dica']
        falas = {
            0: ["John: Agente Oliveira, houve alguma movimentacao suspeita?",
                "Oliveira: Um homem de macacao azul e mascara branca passou por aqui.",
                "Oliveira: Ele caminhou em direcao ao departamento. Nao respondeu quando o chamei."],
            1: ["Clara: Doutor, o senhor e o investigador novo?",
                "John: Exatamente. Viu um homem de mascara?",
                "Clara: Vi, sim. Nao parecia fantasiado. Estava segurando algo brilhante."],
            2: ["Raul: Eu ouvi gritos perto da rua. Depois, silencio...",
                "John: Conseguiu ver quem estava la?",
                "Raul: Apenas um vulto alto. O corpo esta logo adiante. Tenha cuidado!"],
            3: ["John: Dr. Loomis, a policia disse que o senhor conhece nosso suspeito.",
                "Loomis: Conheco Michael Myers desde que era um menino. Eu o observei por anos.",
                "John: E possivel conversar com ele? Podemos prende-lo sem violencia?",
                "Loomis: Quis acreditar nisso. Mas Michael nao demonstra remorso ou hesitacao.",
                "Loomis: Ele nao corre sem motivo. Ele observa, espera e escolhe o momento de agir.",
                "John: Entao por que veio ao departamento de policia?",
                "Loomis: Talvez esteja procurando alguem. Talvez queira que o encontremos.",
                "Loomis: Nao o subestime, John. Mantenha distancia e a arma pronta.",
                "John: Entendido. Vou procurar por ele e proteger os civis."],
            4: ["Ferreira: O predio esta isolado. Tem alguma pista?",
                "John: Estamos seguindo o homem de mascara branca.",
                "Ferreira: O ultimo relato o coloca atras da delegacia. Va com cautela!"],
        }
        return falas[indice]

    def michael_revelado(self):
        # A investigacao deve confirmar a identidade antes de revelar o suspeito.
        return 3 in self.descobertas and (0 in self.descobertas or 4 in self.descobertas)

    def interagir(self):
        if self.estado != 'mapa': return
        dist = lambda x,y: abs(self.john.x - x) + abs(self.john.y - y)
        candidatos = [(dist(n['x'], n['y']), n) for n in self.npcs]
        distancia, pessoa = min(candidatos, key=lambda par: par[0])
        if distancia < 190:
            self.dialogo = self.falas(pessoa); self.pagina = 0
            if pessoa['dica'] not in self.descobertas:
                revelado_antes = self.michael_revelado()
                self.descobertas.add(pessoa['dica'])
                self.registro.append('Pista: ' + pessoa['nome'] + ' confirmou um relato.')
                if not revelado_antes and self.michael_revelado():
                    self.registro.append('Suspeito identificado: procure Michael atras da delegacia.')
            return
        if dist(self.corpo_x, self.corpo_y) < 160:
            self.dialogo = ['John: Ha cortes na roupa e no corpo. A arma pode ser uma faca.',
                            'John: Preciso preservar o local e informar os agentes.']
            self.pagina = 0
            if 'corpo' not in self.descobertas:
                self.descobertas.add('corpo'); self.registro.append('Evidencia: corpo com ferimentos de arma branca.')
            return
        if self.michael_revelado() and dist(self.michael_x, self.michael_y) < 190:
            self.estado = 'combate'; self.mensagem = 'Michael bloqueia a passagem!'

    def acao(self, escolha):
        if self.estado != 'combate' or self.turno != 'john': return
        if escolha == 0:
            dano = random.randint(9, 14)
            self.mensagem = f'John dispara com a Glock! Michael perde {dano} de vida.'
        else:
            dano = random.randint(15, 21)
            self.mensagem = f'Tiro preciso! Michael perde {dano} de vida.'
        self.vida_michael -= dano
        if self.vida_michael <= 0:
            self.vida_michael = 0; self.estado = 'vitoria'
            self.registro.append('CASO ENCERRADO: Michael Myers foi neutralizado.')
            return
        self.turno = 'michael'
        self.resposta_michael()

    def resposta_michael(self):
        especial = random.random() < .33
        dano = random.randint(11, 16) if especial else random.randint(6, 10)
        self.vida_john = max(0, self.vida_john - dano)
        self.mensagem += f'  Michael usa {"Golpe brutal" if especial else "Facada"}: -{dano} PV!'
        if self.vida_john == 0: self.estado = 'derrota'
        self.turno = 'john'

    def eventos(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT: return False
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                if self.botao_notas.collidepoint(e.pos): self.notas = not self.notas
                elif self.estado == 'combate' and not self.notas:
                    if pygame.Rect(95, 465, 280, 64).collidepoint(e.pos): self.acao(0)
                    if pygame.Rect(460, 465, 280, 64).collidepoint(e.pos): self.acao(1)
            if e.type != pygame.KEYDOWN: continue
            if e.key == pygame.K_ESCAPE:
                if self.notas: self.notas = False
                elif self.dialogo: self.dialogo = None
                else: return False
            elif e.key in (pygame.K_n, pygame.K_TAB): self.notas = not self.notas
            elif e.key in (pygame.K_e, pygame.K_SPACE, pygame.K_RETURN):
                if self.notas: self.notas = False
                elif self.dialogo:
                    self.pagina += 1
                    if self.pagina >= len(self.dialogo): self.dialogo = None
                else: self.interagir()
            elif self.estado == 'combate' and not self.notas:
                if e.key == pygame.K_1: self.acao(0)
                if e.key == pygame.K_2: self.acao(1)
        return True

    def mover(self):
        if self.dialogo or self.notas or self.estado != 'mapa':
            self.andando = False
            self.frame_john = 0
            return
        teclas = pygame.key.get_pressed()
        dx = int(bool(teclas[pygame.K_d] or teclas[pygame.K_RIGHT])) - int(bool(teclas[pygame.K_a] or teclas[pygame.K_LEFT]))
        dy = int(bool(teclas[pygame.K_s] or teclas[pygame.K_DOWN])) - int(bool(teclas[pygame.K_w] or teclas[pygame.K_UP]))
        corrida = bool(teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]) and self.john.folego >= 2
        vel = self.john.velocidade * (1.75 if corrida else 1)
        x_anterior, y_anterior = self.john.x, self.john.y

        # Move em X e Y separadamente para deslizar nas bordas das construcoes.
        novo_x = max(0, min(LARGURA_MAPA - 96, self.john.x + dx * vel))
        self.john.x = novo_x
        pe = pygame.Rect(int(self.john.x + 24), int(self.john.y + 64), 48, 26)
        if self.mapa.colidindo(pe):
            self.john.x = x_anterior

        novo_y = max(0, min(ALTURA_MAPA - 96, self.john.y + dy * vel))
        self.john.y = novo_y
        pe = pygame.Rect(int(self.john.x + 24), int(self.john.y + 64), 48, 26)
        if self.mapa.colidindo(pe):
            self.john.y = y_anterior

        if dx or dy:
            self.frame += 1  # Mantem o contador original do Michael.
            # Em diagonais, a direcao horizontal tem prioridade, como antes.
            if dx:
                direcao = 'direita' if dx > 0 else 'esquerda'
            else:
                direcao = 'baixo' if dy > 0 else 'cima'
            mudou_direcao = direcao != self.direcao
            self.direcao = direcao
            moveu = (self.john.x, self.john.y) != (x_anterior, y_anterior)
            if moveu:
                if mudou_direcao or not self.andando:
                    self.frame_john = 0
                else:
                    self.frame_john += 1
                self.andando = True
            else:
                self.frame_john = 0
                self.andando = False
        else:
            self.frame_john = 0
            self.andando = False
        self.john.folego = max(0, self.john.folego - 2) if corrida and (dx or dy) else min(self.john.folego_max, self.john.folego + .7)

    def desenho_mapa(self):
        cx = max(0, min(LARGURA_MAPA - LARGURA, int(self.john.x - LARGURA / 2 + 48)))
        cy = max(0, min(ALTURA_MAPA - ALTURA, int(self.john.y - ALTURA / 2 + 48)))
        self.mapa.desenhar(self.tela, cx, cy)
        self.tela.blit(self.corpo, (self.corpo_x - cx, self.corpo_y - cy))
        for n in self.npcs:
            self.tela.blit(n['arte'], (n['x'] - cx, n['y'] - cy))
            if abs(self.john.x-n['x'])+abs(self.john.y-n['y']) < 190:
                texto(self.tela, 'E: ' + n['nome'], int(n['x'] - cx + 48), int(n['y'] - cy - 12), 16, centro=True)
        if self.michael_revelado():
            michael = self.michael_folha.subsurface((self.frame // 12 % 4 * 64, 0, 64, 64))
            self.tela.blit(pygame.transform.scale(michael, (96,96)), (self.michael_x-cx,self.michael_y-cy))
        quadros = self.sprites_john[self.direcao]
        quadro = (self.frame_john // DURACAO_QUADRO) % len(quadros)
        self.tela.blit(quadros[quadro], (int(self.john.x-cx), int(self.john.y-cy)))
        pygame.draw.rect(self.tela, (18,24,31), (8,8,275,64), border_radius=6)
        texto(self.tela, f'John  PV: {self.vida_john}/50', 18, 15, 22)
        texto(self.tela, f'Pistas: {len(self.descobertas)}  |  E interagir', 18, 43, 17)
        texto(self.tela, 'WASD mover | Shift correr | N notas', 12, ALTURA-29, 18)

    def desenho_combate(self):
        self.tela.fill((20,23,32))
        texto(self.tela, 'CONFRONTO - DEPARTAMENTO DE POLICIA', LARGURA//2, 52, 29, (222, 177, 133), centro=True)
        john = self.folha.subsurface((4*64, 0, 64, 64))
        michael = self.michael_folha.subsurface((0, 0, 64, 64))
        self.tela.blit(pygame.transform.scale(john, (176, 176)), (170, 125))
        self.tela.blit(pygame.transform.scale(michael, (176,176)), (505,125))
        texto(self.tela, f'JOHN - Glock: {self.vida_john}/50 PV', 90, 315, 22)
        texto(self.tela, f'MICHAEL - Faca: {self.vida_michael}/55 PV', 442, 315, 22)
        for i, nome in enumerate(['1 - Disparo basico', '2 - Tiro preciso (habilidade)']):
            caixa = pygame.Rect(95 + i*365, 465, 280, 64)
            pygame.draw.rect(self.tela, (94,36,44), caixa, border_radius=8)
            pygame.draw.rect(self.tela, (204,171,126), caixa, 2, border_radius=8)
            texto(self.tela, nome, caixa.centerx, caixa.centery, 19, centro=True)
        for i, l in enumerate(linhas(self.mensagem, 80)[:3]): texto(self.tela, l, 40, 380+i*24, 17)

    def desenhar_notas(self):
        panel = pygame.Rect(110, 48, 620, 500)
        pygame.draw.rect(self.tela, (225, 208, 159), panel, border_radius=9)
        pygame.draw.rect(self.tela, (73,54,41), panel, 4, border_radius=9)
        self.tela.blit(self.icone_notas_grande, (panel.right - 150, panel.y + 16))
        texto(self.tela, 'BLOCO DE NOTAS  |  CASO 01', 142, 86, 26, (61,44,37))
        objetivo = ['OBJETIVOS:', '- Converse com os policiais e testemunhas.', '- Encontre o Dr. Samuel Loomis.', '- Investigue o corpo encontrado.', '- Localize Michael junto a delegacia.', '- Sobreviva ao confronto.']
        y=136
        for linha in objetivo:
            texto(self.tela, linha, 142, y, 17, (59,52,45)); y+=29
        y+=8
        texto(self.tela, 'REGISTRO:', 142, y, 19, (94,39,39)); y+=32
        for item in self.registro[-5:]:
            for linha in linhas(item, 50)[:2]:
                texto(self.tela, linha, 142, y, 16, (56,49,44)); y+=23
        texto(self.tela, 'N / ESC para fechar', 142, 516, 16, (83,53,52))

    def desenhar(self):
        if self.estado == 'combate': self.desenho_combate()
        elif self.estado in ('vitoria','derrota'):
            self.tela.fill((19,22,29))
            titulo = 'CASO ENCERRADO: MICHAEL DERROTADO!' if self.estado == 'vitoria' else 'JOHN FOI DERROTADO'
            texto(self.tela, titulo, LARGURA//2, 245, 34, (225,98,93), centro=True)
            texto(self.tela, 'ESC para voltar ao menu', LARGURA//2, 335, 23, centro=True)
        else: self.desenho_mapa()
        self.tela.blit(self.icone_notas, (self.botao_notas.x + 5, self.botao_notas.y + 5))
        if self.dialogo and not self.notas:
            caixa=pygame.Rect(20, ALTURA-170, LARGURA-40, 155)
            pygame.draw.rect(self.tela, (23,28,39), caixa, border_radius=8)
            pygame.draw.rect(self.tela, (193,157,115), caixa, 3, border_radius=8)
            for i, linha in enumerate(linhas(self.dialogo[self.pagina], 64)):
                texto(self.tela, linha, 37, ALTURA-150+i*29, 20)
            texto(self.tela, 'E / ENTER para continuar', 37, ALTURA-43, 17, (215,180,126))
        if self.notas: self.desenhar_notas()
        pygame.display.flip()

    def rodar(self):
        tocar_trilha('jogo')
        try:
            while True:
                self.clock.tick(60)
                if not self.eventos(): break
                self.mover()
                self.desenhar()
        finally:
            parar_trilha()

if __name__ == '__main__':
    Jogo().rodar()
    pygame.quit()
