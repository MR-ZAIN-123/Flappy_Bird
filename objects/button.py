import pygame.sprite
import pygame

from layer import Layer


class Button(pygame.sprite.Sprite):
    def __init__(self, text, center_pos, action, *groups,
                 bg_color=(30, 144, 255), hover_color=(65, 150, 255), text_color=(255, 255, 255)):
        self._layer = Layer.UI
        self.text = text
        self.action = action
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font = pygame.font.SysFont(None, 36)
        padding_x = 20
        padding_y = 10

        # initial surface size based on text
        text_surf = self.font.render(self.text, True, self.text_color)
        w = text_surf.get_width() + padding_x * 2
        h = text_surf.get_height() + padding_y * 2

        self.base_size = (w, h)
        self.image = pygame.Surface(self.base_size, pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=center_pos)

        # state
        self.hovered = False
        self.pressed = False

        super().__init__(*groups)

        # render initial
        self._render()

    def _render(self):
        # draw rounded rect background
        radius = 8
        color = self.hover_color if self.hovered else self.bg_color
        self.image.fill((0, 0, 0, 0))
        pygame.draw.rect(self.image, color, self.image.get_rect(), border_radius=radius)

        # subtle border
        pygame.draw.rect(self.image, (255, 255, 255, 40), self.image.get_rect(), width=1, border_radius=radius)

        # shadow effect when not pressed
        if not self.pressed:
            shadow = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
            shadow.fill((0, 0, 0, 40))
            self.image.blit(shadow, (0, 3))

        # render text centered
        text_surf = self.font.render(self.text, True, self.text_color)
        tx = (self.image.get_width() - text_surf.get_width()) // 2
        ty = (self.image.get_height() - text_surf.get_height()) // 2
        # offset when pressed to simulate depth
        if self.pressed:
            ty += 2
        self.image.blit(text_surf, (tx, ty))

    def update(self, *args):
        # update hover state based on mouse position
        pos = pygame.mouse.get_pos()
        was_hovered = self.hovered
        self.hovered = self.rect.collidepoint(pos)
        if was_hovered != self.hovered:
            self._render()

    def on_mouse_down(self):
        self.pressed = True
        self._render()

    def on_mouse_up(self):
        was_pressed = self.pressed
        self.pressed = False
        self._render()
        # if mouse is still over button, trigger click
        if self.rect.collidepoint(pygame.mouse.get_pos()) and was_pressed:
            self.on_click()

    def on_click(self):
        pygame.event.post(pygame.event.Event(pygame.USEREVENT, {"action": self.action}))
