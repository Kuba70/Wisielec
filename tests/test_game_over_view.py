import pygame
import pygame_gui
from ui.game_over_view import GameOverView


def main():
    pygame.init()
    WIDTH, HEIGHT = 900, 650
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Test GameOverView")
    clock = pygame.time.Clock()

    # Jeśli masz swój motyw, podmień ścieżkę np. "ui/thema.json"
    gui_manager = pygame_gui.UIManager((WIDTH, HEIGHT), "ui/thema/thema.json")

    game_over_view = GameOverView(gui_manager, screen, WIDTH, HEIGHT)
    game_over_view.build(status="Wygrana", scores=2137)
    game_over_view.show()

    running = True
    while running:
        time_delta = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            gui_manager.process_events(event)

            # Test handle_event() - sprawdzenie co zwraca po kliknięciu "Zapisz"
            nick = game_over_view.handle_event(event)
            if nick is not None:
                print(f"Zapisano nick: '{nick}'")
                game_over_view.hide()

        gui_manager.update(time_delta)

        screen.fill((20, 24, 30))
        gui_manager.draw_ui(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()