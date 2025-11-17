import pygame
from pathlib import Path

import assets
import configs
from objects.background import Background
from objects.bird import Bird
from objects.column import Column
from objects.floor import Floor
from objects.gameover_message import GameOverMessage
from objects.gamestart_message import GameStartMessage
from objects.score import Score

pygame.init()

screen = pygame.display.set_mode((configs.SCREEN_WIDTH, configs.SCREEN_HEIGHT))

pygame.display.set_caption("Flappy Bird Game v1.0.2")

# Load icon relative to this file so working directory doesn't matter
BASE_DIR = Path(__file__).resolve().parent
img_path = BASE_DIR / "assets" / "icons" / "red_bird.png"
img = pygame.image.load(str(img_path))
pygame.display.set_icon(img)


clock = pygame.time.Clock()
column_create_event = pygame.USEREVENT
running = True
gameover = False 
gamestarted = False

assets.load_sprites()
assets.load_audios()

sprites = pygame.sprite.LayeredUpdates()


def create_sprites():
    Background(0, sprites)
    Background(1, sprites)
    Floor(0, sprites)
    Floor(1, sprites)

    return Bird(sprites), GameStartMessage(sprites), Score(sprites)


bird, game_start_message, score = create_sprites()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == column_create_event:
            Column(sprites)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not gamestarted and not gameover:
                gamestarted = True
                game_start_message.kill()
                pygame.time.set_timer(column_create_event, 1500)
            if event.key == pygame.K_ESCAPE and gameover:
                gameover = False
                gamestarted = False
                sprites.empty()
                bird, game_start_message, score = create_sprites()

        # dispatch input
        if not gameover:
            bird.handle_event(event)

        # send mouse down/up events to any sprite that implements handlers
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            for sprite in sprites:
                if hasattr(sprite, 'on_mouse_down') and sprite.rect.collidepoint(pos):
                    sprite.on_mouse_down()

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            pos = event.pos
            for sprite in sprites:
                if hasattr(sprite, 'on_mouse_up'):
                    # always call on_mouse_up so the sprite can decide if it's a click
                    sprite.on_mouse_up()

        # handle custom user events posted by UI (buttons post USEREVENT with action)
        if event.type == pygame.USEREVENT:
            action = event.dict.get('action')
            if action == 'restart':
                gameover = False
                gamestarted = False
                sprites.empty()
                bird, game_start_message, score = create_sprites()
            if action == 'exit':
                running = False

    screen.fill(0)

    sprites.draw(screen)

    if gamestarted and not gameover:
        sprites.update()

    if bird.check_collision(sprites) and not gameover:
        gameover = True
        gamestarted = False
        GameOverMessage(sprites)
        pygame.time.set_timer(column_create_event, 0)
        assets.play_audio("hit")

    for sprite in sprites:
        if type(sprite) is Column and sprite.is_passed():
            score.value += 1
            assets.play_audio("point")



    pygame.display.flip()
    clock.tick(configs.FPS)

pygame.quit()
