import pygame

class GameOver:
    def __init__(self):
         # Define as fontes personalizadas para os textos principais e secundários
         self.fonte = pygame.font.Font("fotos e sons do jogo/font.otf", 60)
         self.fonte_pequena = pygame.font.Font("fotos e sons do jogo/font.otf", 30)

    def desenhar(self, window, venceu, width, height):
        window.fill((0, 0, 0))
# Limpa a tela e desenha a mensagem de vitória ou derrota
        if venceu:
            texto = self.fonte.render("VOCÊ VENCEU!", True, (0, 255, 0))
        else:
            texto = self.fonte.render("GAME OVER", True, (255, 0, 0))
# Centraliza o texto principal na tela
        texto_rect = texto.get_rect(center=(width // 2, height // 2 - 40))
        window.blit(texto, texto_rect)
# Mostra instrução para sair (ESC)
        sub_texto = self.fonte_pequena.render("Pressione ESC para sair", True, (255, 255, 255))
        sub_rect = sub_texto.get_rect(center=(width // 2, height // 2 + 40))
        window.blit(sub_texto, sub_rect)