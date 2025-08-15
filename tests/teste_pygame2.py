import pygame
import random
import sys

# Inicializa o Pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Derrote a Bruxa - Halloween")

# Cores
PRETO = (0, 0, 0)
LARANJA = (255, 140, 0)

# FPS
clock = pygame.time.Clock()

# Carregar imagens (use imagens reais depois)
# Para teste, vamos criar superfícies coloridas
bruxa_img = pygame.Surface((100, 150))
bruxa_img.fill((150, 0, 150))  # roxo

feitiço_img = pygame.Surface((40, 40))
feitiço_img.fill((0, 255, 255))  # ciano

# Posição da bruxa (fixa)
bruxa_x = 50
bruxa_y = ALTURA // 2 - 75

# Posição inicial do feitiço
feitiço_x = random.randint(200, LARGURA - 50)
feitiço_y = -40
velocidade_feitiço = 3

# Loop principal
while True:
    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Lógica do feitiço
    feitiço_y += velocidade_feitiço
    if feitiço_y > ALTURA:
        feitiço_x = random.randint(200, LARGURA - 50)
        feitiço_y = -40

    # Desenho
    tela.fill(PRETO)  # fundo preto
    pygame.draw.rect(tela, LARANJA, (0, 0, LARGURA, ALTURA), 10)  # borda laranja
    tela.blit(bruxa_img, (bruxa_x, bruxa_y))
    tela.blit(feitiço_img, (feitiço_x, feitiço_y))

    pygame.display.flip()
    clock.tick(60)
