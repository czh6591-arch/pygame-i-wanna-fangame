import pygame
import constants


class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((constants.TILE_SIZE, constants.TILE_SIZE))
        self.image.fill(constants.TILE_COLOR)
        pygame.draw.rect(
            self.image,
            constants.TILE_BORDER_COLOR,
            (0, 0, constants.TILE_SIZE, constants.TILE_SIZE),
            2
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


class Spike(pygame.sprite.Sprite):
    def __init__(self, x, y, direction="up"):
        super().__init__()
        self.direction = direction
        self.image = pygame.Surface(
            (constants.SPIKE_SIZE, constants.SPIKE_SIZE),
            pygame.SRCALPHA
        )
        self._draw_spike()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def _draw_spike(self):
        size = constants.SPIKE_SIZE
        half = size // 2

        if self.direction == "up":
            points = [(0, size), (half, 0), (size, size)]
        elif self.direction == "down":
            points = [(0, 0), (half, size), (size, 0)]
        elif self.direction == "left":
            points = [(size, 0), (0, half), (size, size)]
        elif self.direction == "right":
            points = [(0, 0), (size, half), (0, size)]
        else:
            points = [(0, size), (half, 0), (size, size)]

        pygame.draw.polygon(
            self.image,
            constants.SPIKE_FILL_COLOR,
            points
        )
        pygame.draw.polygon(
            self.image,
            constants.SPIKE_BORDER_COLOR,
            points,
            2
        )

    def get_collision_rect(self):
        size = constants.SPIKE_SIZE
        margin = size // 4
        if self.direction == "up":
            return pygame.Rect(
                self.rect.x + margin,
                self.rect.y + margin,
                size - margin * 2,
                size - margin
            )
        elif self.direction == "down":
            return pygame.Rect(
                self.rect.x + margin,
                self.rect.y,
                size - margin * 2,
                size - margin
            )
        elif self.direction == "left":
            return pygame.Rect(
                self.rect.x + margin,
                self.rect.y + margin,
                size - margin,
                size - margin * 2
            )
        elif self.direction == "right":
            return pygame.Rect(
                self.rect.x,
                self.rect.y + margin,
                size - margin,
                size - margin * 2
            )
        return self.rect


class SavePoint(pygame.sprite.Sprite):
    def __init__(self, x, y, save_id):
        super().__init__()
        self.save_id = save_id
        self.radius = constants.SAVE_POINT_RADIUS
        self.image = pygame.Surface(
            (self.radius * 2, self.radius * 2),
            pygame.SRCALPHA
        )
        pygame.draw.circle(
            self.image,
            constants.SAVE_POINT_COLOR,
            (self.radius, self.radius),
            self.radius
        )
        pygame.draw.circle(
            self.image,
            constants.WHITE,
            (self.radius, self.radius),
            self.radius,
            2
        )

        font = pygame.font.Font(None, 24)
        text = font.render("S", True, constants.SAVE_POINT_TEXT_COLOR)
        text_rect = text.get_rect(center=(self.radius, self.radius))
        self.image.blit(text, text_rect)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.active = True

    def get_save_position(self):
        return (self.rect.centerx - constants.PLAYER_WIDTH // 2, self.rect.centery)


class Portal(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface(
            (constants.PORTAL_WIDTH, constants.PORTAL_HEIGHT),
            pygame.SRCALPHA
        )
        pygame.draw.ellipse(
            self.image,
            constants.PORTAL_COLOR,
            (0, 0, constants.PORTAL_WIDTH, constants.PORTAL_HEIGHT)
        )
        pygame.draw.ellipse(
            self.image,
            constants.WHITE,
            (0, 0, constants.PORTAL_WIDTH, constants.PORTAL_HEIGHT),
            3
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
