import math

import pygame

from settings import GOLD, HUD, HUD_COLOR, HUD_LINE, WHITE, WORLD_SIZE


def draw_text(surface, text, font, color, **position):

    image = font.render(text, True, color)
    shadow = font.render(text, True, (0, 0, 0))
    rect = image.get_rect(**position)
    surface.blit(shadow, rect.move(2, 2))
    surface.blit(image, rect)
    return rect


class Popup:

    DURATION = 1.0

    def __init__(self, text, position, font):
        self.image = font.render(text, True, GOLD)
        self.position = position
        self.time = self.DURATION

    def alive(self):
        return self.time > 0

    def update(self, dt):
        self.time -= dt

    def draw(self, surface):
        progress = 1 - self.time / self.DURATION
        self.image.set_alpha(int(255 * max(0, self.time / self.DURATION)))
        x, y = self.position
        surface.blit(self.image, self.image.get_rect(center=(x, y - 24 * progress - 12)))


class Hud:

    def __init__(self, sprites):
        self.sprites = sprites
        self.font = pygame.font.Font(None, 30)
        self.small_font = pygame.font.Font(None, 22)
        self.big_font = pygame.font.Font(None, 64)
        self.overlay = pygame.Surface(WORLD_SIZE, pygame.SRCALPHA)

    def draw_bar(self, screen, level, score, breads, foxes, show_paths):

        width = screen.get_width()
        middle = HUD // 2

        screen.fill(HUD_COLOR, (0, 0, width, HUD))
        pygame.draw.line(screen, HUD_LINE, (0, HUD - 1), (width, HUD - 1), 2)

        rect = draw_text(screen, f"Fase {level}", self.font, GOLD, midleft=(16, middle))
        rect = draw_text(screen, f"Pontos {score}", self.font, WHITE, midleft=(rect.right + 30, middle))

        screen.blit(self.sprites.bread_icon, self.sprites.bread_icon.get_rect(midleft=(rect.right + 30, middle)))
        rect = draw_text(screen, f"x {breads}", self.font, WHITE, midleft=(rect.right + 60, middle))

        screen.blit(self.sprites.fox_icon, self.sprites.fox_icon.get_rect(midleft=(rect.right + 24, middle)))
        draw_text(screen, f"x {foxes}", self.font, WHITE, midleft=(rect.right + 54, middle))

        state = "on" if show_paths else "off"
        draw_text(screen, f"P: caminhos ({state})   ESC: sair", self.small_font, (170, 178, 196), midright=(width - 16, middle))

    def draw_danger(self, surface, distance, elapsed):

        if distance > 3:
            return

        alpha = int((4 - distance) * 30 * (0.6 + 0.4 * math.sin(elapsed * 10)))
        self.overlay.fill((0, 0, 0, 0))
        pygame.draw.rect(self.overlay, (255, 40, 40, alpha), self.overlay.get_rect(), 10)
        surface.blit(self.overlay, (0, 0))

    def draw_banner(self, surface, level, time):

        if time <= 0:
            return

        title = self.big_font.render(f"Fase {level}", True, GOLD)
        panel = pygame.Surface(title.get_rect().inflate(60, 30).size, pygame.SRCALPHA)
        pygame.draw.rect(panel, (20, 22, 32, 190), panel.get_rect(), border_radius=14)
        panel.blit(title, title.get_rect(center=panel.get_rect().center))
        panel.set_alpha(int(255 * min(1, time)))
        surface.blit(panel, panel.get_rect(center=(surface.get_width() // 2, 70)))

    def draw_game_over(self, surface, level, score):

        self.overlay.fill((10, 10, 20, 170))
        surface.blit(self.overlay, (0, 0))

        x, y = surface.get_width() // 2, surface.get_height() // 2
        draw_text(surface, "A raposa te pegou!", self.big_font, (255, 120, 80), center=(x, y - 30))
        draw_text(surface, f"Fase {level}   -   {score} pontos", self.font, WHITE, center=(x, y + 20))
        draw_text(surface, "R para reiniciar", self.font, GOLD, center=(x, y + 56))
