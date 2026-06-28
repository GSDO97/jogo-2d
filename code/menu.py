import pygame.image
from const import black,white,red,width,height
import sys
class Menu:
    def __init__(self, window):
        self.window = window
        self.menu_option = ("play1", "exit",)
        self.font = pygame.font.SysFont(None, 50)
        self.surf = pygame.image.load('fotos e sons do jogo\\fundo_menu.png').convert_alpha()
    def menu_text(self, text, size, color, x, y):
        font = pygame.font.Font('fotos e sons do jogo\\font.otf', 40)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect(center=(x, y))
        self.window.blit(text_surface, text_rect)
    
    def run(self):
        # Exibe o menu principal com opções e comandos do jogo
        menu_option = 0
        pygame.mixer_music.load('fotos e sons do jogo\\music_fundo.wav')
        pygame.mixer_music.play(-1)
        while True:
            self.window.blit(self.surf, (0, 0))
            self.menu_text("Menu", 50, black, (width/2), 45)
            for i in range(len(self.menu_option)):
                if i == menu_option:
                    self.menu_text(self.menu_option[i], 70, red, (width/2), 100 + i * 50)
                else:
                    self.menu_text(self.menu_option[i], 70, white, (width/2), 100+ i * 50)
                fonte_controles = pygame.font.SysFont("Arial", 22)

                texto = fonte_controles.render("← → Mover    ↑ Pular    SPACE Atirar", True, white)
                self.window.blit(texto, (130, 175))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        menu_option = (menu_option - 1) % len(self.menu_option)
                    elif event.key == pygame.K_DOWN:
                        menu_option = (menu_option + 1) % len(self.menu_option)
                    elif event.key == pygame.K_RETURN:
                        return self.menu_option[menu_option]        