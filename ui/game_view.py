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
        self.letter_box  = None
        self.letters_btn = dict()


    def build(self):
        center_x = width // 2
        

        self.letter_box = pygame_gui.elements.UIPanel(
            relative_rect = pygame.Rect((center_x - 100, 300), (220 ,300))
            manager=self.gui_manager
        )
        self._btn_letters()

    
    def _btn_letters(self):

        rows = ["ABCDEFGHIJ", "KLMNOPRSTU", "WXYZĄĆĘŁŃÓŚŹŻ"]

        for r_idx, row in enumerate(rows):
            for c_idx, val in enumerate(row):
                btn = pygame.elements.UIButton(
                    relative_rect=pygame.Rect((r_idx * 40, c_idx * 40), (40, 40 )),
                    text=val,
                    manager=self.gui_manager,
                    container=self.letter_box
                )
                self.letters_btn[val] = btn
            









        
