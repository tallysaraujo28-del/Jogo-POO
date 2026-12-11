"""Trilha sonora do menu e da jogabilidade."""
from pathlib import Path
import pygame

BASE = Path(__file__).resolve().parent
TRILHAS = {
    'menu': ('John_Carpenter_Alan_Howarth_-_Laurie_s_Theme_(mp3.pm).mp3', 0.55),
    'jogo': ('Mike_Myers_-_Halloween_Theme_Song_(mp3.pm).mp3', 0.40),
}


def tocar_trilha(cena):
    arquivo, volume = TRILHAS[cena]
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.stop()
        pygame.mixer.music.load(str(BASE / arquivo))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)
    except (pygame.error, OSError) as erro:
        print(f'Nao foi possivel tocar {arquivo}: {erro}')


def parar_trilha():
    if pygame.mixer.get_init():
        pygame.mixer.music.stop()
