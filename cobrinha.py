import pygame
import random

pygame.init ()

#config

LARGURA, ALTURA = 600,400
TAMANHO = 20
VELOCIDADE = 10

tela = pygame.display.set_mode((LARGURA,ALTURA))
pygame.display.set_caption("Jogo da Cobrinha")
relogio = pygame.time.Clock()


#Estado inicial

cobra = [(300,200)]
direcao = (TAMANHO, 0)
comida = (random.randrange(0,LARGURA, TAMANHO), random.randrange(0,ALTURA,TAMANHO))



rodando = True

while rodando:

#1 evento (teclado )
	for evento in pygame.event.get():
		if evento.type == pygame.QUIT:
			rodando = False
		if evento.type == pygame.KEYDOWN:
			if evento.key == pygame.K_UP and direcao != (0, TAMANHO):
			   direcao = (0, -TAMANHO)
			if evento.key == pygame.K_DOWN and direcao != (0,-TAMANHO):
			   direcao = (0,TAMANHO)
			if evento.key == pygame.K_LEFT and direcao != (TAMANHO,0):
			   direcao = (-TAMANHO, 0)
			if evento.key == pygame.K_RIGHT and direcao != (-TAMANHO,0):
			   direcao = (TAMANHO, 0)


#2. MOVER A COBRA
	cabeca = (cobra[0][0] + direcao[0], cobra[0][1] + direcao [1])
	cobra.insert (0,cabeca)
#COMEU A COMIDA?

	if cabeca == comida:
	    comida = (random.randrange(0, LARGURA, TAMANHO),
		      random.randrange(0,ALTURA, TAMANHO))
	else:
	     cobra.pop()

#4 Bateu na parede ou em si mesmo?


	if (cabeca[0] < 0 or cabeca[0] >= LARGURA or
		cabeca[1] < 0 or cabeca[1] >= ALTURA or
		cabeca in cobra [1:]):
	   print("Colidiu em:", cabeca, "cobra",cobra)
	   rodando = False


#desenhar 

	tela.fill ((0,0,0))
	for parte in cobra:
		pygame.draw.rect(tela,(0,255,0), (*parte, TAMANHO, TAMANHO))
	pygame.draw.rect(tela,(255,0,0), (*comida,TAMANHO,TAMANHO))
	pygame.display.flip()
	relogio.tick(VELOCIDADE)
pygame.quit()





