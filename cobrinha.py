import pygame
import random

pygame.init()

# Config
LARGURA, ALTURA = 600, 400
TAMANHO = 20
VELOCIDADE = 10
COR_FUNDO = (20, 30, 50)
COR_BORDA = (255, 255, 255)
ARQUIVO_RECORDE = "recorde.txt"

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Cobrinha")
relogio = pygame.time.Clock()
fonte_placar = pygame.font.Font(None, 28)


def carregar_recorde():
    try:
        with open(ARQUIVO_RECORDE) as f:
            return int(f.read())
    except (OSError, ValueError):
        return 0


def salvar_recorde(valor):
    with open(ARQUIVO_RECORDE, "w") as f:
        f.write(str(valor))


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


def tela_game_over(tela, pontos, recorde):
    fonte_grande = pygame.font.Font(None, 64)
    fonte = pygame.font.Font(None, 32)
    centro_x, centro_y = tela.get_rect().center

    tela.fill(COR_FUNDO)
    textos = [
        (fonte_grande, "Game Over", (220, 50, 50), -50),
        (fonte, f"Pontos: {pontos}", (255, 255, 255), 10),
        (fonte, f"Recorde: {recorde}", (255, 215, 0), 40),
        (fonte, "R = reiniciar   Q = sair", (180, 180, 180), 90),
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


recorde = carregar_recorde()
cobra, direcao, comida = estado_inicial()
rodando = True

while rodando:
    # Teclado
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
        pontos = len(cobra) - 1
        if pontos > recorde:
            recorde = pontos
            salvar_recorde(recorde)
        if tela_game_over(tela, pontos, recorde):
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
    tela.fill(COR_FUNDO)
    pygame.draw.rect(tela, (220, 50, 50), (*comida, TAMANHO, TAMANHO))
    for parte in cobra:
        pygame.draw.rect(tela, (50, 200, 50), (*parte, TAMANHO, TAMANHO))
    pygame.draw.rect(tela, COR_BORDA, (0, 0, LARGURA, ALTURA), 4)
    placar = fonte_placar.render(
        f"Pontos: {len(cobra) - 1}   Recorde: {recorde}", True, (255, 255, 255))
    tela.blit(placar, (10, 10))
    pygame.display.flip()
    relogio.tick(VELOCIDADE + (len(cobra) - 1) // 3)

pygame.quit()
