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
        self.bg_color = (30, 35, 40)

        self.gui_manager = pygame_gui.UIManager(width, height)

        self.menu_view = MenuView(UIManager=self.gui_manager, width=width, height=height)
        self.game_view = GameView(UIManager=self.gui_manager, width=width, height=height)
        self.game_over_view = GameOverView(UIManager=self.gui_manager, width=width, height=height)

        self.current_view = None
    
    def show_menu(self, categories: list() ,top_scores : list() ):
        self.gui_manager.clear_and_reset()  # <---  Metoda pygame_gui do czyszczenia okna
        self.current_view = self.menu_view

        self.currnet_view.build(categories=categories , top_scores=top_scores)

    def show_game_view(
        self, maked_word: str, missed_letters : set(), guessed_letters: set(),
    lives_left: int, max_lives : int
    ):
        self.gui_manager.clear_and_reset()
        self.current_view = self.game_view
        
        self.current_view.bulid(maked_word=maked_word, missed_letters=missed_letters, guessed_letters=guessed_letters,
        lives_left=lives_left, max_lives=max_lives
        )
    
    def update_game(self, maked_word: str, missed_letters : set(), guessed_letters: set(),
    lives_left: int, max_lives : int
    ):
        if self.current_view is self.fame_view:
            self.game_view.update_state(masked_word, lives_left, missed)     #  <--- metoda do odswiezania obrazu bez ladowanai okna 
    
    def show_game_over_view(self, scores: int , status: str):
        self.gui_manager.clear_and_reset()
        self.current_view = self.game_over_view

        self.current_view.build(scores=scores, status=status)
    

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
        self.screen.fill(self.bg_color)          
        if self.current_view is not None:
            self.current_view.draw(self.screen)  

        self.gui_manager.draw_ui(self.screen)    
        pygame.display.flip()               

    def quit(self) -> None:
        pygame.quit()


