import pygame
import constants


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((constants.PLAYER_WIDTH, constants.PLAYER_HEIGHT))
        self.image.fill(constants.PLAYER_COLOR)
        self.rect = self.image.get_rect()

        self.velocity_x = 0
        self.velocity_y = 0

        self.on_ground = False
        self.can_double_jump = False
        self.has_jumped = False

        self.spawn_x = 0
        self.spawn_y = 0

        self.is_alive = True

    def set_spawn_point(self, x, y):
        self.spawn_x = x
        self.spawn_y = y

    def reset_to_spawn(self):
        self.rect.x = self.spawn_x
        self.rect.y = self.spawn_y
        self.velocity_x = 0
        self.velocity_y = 0
        self.is_alive = True
        self.on_ground = False
        self.can_double_jump = False
        self.has_jumped = False

    def die(self):
        self.is_alive = False

    def handle_input(self, keys):
        self.velocity_x = 0
        if keys[pygame.K_LEFT]:
            self.velocity_x = -constants.PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.velocity_x = constants.PLAYER_SPEED

    def jump(self):
        if self.on_ground:
            self.velocity_y = constants.JUMP_FORCE
            self.on_ground = False
            self.can_double_jump = True
            self.has_jumped = True
        elif self.can_double_jump:
            self.velocity_y = constants.DOUBLE_JUMP_FORCE
            self.can_double_jump = False

    def apply_gravity(self):
        self.velocity_y += constants.GRAVITY
        if self.velocity_y > constants.MAX_FALL_SPEED:
            self.velocity_y = constants.MAX_FALL_SPEED

    def update(self, tiles):
        if not self.is_alive:
            return

        self.apply_gravity()

        self.rect.x += self.velocity_x
        self._check_horizontal_collision(tiles)

        self.rect.y += self.velocity_y
        self._check_vertical_collision(tiles)

        self._check_boundaries()

    def _check_horizontal_collision(self, tiles):
        collisions = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collisions:
            if self.velocity_x > 0:
                self.rect.right = tile.rect.left
            elif self.velocity_x < 0:
                self.rect.left = tile.rect.right

    def _check_vertical_collision(self, tiles):
        self.on_ground = False
        collisions = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collisions:
            if self.velocity_y > 0:
                self.rect.bottom = tile.rect.top
                self.velocity_y = 0
                self.on_ground = True
                if self.has_jumped:
                    self.can_double_jump = False
            elif self.velocity_y < 0:
                self.rect.top = tile.rect.bottom
                self.velocity_y = 0

    def _check_boundaries(self):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > constants.SCREEN_WIDTH:
            self.rect.right = constants.SCREEN_WIDTH
        if self.rect.top > constants.SCREEN_HEIGHT:
            self.die()

    def check_spike_collision(self, spikes):
        for spike in spikes:
            collision_rect = spike.get_collision_rect()
            if self.rect.colliderect(collision_rect):
                self.die()
                return True
        return False

    def check_save_point_collision(self, save_points):
        collisions = pygame.sprite.spritecollide(self, save_points, False)
        for save_point in collisions:
            if save_point.active:
                return save_point
        return None

    def check_portal_collision(self, portal):
        if portal is None:
            return False
        return self.rect.colliderect(portal.rect)
