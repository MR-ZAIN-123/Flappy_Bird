import os
from pathlib import Path
import pygame

sprites = {}
audios = {}


def _assets_base():
    return Path(__file__).resolve().parent


def load_sprites():
    base = _assets_base()
    path = base / "assets" / "sprites"
    for file in os.listdir(str(path)):
        sprites[file.split('.')[0]] = pygame.image.load(str(path / file))


def get_sprite(name):
    return sprites[name]


def load_audios():
    base = _assets_base()
    path = base / "assets" / "audios"
    for file in os.listdir(str(path)):
        audios[file.split('.')[0]] = pygame.mixer.Sound(str(path / file))


def play_audio(name):
    audios[name].play()
