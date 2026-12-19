import pygame
import pygame_gui
from core.database import Database
from core.enginers import HangmanEngine
from ui.UIapi import ScreenManager

def main():
    width, height = 900, 650
    pygame.init()
    gui_manager = pygame_gui.UIManager((width, height), "./ui/thema/thema.json")
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Wisielec")

    db = Database()
    ui = ScreenManager()
    en = HangmanEngine()

    category = db.get_categories()
    top_winners = db.top_winners()

    ui.show_menu(categories=category, top_scores=top_winners)
    ui.show_game_over_view(status="", scores="")
    ui.show_game_view()




