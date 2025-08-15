import pygame, sys

pygame.init()
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Teste Pygame - Halloween 2025")

fonte = pygame.font.SysFont(None, 48)
clock = pygame.time.Clock()

rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            rodando = False

    tela.fill((10, 10, 10))
    texto = fonte.render("🎃 Halloween 2025 - Pressione ESC", True, (255, 140, 0))
    rect = texto.get_rect(center=(LARGURA//2, ALTURA//2))
    tela.blit(texto, rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit(0)
