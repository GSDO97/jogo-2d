
import pygame
from menu import Menu
from const import width, height

import sys
import pygame
from menu import Menu
from const import width, height
import os
# Mostra o diretório atual (apenas para debug, pode remover na versão final)
#print(os.getcwd())
pygame.init()# inicia o pygame
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Meu Jogo 2D")          # Cria a janela do jogo com as  dimensões definidas em const.py

estado = "menu" # Define o estado inicial do jogo como "menu"
# Loop principal do jogo
while True:
    if estado == "menu":
        menu = Menu(window)
        choice = menu.run()
        print("Você escolheu:", choice)
        if choice == "play1":
            estado = "play1"
        elif choice == "exit":
            pygame.quit()
            sys.exit()

    elif estado == "play1":
        from game import Game
        game = Game(window)
        resultado = game.run()
        if resultado == "menu":
            estado = "menu"       