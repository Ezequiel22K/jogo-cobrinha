import pygame
import random

pygame.init()

# Config
LARGURA, ALTURA = 600, 400
TAMANHO = 20
VELOCIDADE = 10

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Cobrinha")
relogio = pygame.time.Clock()


def nova_comida(cobra):
    while True:
        posicao = (random.randrange(0, LARGURA, TAMANHO),
                   random.randrange(0, ALTURA, TAMANHO))
        if posicao not in cobra:
            return posicao


def estado_inicial():
    cobra = [(300, 200)]
    direcao = (TAMANHO, 0)
    return cobra, direcao, nova_comida(cobra)


def tela_game_over(tela, pontos):
    fonte_grande = pygame.font.Font(None, 64)
    fonte = pygame.font.Font(None, 32)
    centro_x, centro_y = tela.get_rect().center

    tela.fill((0, 0, 0))
    textos = [
        (fonte_grande, "Game Over", (220, 50, 50), -50),
        (fonte, f"Pontos: {pontos}", (255, 255, 255), 10),
        (fonte, "R = reiniciar   Q = sair", (180, 180, 180), 60),
    ]
    for f, texto, cor, desloc in textos:
        img = f.render(texto, True, cor)
        tela.blit(img, img.get_rect(center=(centro_x, centro_y + desloc)))
    pygame.display.flip()

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    return True
                if evento.key == pygame.K_q:
                    return False
        pygame.time.wait(50)


cobra, direcao, comida = estado_inicial()
rodando = True

while rodando:
    # Teclado (só uma virada por passo, para a cobra não voltar sobre si mesma)
    nova_direcao = direcao
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN and nova_direcao == direcao:
            if evento.key == pygame.K_UP and direcao[1] == 0:
                nova_direcao = (0, -TAMANHO)
            elif evento.key == pygame.K_DOWN and direcao[1] == 0:
                nova_direcao = (0, TAMANHO)
            elif evento.key == pygame.K_LEFT and direcao[0] == 0:
                nova_direcao = (-TAMANHO, 0)
            elif evento.key == pygame.K_RIGHT and direcao[0] == 0:
                nova_direcao = (TAMANHO, 0)
    direcao = nova_direcao

    if not rodando:
        break

    # Movimento
    cabeca = (cobra[0][0] + direcao[0], cobra[0][1] + direcao[1])

    # Batida na parede ou no corpo
    bateu_parede = not (0 <= cabeca[0] < LARGURA and 0 <= cabeca[1] < ALTURA)
    if bateu_parede or cabeca in cobra[:-1]:
        if tela_game_over(tela, len(cobra) - 1):
            cobra, direcao, comida = estado_inicial()
        else:
            rodando = False
        continue

    cobra.insert(0, cabeca)
    if cabeca == comida:
        comida = nova_comida(cobra)
    else:
        cobra.pop()

    # Desenho
    tela.fill((0, 0, 0))
    pygame.draw.rect(tela, (220, 50, 50), (*comida, TAMANHO, TAMANHO))
    for parte in cobra:
        pygame.draw.rect(tela, (50, 200, 50), (*parte, TAMANHO, TAMANHO))
    pygame.display.flip()
    relogio.tick(VELOCIDADE)

pygame.quit()
