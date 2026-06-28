import pygame

from menu import Menu
from const import width, height
from play1 import Play1  
from game_over import GameOver

class Game:
    def __init__(self, window):
        self.window = window
        self.play1 = Play1()
        self.velocity = 5
         
        self.window = window
        self.play1 = Play1()
        self.gameover = GameOver()
        self.velocity = 5
    def run(self):
        clock = pygame.time.Clock()
        start_time = pygame.time.get_ticks()
        while True:
            clock.tick(60)  # Limit to 60 FPS
            elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return "menu"

            if self.play1.vida <= 0:
                self.gameover.desenhar(self.window, venceu=False, width=width, height=height)
                pygame.display.flip()
                continue
            if elapsed_time >= 60:   # 60 segundos
                self.gameover.desenhar(self.window, venceu=True, width=width, height=height)
     
                pygame.display.flip()
                continue
                   


            self.window.fill((0, 0, 0))
            self.window.blit(self.play1.fundo_play, (0, 0)) 
            self.window.blit(self.play1.jogador1, (self.play1.player_x, self.play1.player_y)) 
            self.play1.move_inimigos()
            self.window.blit(self.play1.inimigo, (self.play1.inimigo_x, self.play1.inimigo_y))
            self.window.blit(self.play1.inimigo1, (self.play1.inimigo1_x, self.play1.inimigo1_y))
            self.window.blit(self.play1.inimigo2, (self.play1.inimigo2_x, self.play1.inimigo2_y))
            
            #keys = pygame.key.get_pressed()
            #self.play1.move_tiro(keys)
            #self.window.blit(self.play1.tiro, (self.play1.tiro_x, self.play1.tiro_y))
            keys = pygame.key.get_pressed()
            self.play1.move(keys)         
            self.play1.move_tiro(keys)
            if self.play1.tiro_disparado:
                self.window.blit(self.play1.tiro, (self.play1.tiro_x, self.play1.tiro_y))
            self.play1.verificar_colisao_inimigos()
            self.play1.verificar_colisao_tiro()    
            fonte = pygame.font.SysFont("Arial", 30)
            tempo_texto = fonte.render(f"Tempo: {elapsed_time}", True, (255, 255, 255))
            self.window.blit(tempo_texto, (20, 20))
            vida_texto = fonte.render(f"Vida: {self.play1.vida}", True, (255, 0, 0))
            self.window.blit(vida_texto, (20, 50))     
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.play1.player_x -= self.velocity
                    elif event.key == pygame.K_RIGHT:
                        self.play1.player_x += self.velocity
                    elif event.key == pygame.K_UP:
                        self.play1.player_y -= self.velocity
                    elif event.key == pygame.K_DOWN:
                        self.play1.player_y += self.velocity
