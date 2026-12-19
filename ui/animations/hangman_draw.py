import pygame
import pygame_gui
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # zawsze wskazuje na ~/Pulpit/wisielec
class HagmanDrawer:
    def __init__(self, width :int = 300, height :int = 300):
        self.steps = []
        self.width = width
        self.height = height
        self._load_steps()
    def _load_steps(self):
        for i in range(8):
            img = pygame.image.load(f"{BASE_DIR}/animations/hangman_steps/step_{i}.svg").convert_alpha()
            img = pygame.transform.smoothscale(img, (self.width, self.height))
            self.steps.append(img)

    def draw(self, errors :int, screen: pygame.Surface, pos :tuple(int, int) = (270 , 20)):
        index = min(errors, len(self.steps) -1)
        screen.blit(self.steps[index], (pos))



