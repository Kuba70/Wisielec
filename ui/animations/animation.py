import math
import pygame


class Animations:
    """Zestaw gotowych efektów wizualnych dla wszystkich widoków."""

    def __init__(self):
        # Cache na wyrenderowane napisy, żeby nie tworzyć ich od nowa w każdej klatce
        self._text_cache = {}

    def _get_text_surfaces(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        shadow_color: tuple[int, int, int],
    ):
        key = (text, id(font), color, shadow_color)
        if key not in self._text_cache:
            self._text_cache[key] = (
                font.render(text, True, color),
                font.render(text, True, shadow_color),
            )
        return self._text_cache[key]

    def floating_title(
        self,
        screen: pygame.Surface,
        text: str,
        font: pygame.font.Font,
        center: tuple[int, int],
        color: tuple[int, int, int] = (56, 189, 248),
        shadow_color: tuple[int, int, int] = (15, 23, 42),
        amplitude: int = 6,
        speed: float = 400.0,
    ) -> None:
        """Rysuje napis płynnie unoszący się góra-dół z cieniem."""
        title_surf, shadow_surf = self._get_text_surfaces(text, font, color, shadow_color)

        center_x, base_y = center
        offset_y = math.sin(pygame.time.get_ticks() / speed) * amplitude
        current_y = base_y + int(offset_y)

        shadow_rect = shadow_surf.get_rect(center=(center_x + 4, current_y + 4))
        title_rect = title_surf.get_rect(center=(center_x, current_y))

        screen.blit(shadow_surf, shadow_rect)
        screen.blit(title_surf, title_rect)

    # Tu możesz potem dopisywać kolejne metody, np.:
    # def pulse_text(self, screen, ...): ...
    # def shake_offset(self, ...): ...