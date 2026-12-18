import pygame
import pygame_gui
from ui.animation.animations import Animation
from ui.hangman_draw import HagmanDrawer
from pygame_gui.core import ObjectID


class GameView:
    def __init__(self, UIManager, width: int = 900, height: int = 650, screen: pygame.Surface ):
        self.gui_manager = UIManager
        self.width = width
        self.height = height
        self.screen = screen
        self.alph = set("AĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ")

        self.btn_menu = None
        self.textbox_category = None
        self.

    
    def build(self):


        
