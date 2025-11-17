import pygame.sprite

import assets
import configs
from layer import Layer
from objects.button import Button


class GameOverMessage(pygame.sprite.Sprite):
    def __init__(self, *groups):
        self._layer = Layer.UI
        self.image = assets.get_sprite("gameover")
        self.rect = self.image.get_rect(center=(configs.SCREEN_WIDTH / 2, configs.SCREEN_HEIGHT / 2))
        super().__init__(*groups)

        # create Restart and Exit buttons below the gameover image
        cx = configs.SCREEN_WIDTH / 2
        cy = self.rect.bottom + 40
        gap = 120

        Button("Restart", (cx - gap / 2, cy), "restart", *groups)
        Button("Exit", (cx + gap / 2, cy), "exit", *groups)
