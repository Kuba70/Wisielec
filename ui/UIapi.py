import pygame
import pygame_gui

from ui.menu_view import MenuView
from ui.game_view import GameView
from ui.game_over_view import GameOverView

class ScreenManager:
    def __init__(self, width: int = 900, height: int = 650, title: str = "Wisielec"):
        pygame.init()

        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        #self.bg_color = (30, 35, 40)

        self.gui_manager = pygame_gui.UIManager((width, height), "./ui/thema/thema.json")

        self.menu_view = MenuView(UIManager=self.gui_manager, screen=self.screen, width=width, height=height)
        self.game_view = GameView(UIManager=self.gui_manager, screen=self.screen, width=width, height=height)
        self.game_over_view = GameOverView(UIManager=self.gui_manager, screen=self.screen, width=width, height=height)

        self.current_view = None

    def build_menu_view(self, top_scores: list[str], categories: list[str]):
        self.menu_view.build(top_scores=top_scores, categories=categories)
        self.current_view = self.menu_view

    def build_game_view(self):
        self.game_view.build()
        self.current_view = self.game_view

    def build_game_over_view(self):
        self.game_over_view.build()
        self.current_view = self.game_over_view

    
    def update_game(self, maked_word: str, errors : int, last_letter : str, is_correct: bool
    ):
        if self.current_view is self.game_view:
            self.current_view.update_state(maked_word=maked_word, errors=errors, last_letter=last_letter, is_correct=is_correct)    
    

    def tick(self, fps: int = 60) -> float:
        # fps / 1000ms 16ms 0.016 s limiter klatek
        return self.clock.tick(fps) / 1000.0

    def handle_event(self, event : pygame.event.Event):
        self.gui_manager.process_events(event)

        if self.current_view is not  None:
            return self.current_view.handle_event(event)

        return None
    
    def update(self, time_delta: float):
        self.gui_manger.update(time_delta)

    def draw(self):       
        if self.current_view is not None:
            self.current_view.draw()

        #self.gui_manager.draw_ui(self.screen)    
        #pygame.display.flip()


    def to_switch(self, state: str):
        if state == "Menu":
            self.current_view.hide()
            self.current_view = self.menu_view
            self.current_view.show()
        elif state == "Game":
            self.current_view.hide()
            self.current_view = self.game_view
            self.current_view.show()
        elif state == "GameOver":
            self.current_view.hide()
            self.current_view = self.game_over_view
            self.current_view.show()

    def update_menu(self, scores: int, status : str):
        if self.current_view == self.menu_view:
            self.current_view.update_result(scores=scores, status=status)

    def hide_all(self):
        self.menu_view.hide()
        self.game_over_view.hide()
        self.game_view.hide()


    def new_game(self, category: str, maked_word: str):
        if self.current_view is self.game_view:
            self.current_view.new_game(category=category, maked_word=maked_word)

        self.game_over_view.reset_nickname_btn()


    def update_result(self, scores: int, status: str, word : str):
        if self.current_view is self.game_over_view:
            return self.current_view.update_result(scores=scores, status=status, word=word)

    def update_score_table(self, top_scores: list[str]):
        if self.current_view is self.menu_view:
            return self.current_view.update_score_table(top_scores=top_scores)

    def update_time(self, time: float):
        if self.current_view is self.game_view:
            self.current_view.update_time(time=time)
            
    def quit(self) -> None:
        pygame.quit()


