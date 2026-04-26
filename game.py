import pygame
import constants
from player import Player
from game_objects import Tile, Spike, SavePoint, Portal
from save_system import SaveSystem
from levels import get_level
from fonts import get_chinese_font


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.save_system = SaveSystem()

        self.player = Player()

        self.tiles = pygame.sprite.Group()
        self.spikes = pygame.sprite.Group()
        self.save_points = pygame.sprite.Group()
        self.portal = None

        self.current_level = 0
        self.game_state = "playing"
        self.show_death_screen = False
        self.show_win_screen = False
        self.rq_disabled = False

        self.font_death = pygame.font.Font(None, 64)
        self.font_hint = get_chinese_font(32)
        self.font_win = pygame.font.Font(None, 72)
        self.font_button = get_chinese_font(40)

        self.win_button_rect = pygame.Rect(
            constants.SCREEN_WIDTH // 2 - 100,
            constants.SCREEN_HEIGHT // 2 + 50,
            200,
            50
        )

    def load_level(self, level_index, player_x=None, player_y=None):
        self.current_level = level_index
        level_data = get_level(level_index)

        if level_data is None:
            return

        self.tiles.empty()
        self.spikes.empty()
        self.save_points.empty()
        self.portal = None

        for tile_pos in level_data["tiles"]:
            self.tiles.add(Tile(tile_pos[0], tile_pos[1]))

        for spike_data in level_data["spikes"]:
            x, y, direction = spike_data
            self.spikes.add(Spike(x, y, direction))

        for save_data in level_data["save_points"]:
            x, y, save_id = save_data
            if not self.save_system.is_save_point_used(level_index, save_id):
                save_point = SavePoint(x, y, save_id)
                self.save_points.add(save_point)
            else:
                pass

        portal_pos = level_data["portal"]
        self.portal = Portal(portal_pos[0], portal_pos[1])

        if player_x is not None and player_y is not None:
            self.player.rect.x = player_x
            self.player.rect.y = player_y
            self.player.set_spawn_point(player_x, player_y)
        else:
            start_pos = level_data["player_start"]
            self.player.rect.x = start_pos[0]
            self.player.rect.y = start_pos[1]
            self.player.set_spawn_point(start_pos[0], start_pos[1])

        self.player.reset_to_spawn()
        self.show_death_screen = False
        self.show_win_screen = False
        self.rq_disabled = False
        self.game_state = "playing"

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if self.show_win_screen:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.win_button_rect.collidepoint(event.pos):
                        return "title"
                continue

            if self.show_death_screen:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.player.reset_to_spawn()
                        self.show_death_screen = False
                    elif event.key == pygame.K_q:
                        return "title"
                continue

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    self.player.jump()
                elif event.key == pygame.K_r:
                    self.player.reset_to_spawn()
                elif event.key == pygame.K_q:
                    return "title"

        return None

    def update(self):
        if self.show_win_screen or self.show_death_screen:
            return

        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)

        self.player.update(self.tiles)

        if self.player.check_spike_collision(self.spikes):
            self.show_death_screen = True

        if not self.player.is_alive:
            self.show_death_screen = True

        save_point = self.player.check_save_point_collision(self.save_points)
        if save_point and save_point.active:
            save_x, save_y = save_point.get_save_position()
            self.player.set_spawn_point(save_x, save_y)
            self.save_system.save_game(self.current_level, save_x, save_y)
            self.save_system.mark_save_point_used(self.current_level, save_point.save_id)
            save_point.active = False
            self.save_points.remove(save_point)

        if self.player.check_portal_collision(self.portal):
            next_level = self.current_level + 1
            if next_level >= constants.TOTAL_LEVELS:
                self.show_win_screen = True
                self.rq_disabled = True
            else:
                self.load_level(next_level)

    def draw(self):
        self.screen.fill(constants.BLACK)

        self.tiles.draw(self.screen)

        for save_point in self.save_points:
            if save_point.active:
                self.screen.blit(save_point.image, save_point.rect)

        self.spikes.draw(self.screen)

        if self.portal:
            self.screen.blit(self.portal.image, self.portal.rect)

        if self.player.is_alive:
            self.screen.blit(self.player.image, self.player.rect)

        if self.show_death_screen:
            self._draw_death_screen()

        if self.show_win_screen:
            self._draw_win_screen()

        pygame.display.flip()

    def _draw_death_screen(self):
        overlay = pygame.Surface(
            (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
        )
        overlay.fill(constants.BLACK)
        overlay.set_alpha(128)
        self.screen.blit(overlay, (0, 0))

        death_text = "You Died!"
        death_surface = self.font_death.render(
            death_text,
            True,
            constants.DEATH_TEXT_COLOR
        )
        death_rect = death_surface.get_rect(
            center=(constants.SCREEN_WIDTH // 2, constants.SCREEN_HEIGHT // 2 - 50)
        )
        self.screen.blit(death_surface, death_rect)

        hint_text = "按 R 重生 | 按 Q 返回标题"
        hint_surface = self.font_hint.render(
            hint_text,
            True,
            constants.WHITE
        )
        hint_rect = hint_surface.get_rect(
            center=(constants.SCREEN_WIDTH // 2, constants.SCREEN_HEIGHT // 2 + 20)
        )
        self.screen.blit(hint_surface, hint_rect)

    def _draw_win_screen(self):
        overlay = pygame.Surface(
            (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
        )
        overlay.fill(constants.BLACK)
        overlay.set_alpha(180)
        self.screen.blit(overlay, (0, 0))

        win_text = "You Win!"
        win_surface = self.font_win.render(
            win_text,
            True,
            constants.WIN_TEXT_COLOR
        )
        win_rect = win_surface.get_rect(
            center=(constants.SCREEN_WIDTH // 2, constants.SCREEN_HEIGHT // 2 - 50)
        )
        self.screen.blit(win_surface, win_rect)

        mouse_pos = pygame.mouse.get_pos()
        button_color = constants.BUTTON_HOVER_COLOR if self.win_button_rect.collidepoint(mouse_pos) else constants.BUTTON_COLOR

        pygame.draw.rect(self.screen, button_color, self.win_button_rect)
        pygame.draw.rect(self.screen, constants.WHITE, self.win_button_rect, 2)

        button_text = "返回标题"
        button_surface = self.font_button.render(
            button_text,
            True,
            constants.BUTTON_TEXT_COLOR
        )
        button_rect = button_surface.get_rect(center=self.win_button_rect.center)
        self.screen.blit(button_surface, button_rect)

    def run(self, start_level=0, player_x=None, player_y=None):
        self.load_level(start_level, player_x, player_y)

        while True:
            action = self.handle_events()
            if action == "quit":
                return "quit"
            if action == "title":
                return "title"

            self.update()
            self.draw()
            self.clock.tick(constants.FPS)
