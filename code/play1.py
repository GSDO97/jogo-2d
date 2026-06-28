



from const import width, height
import pygame

class Play1:
    def __init__(self):
        # Carrega imagens, define posição inicial do jogador e inimigos, atributos de tiro e vida
        self.tiro = pygame.image.load('fotos e sons do jogo\\tiro.png')
        
        self.jogador1 = pygame.image.load('fotos e sons do jogo\\play1.png')
        self.inimigo = pygame.image.load('fotos e sons do jogo\\inimigo.png')
        self.inimigo1 = pygame.image.load('fotos e sons do jogo\\inimigo1.png')
        self.inimigo2 = pygame.image.load('fotos e sons do jogo\\inimigo2.png')
        self.fundo_play = pygame.image.load('fotos e sons do jogo\\cenario_1.png').convert_alpha()
                # Variáveis de controle do jogador, inimigos e tiros
        self.espaco_pressionado = False
        self.player_x = 60
        self.gravidade = 230
        self.player_y = self.gravidade
        self.vel_y = 0
        self.no_chao = True
        
        # Posições iniciais dos inimigos
        self.inimigo_x = width + 50
        self.inimigo_y = 250

        self.inimigo1_x = width + 150
        self.inimigo1_y = 230
        self.inimigo2_x = width + 250
        self.inimigo2_y = 230
        # Configuração do tiro
        self.tiro_x = self.player_x + self.jogador1.get_width()
        self.tiro_y = self.player_y + self.jogador1.get_height() // 2 - self.tiro.get_height() // 2
        self.tiro_velocidade = 30
        self.tiro_disparado = False
        # Vida do jogador e inimigos
        self.vida = 20
        self.inimigo_vida = 10
        self.inimigo1_vida = 10
        self.inimigo2_vida = 10
         # Controle de imunidade após colisão
        self.imune = False
        self.imune_tempo = 0
        self.imune_duracao = 60
        
    def move(self, keys):
             # Movimento do jogador (setas) e pulo
            if keys[pygame.K_LEFT]:
                self.player_x -= 5
            if keys[pygame.K_RIGHT]:
                self.player_x += 5

            if keys[pygame.K_UP] and self.no_chao:
                self.vel_y = -4   
            self.no_chao = False

   
            self.vel_y += 1
            self.player_y += self.vel_y

    
            if self.player_y >= self.gravidade:
                self.player_y = self.gravidade
            self.vel_y = 0
            self.no_chao = True

            if self.player_x < 0:
                self.player_x = 0
            if self.player_x > width - self.jogador1.get_width():
                self.player_x = width - self.jogador1.get_width()
    def move_inimigos(self):
# Movimento automático dos inimigos e reset de posição/vida
    
        self.inimigo_x -= 1
        if self.inimigo_x < self.inimigo.get_width()-900: 
            self.inimigo_x = width + 900
            self.inimigo_vida = 5  

    
        self.inimigo1_x -= 1
        if self.inimigo1_x < self.inimigo1.get_width()-900:
            self.inimigo1_x = width + 500
            self.inimigo1_vida = 10
            

    
        self.inimigo2_x -= 1
        if self.inimigo2_x < self.inimigo2.get_width()-800:
            self.inimigo2_x = width + 600
            self.inimigo2_vida = 15
    def move_tiro(self, keys):
       # Disparo e movimento do tiro (espaço)
        
        if keys[pygame.K_SPACE] and not self.tiro_disparado and not self.espaco_pressionado:
            self.tiro_disparado = True
           
            self.tiro_x = self.player_x  + -400
            self.tiro_y = self.player_y + -95 
            

            self.espaco_pressionado = True
        if not keys[pygame.K_SPACE]:
            self.espaco_pressionado = False

        if self.tiro_disparado:
            self.tiro_x += self.tiro_velocidade
            if self.tiro_x > width:
                self.tiro_disparado = False
    def verificar_colisao_inimigos(self):
        # Detecta colisão do jogador com inimigos e reduz vida
        if self.imune:
            self.imune_tempo += 1
            if self.imune_tempo >= self.imune_duracao:
                self.imune = False
                self.imune_tempo = 0
            return
        jogador_rect = self.jogador1.get_rect(topleft=(self.player_x, self.player_y)).inflate(-10, -75)  # Reduz o tamanho do retângulo do jogador para uma colisão mais precisa
        inimigo_rect = self.inimigo.get_rect(topleft=(self.inimigo_x, self.inimigo_y)).inflate(-10, -10)
        inimigo1_rect = self.inimigo1.get_rect(topleft=(self.inimigo1_x, self.inimigo1_y)).inflate(-10, -10)
        inimigo2_rect = self.inimigo2.get_rect(topleft=(self.inimigo2_x, self.inimigo2_y)).inflate(-10, -10)

        if jogador_rect.colliderect(inimigo_rect):
            self.vida -= 10
            print("Vida do jogador:", self.vida)
            self.inimigo_x = width
            self.imune = True
        if jogador_rect.colliderect(inimigo1_rect):
            self.vida -= 10
            print("Vida do jogador:", self.vida)
            self.inimigo1_x = width
            self.imune = True
        if jogador_rect.colliderect(inimigo2_rect):
            self.vida -= 10
            print("Vida do jogador:", self.vida)
            self.inimigo2_x = width
            self.imune = True
    def verificar_colisao_tiro(self):
        # Detecta colisão do tiro com inimigos e reduz vida deles
        if not self.tiro_disparado:
            return
        tiro_rect = pygame.Rect(
        self.tiro_x,
        self.inimigo1_y,  # altura fixa igual à dos inimigos
        self.tiro.get_width(),
        self.tiro.get_height()
)
      
        inimigo_rect = self.inimigo.get_rect(topleft=(self.inimigo_x, self.inimigo_y)).inflate(-5, -5)
        inimigo1_rect = self.inimigo1.get_rect(topleft=(self.inimigo1_x, self.inimigo1_y)).inflate(-5, -5)
        inimigo2_rect = self.inimigo2.get_rect(topleft=(self.inimigo2_x, self.inimigo2_y)).inflate(-5, -5)
        if 0 < self.inimigo_x < width:
            if tiro_rect.colliderect(inimigo_rect):
                if tiro_rect.colliderect(inimigo_rect):
                    self.inimigo_vida -= 1
            print(">>> TIRO ACERTOU O INIMIGO 0")
            print("Vida:", self.inimigo_vida)
            self.tiro_disparado = False
            self.tiro_x = -100
            self.tiro_y = -100
            
            if self.inimigo_vida <= 0:
                print("Inimigo derrotado!")
                self.inimigo_x = width + 900
                self.inimigo_vida = 5  
            return 
         
        if tiro_rect.colliderect(inimigo1_rect):
            print("Colisão com inimigo 1 detectada!")
            self.inimigo1_vida -= 1
            print("Vida do inimigo 1:", self.inimigo1_vida)
            self.tiro_disparado = False
            self.tiro_x = -100
            self.tiro_y = -100
            if self.inimigo1_vida <= 0:
                print("Inimigo 1 derrotado!")
                self.inimigo1_x = width + 500
                self.inimigo1_vida = 10  # Reinicia a vida do inimigo
            return 
        if tiro_rect.colliderect(inimigo2_rect):
            print("Colisão com inimigo 2 detectada!")
            self.inimigo2_vida -= 1
            print("Vida do inimigo 2:", self.inimigo2_vida)
            self.tiro_disparado = False
            self.tiro_x = -100
            self.tiro_y = -100
            if self.inimigo2_vida <= 0:
                print("Inimigo 2 derrotado!")
                self.inimigo2_x = width + 600
                self.inimigo2_vida = 15  # Reinicia a vida do inimigo
            return
                
    def run(self):
            # Música de fundo do jogo
            self.music_fundo = pygame.mixer_music.load('fotos e sons do jogo/music_play.wav')
            pygame.mixer_music.play(-1) # musica do jogo 
          
        
                    