import pygame
import pygame_gui
from pygame_gui.core import ObjectID
from ui.animations.animation import Animations
class GameOverView:

    def __init__(self, UIManager, screen: pygame.surface, width :int = 900, height :int = 650):
        self.gui_manager = UIManager
        self.width = width
        self.height = height
        self.screen = screen
        self.title_font = pygame.font.SysFont("dejavusans", 56, bold = True)
        self.anim = Animations()
        self.textbox_nick = None
    
        self.btn_ok = None
        self.result_box = None
        self.score_box = None
        self.word_box = None
        self.ui_elements = list()


    def build(self):
        center_x = self.width // 2
       

        self.result_box = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((center_x - 140, 100), (300, 69)),
            text="",
            manager=self.gui_manager,
            object_id=None
        )
        self.score_box = pygame_gui.elements.UILabel(
                relative_rect=pygame.Rect((center_x - 140, 200), (300, 50)),
                text="",
                manager=self.gui_manager,
                object_id="@category_label"
                )

        self.textbox_nick = pygame_gui.elements.UITextEntryLine(
                relative_rect=pygame.Rect((center_x - 100, 250 ) , (200, 50)),
                placeholder_text="Wpisz swoja nazwe... ",
                manager=self.gui_manager
        
                )
        
        self.btn_ok = pygame_gui.elements.UIButton(
                relative_rect= pygame.Rect((center_x - 100, 310) , (200, 50)),
                text="Zapisz",
                manager= self.gui_manager
                )

        self.word_box = pygame_gui.elements.UILabel(
            relative_rect= pygame.Rect((center_x- 250, 400), (500, 50)),
            text="",
            manager=self.gui_manager,
            object_id="@category_label"
        )

        self.ui_elements.append(self.word_box)
        self.ui_elements.append(self.score_box)
        self.ui_elements.append(self.result_box)
        self.ui_elements.append(self.textbox_nick)
        self.ui_elements.append(self.btn_ok)


    def show(self):
        for element in self.ui_elements:
            element.show()

    def hide(self):
        for element in self.ui_elements:
            element.hide()

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.btn_ok:
                return "Menu", self.textbox_nick.get_text()
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return "Menu", self.textbox_nick.get_text()

    def update_result(self, scores: int, status: str, word: str):

        styl_id = "@win_label" if status == "Wygrana" else "@loss_label"
        self.result_box.set_text(status)
        self.result_box.change_object_id(styl_id)
        self.score_box.set_text(f"Twój wynik to : {scores}")
        self._upgrade_word(status=status, word=word)

    def _upgrade_word(self, word, status):
        if status == "Wygrana":
            self.word_box.set_text("")

        else:
            self.word_box.set_text(f"Haslo to: {word}")

    def reset_nickname_btn(self):
        self.textbox_nick.set_text("")


    def draw(self):
        return None




        

