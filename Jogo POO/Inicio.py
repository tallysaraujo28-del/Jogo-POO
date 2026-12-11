from Prota import prota

import pygame

pygame.init()

LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption("Arquivo: 666")

relogio = pygame.time.Clock()

rodando = True

fonte = pygame.font.SysFont(None, 30)

pausado = False

while rodando:
    
    #FPS: 60
    relogio.tick(60)
    
    #Sair do jogo com o X ou Esc
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
            
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pausado = not pausado
                
    if pausado:
        text_pause = fonte.render('PAUSADO - ESC para voltar', True, (255, 255, 255))
        tela.blit(text_pause, (LARGURA // 2 - text_pause.get_width() // 2, ALTURA // 2))
        pygame.display.update()
        continue
    
    teclas = pygame.key.get_pressed()

    texto = fonte.render('Vida: ' + str(prota.vida), True, (255, 255, 255))
    
    andando = False
    
    correndo = (teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]) and prota.folego >= 5

    if correndo :
        vel = prota.velocidade * 2
    
    else:
        vel = prota.velocidade

    # As teclas do jogo: WASD ou as setinhas
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        prota.x += vel
        andando = True
        
    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        prota.x -= vel
        andando = True
        
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        prota.y -= vel
        andando = True
        
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        prota.y += vel
        andando = True
        
    if correndo and andando:
        prota.folego -= 1
        
    elif not correndo:
        if prota.folego < prota.folego_max:
            prota.folego += 0.5
        
    
    # limita o mapa em todas as bordas

    if prota.x > LARGURA - prota.tamanho:
        prota.x = LARGURA - prota.tamanho

    if prota.x < 0:
        prota.x = 0

    if prota.y > ALTURA - prota.tamanho:
        prota.y = ALTURA - prota.tamanho

    if prota.y < 0:
        prota.y = 0

    #tala preta
    tela.fill((0, 0, 0))

    #Quadrado
    pygame.draw.rect(tela, (234, 123, 87), (prota.x, prota.y, prota.tamanho, prota.tamanho))

    tela.blit(texto, (10, 10))
    
    pygame.display.update()

             
pygame.quit()