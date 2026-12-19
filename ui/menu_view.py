import pygame_gui
import pygame
import math
from ui.animations.animation import Animations
from pygame_gui.core import ObjectID
class MenuView:
    def __init__(self, UIManager, width : int, height: int ):
        self.gui_manager = UIManager

        self.width = width
        self.height = height

        self.title_font = pygame.font.SysFont("dejavusans", 56, bold = True)

        self.btn_start = None
        self.dropdown_category = None
        self.textbox_scores = None
        self.title_time = 0.0
        self.anim = Animations()

        self.selected_category = None
        self.ui_elements = list()


    def build(self, categories: list(), top_scores: list()):

        center_x = self.width // 2
        
        options = categories if categories else ["Brak kategorii"]
        self.selected_category = options[0]
        
        #wybor kateogorii 
        self.dropdown_category = pygame_gui.elements.UIDropDownMenu(
            options_list=options,
            starting_option=self.selected_category,
            relative_rect=pygame.Rect((center_x- 150, 250) , (300, 45)),  # x, y , szerokosc, wyokosc 
            manager=self.gui_manager
        )

        #przycisk do startu gry

        self.btn_start = pygame_gui.elements.UIButton(
            text="START GRY",
            relative_rect=pygame.Rect((center_x - 100, 320), (200, 55)),
            manager=self.gui_manager

        )

        #tabela graczya
        self.textbox_scores = pygame_gui.elements.UIScrollingContainer(
            relative_rect=pygame.Rect(center_x - 230, 20, 420, 220),
            manager=self.gui_manager
            )
        self._set_textbox(top_scores)
        self.ui_elements.append(self.dropdown_category)
        self.ui_elements.append(self.btn_start)
        self.ui_elements.append(self.textbox_scores)
       


    def _set_textbox(self, top_scores: list()):
        self.textbox_scores.set_scrollable_area_dimensions((400, (len(top_scores) +1) * 35))
        self._draw_row(
            row_idx=0,
            row=("Ranking", "Nazwa", "Punkty"),
            styl_id="@table_header"
        )

        for r_idx, row in enumerate(top_scores, start=1):
            styl_id = "@row_even" if r_idx %2 == 0 else "@row_odd"
            self._draw_row(
                row_idx=r_idx,
                row=(r_idx, ) +row,
                styl_id=styl_id
            )
        
    def _draw_row(self, row_idx: int , row: set(), styl_id: str()):

        for c_idx, column in enumerate(row):

            pygame_gui.elements.UILabel(
                relative_rect=pygame.Rect(c_idx * 130, row_idx * 35, 130, 35),
                text=str(column),
                manager=self.gui_manager,
                container=self.textbox_scores,
                object_id=ObjectID(class_id=styl_id)
                )
    def handle_event(self, event: pygame.event.Event) -> str() | None:
        
        if event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED:
            if event.ui_element == self.dropdown_category:
                self.selected_category = event.text


        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.btn_start:
               return self.selected_category
    
    def draw_title(self, screen: pygame.Surface):
        center_x = self.width //2
        self.anim.floating_title(
            screen=screen,
            text="W I S I E L E C",
            font=self.title_font,
            center=(center_x ,500)
        )

    def hide(self):
        for element in self.ui_elements:
            element.hide()

    def show(self):
        for element in self.ui_elements:
            element.show()

    
