import pygame
import pygame_gui
from pathlib import Path
from ui.game_view import GameView


def main():
    pygame.init()
    width, height = 900, 650
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Test GameView")

    # Ścieżka do Twojego motywu (dostosuj nazwę pliku, jeśli jest inna)
    theme_path = Path("ui/thema/thema.json")
    if theme_path.exists():
        gui_manager = pygame_gui.UIManager((width, height), str(theme_path))
    else:
        gui_manager = pygame_gui.UIManager((width, height))

    # Inicjalizacja i zbudowanie widoku gry
    word = "_A_D_A_M"
    category = "ZWIERZE"

    game_view = GameView(gui_manager, width=width, height=height, screen=screen)
    game_view.new_game(category=category,maked_word=word)
    game_view.build()

    clock = pygame.time.Clock()
    running = True

    while running:
        time_delta = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            gui_manager.process_events(event)

            # Jeśli masz już handle_event w GameView, odkomentuj poniższą linię:
            action = game_view.handle_event(event)
            if action == "Menu":
                game_view.reset_state()
                game_view.hide()
            elif action:
                game_view.update_state(last_letter=action, maked_word="_ _ _ _ _", errors=1, is_correct=False )

        gui_manager.update(time_delta)

        # Tło okna (dopasowane do ciemnego motywu)
        screen.fill((30, 35, 45))

        # Jeśli masz już metodę draw() w GameView, odkomentuj:
        # game_view.draw(screen)
     
        gui_manager.draw_ui(screen)
        game_view.draw()
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()