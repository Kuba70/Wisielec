import pygame
import pygame_gui
from ui.menu_view import MenuView
from pathlib import Path
import pygame_gui

# Jeśli ten kod jest w ui/screen_manager.py:
BASE_DIR = Path(__file__).resolve().parent.parent          # folder ui/
THEME_PATH = BASE_DIR /"ui" / "thema" / "thema.json"      # ui/thema/thema.json



#To pislao AI

# --- KONFIGURACJA OKNA ---
WIDTH, HEIGHT = 900, 650

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Podgląd UI — Wisielec")
clock = pygame.time.Clock()
gui_manager = pygame_gui.UIManager((WIDTH, HEIGHT), str(THEME_PATH))


# --- TESTOWE DANE (udają bazę danych) ---
fake_categories = ["Zwierzęta", "Programowanie", "Geografia", "Filmy"]
fake_top_scores = [
    ("Kuba", 2450),
    ("Ania", 1980),
    ("Marek", 1500),
    ("Kuba", 2450),
    ("Ania", 1980),
    ("Marek", 1500),
    ("Kuba", 2450),
    ("Ania", 1980),
    ("Marek", 1500),
    ("Kuba", 2450),
    ("Ania", 1980),
    ("Marek", 1500),
    
]

# --- TWORZYMY I BUDUJEMY WIDOK ---
view = MenuView(gui_manager, WIDTH, HEIGHT)
view.build(fake_categories, fake_top_scores)

# --- PĘTLA PODGLĄDU ---
running = True
while running:
    time_delta = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        gui_manager.process_events(event)

        # Wypisujemy w konsoli to, co zwróci Twój widok (jeśli już masz handle_event)
        if hasattr(view, "handle_event"):
            action = view.handle_event(event)
            if action is not None:
                print("Widok zwrócił akcję:", action)

    gui_manager.update(time_delta)

    # Rysowanie
    screen.fill((30, 35, 45))
    view.draw_title(screen)
    gui_manager.draw_ui(screen)
   

    pygame.display.flip()

pygame.quit()
