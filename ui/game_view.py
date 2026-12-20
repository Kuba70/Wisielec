import pygame
import pygame_gui
from ui.animations.animation import Animations
from ui.animations.hangman_draw import HagmanDrawer
from pygame_gui.core import ObjectID

class GameView:
    def __init__(self, UIManager, screen: pygame.Surface ,width: int = 900, height: int = 650 ):
        self.gui_manager = UIManager
        self.width = width
        self.height = height
        self.screen = screen
        self.alph = set("AĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ")
        self.hagman_drawer = HagmanDrawer()
        self.category = ""
        self.maked_word = None
        self.word_font = pygame.font.SysFont("dejavusans", 42, bold=True)
        self.errors = 0

        self.btn_time = None
        self.btn_menu = None  
        self.textbox_category = None
        self.letter_box  = None     
        self.letters_btn = dict()
        self.category_label= None
        self.maked_word_label = None
        self.ui_elements = list()


    def build(self):
        center_x = self.width // 2

        self.letter_box = pygame_gui.elements.UIPanel(
            relative_rect = pygame.Rect((center_x - 300, 400), (550,180)),
            manager=self.gui_manager
        )
        self._btn_letters()


        self.btn_time = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((center_x - 400, 10), (100, 50)),
            text="",
            manager=self.gui_manager,
            object_id="@category_label"
        )

        self.category_label = pygame_gui.elements.UILabel(
            relative_rect= pygame.Rect((center_x - 230, 10), (400, 50)),
            text=self.category,
            manager=self.gui_manager,
            object_id="@category_label"
        )

        self.btn_menu = pygame_gui.elements.UIButton( 
            relative_rect=pygame.Rect((center_x + 200  , 20) , (200, 30)),
            text="Zakończ Gre",
            manager=self.gui_manager
        )

        self.ui_elements.append(self.btn_time)
        self.ui_elements.append(self.btn_menu)
        self.ui_elements.append(self.category_label)
        self.ui_elements.append(self.letter_box)
    
    def _btn_letters(self):

        rows = ["ABCDEFGHIJK", "LMNOPRSTUWX", "YZĄĆĘŁŃÓŚŹŻ"]

        for r_idx, row in enumerate(rows):
            for c_idx, val in enumerate(row):
                btn = pygame_gui.elements.UIButton(
                    relative_rect=pygame.Rect(((c_idx * 44) + 30, (r_idx * 44) + 20), (44, 44 )),
                    text=val,
                    manager=self.gui_manager,
                    container=self.letter_box
                )
                self.letters_btn[val] = btn
    
    def draw(self):
        self.hagman_drawer.draw(errors=self.errors, screen=self.screen)
        self._draw_word()
        
    

    def handle_event(self, event : pygame.event.Event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.btn_menu:
                return "Menu"  # <--- Trzeba to zrobic, ale nie mam pomyslu jak, trzeba przerobic UIapi metode hanle_event() pewnie

            if event.ui_element.text in self.letters_btn:
                return "answer", event.ui_element.text

        if event.type == pygame.KEYDOWN:
            if event.unicode.upper() in self.letters_btn:
                return "answer",event.unicode.upper()
            
    def _draw_word(self):
        word_surface = self.word_font.render(
        self.maked_word,
        True,                
        (248, 250, 252)      
    )   # zamienia tekst na obraz
   
        word_rect = word_surface.get_rect(center=((self.width // 2), 330))
        self.screen.blit(word_surface, word_rect)

    def update_state(self, maked_word : str, last_letter: str, errors: int, is_correct: bool):
        self.maked_word = maked_word
        self.errors = errors
        self._mark_letter(last_letter, is_correct)



    def _mark_letter(self, letter: str, is_correct : bool):

        if is_correct is not None:
            btn = self.letters_btn[letter]
            new_class = "@btn_correct" if is_correct else "@btn_wrong"
            btn.change_object_id(new_object_id=new_class)

            btn.disable()
            btn.rebuild()

    def reset_state(self):
        self.errors = 0 
        self.maked_word  = ""
        self._reset_btn()

    def _reset_btn(self):
        for btn in self.letters_btn.values():
            btn.change_object_id(new_object_id= None)
            btn.enable()
            btn.rebuild()

    def new_game(self, category: str, maked_word: str):
        self.reset_state()
        self.category = category
        self.maked_word = maked_word
        self._set_category()

    def _set_category(self):
        self.category_label.set_text(self.category)


    def update_time(self, time: float):
        self.btn_time.set_text(str(time))

    def show(self):
        for element in self.ui_elements:
            element.show()

    def hide(self):
        for element in self.ui_elements:
            element.hide()












        
