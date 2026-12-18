import pygame
import pygame_gui
class HagmanDrawer:
    def __init__(self, width :int = 300, height :int = 300):
        self.steps = []
        self._load_steps()
        self.width = width
        self.height = height
    
    def _load_steps(self):
        for i in range(8):
            img = pygame.image.load(f"./hangman_steps/step_{i}.svg").convert_alpha()
            img = pygame.transform.smoothscale(img, (self.width, self.height))
            self.steps.append(img)

    def draw(self, errors :int, screen: pygame.Surface, pos :tuple(int, int) = (150 , 20)):
        index = min(errors, len(self.steps) -1)
        screen.blit(self.steps[index], (pos))



