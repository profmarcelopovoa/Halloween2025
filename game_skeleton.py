
import pygame, random, sys

pygame.init()

LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Derrote a Bruxa - Esqueleto Aula 1")

PRETO = (0, 0, 0)
LARANJA = (255, 140, 0)
ROXO = (150, 0, 150)
CIANO = (0, 255, 255)

clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 36)

# Placeholders
bruxa_img = pygame.Surface((100, 150), pygame.SRCALPHA)
bruxa_img.fill(ROXO)
feitiço_img = pygame.Surface((40, 40), pygame.SRCALPHA)
feitiço_img.fill(CIANO)

bruxa_x, bruxa_y = 50, ALTURA // 2 - 75
fx = random.randint(200, LARGURA - 50)
fy = -40
vel = 3

rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            rodando = False

    fy += vel
    if fy > ALTURA:
        fx = random.randint(200, LARGURA - 50)
        fy = -40

    tela.fill(PRETO)
    pygame.draw.rect(tela, LARANJA, (0, 0, LARGURA, ALTURA), 10)
    tela.blit(bruxa_img, (bruxa_x, bruxa_y))
    tela.blit(feitiço_img, (fx, fy))

    info = fonte.render("Aula 1: Janela + Feitiço caindo (ESC para sair)", True, LARANJA)
    tela.blit(info, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit(0)
