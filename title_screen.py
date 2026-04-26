import pygame
import constants
from fonts import get_chinese_font


class Button:
    def __init__(self, x, y, width, height, text, callback):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.hovered = False

    def draw(self, surface, font):
        color = constants.BUTTON_HOVER_COLOR if self.hovered else constants.BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, constants.WHITE, self.rect, 2)

        text_surface = font.render(self.text, True, constants.BUTTON_TEXT_COLOR)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.callback()


class TitleScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.Font(None, 72)
        self.font_button = get_chinese_font(48)
        self.font_subtitle = get_chinese_font(32)

        self.selected_action = None
        self.has_save = False

        button_width = 250
        button_height = 60
        center_x = constants.SCREEN_WIDTH // 2

        self.buttons = [
            Button(
                center_x - button_width // 2,
                300,
                button_width,
                button_height,
                "开始游戏",
                self._start_game
            ),
            Button(
                center_x - button_width // 2,
                380,
                button_width,
                button_height,
                "读取存档",
                self._load_game
            ),
            Button(
                center_x - button_width // 2,
                460,
                button_width,
                button_height,
                "退出程序",
                self._quit_game
            )
        ]

    def set_has_save(self, has_save):
        self.has_save = has_save

    def _start_game(self):
        self.selected_action = "start"

    def _load_game(self):
        if self.has_save:
            self.selected_action = "load"

    def _quit_game(self):
        self.selected_action = "quit"

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.selected_action = "quit"
            for button in self.buttons:
                button.handle_event(event)

    def update(self):
        if self.selected_action:
            action = self.selected_action
            self.selected_action = None
            return action
        return None

    def draw(self):
        self.screen.fill(constants.BLACK)

        title_text = "I Wanna Be The Fangame"
        title_surface = self.font_title.render(title_text, True, constants.TITLE_COLOR)
        title_rect = title_surface.get_rect(
            center=(constants.SCREEN_WIDTH // 2, 150)
        )
        self.screen.blit(title_surface, title_rect)

        subtitle_text = "按 ← → 移动 | Shift 跳跃 | R 重生 | Q 退出"
        subtitle_surface = self.font_subtitle.render(
            subtitle_text,
            True,
            constants.LIGHT_GRAY
        )
        subtitle_rect = subtitle_surface.get_rect(
            center=(constants.SCREEN_WIDTH // 2, 220)
        )
        self.screen.blit(subtitle_surface, subtitle_rect)

        for i, button in enumerate(self.buttons):
            if i == 1 and not self.has_save:
                disabled_surface = pygame.Surface((button.rect.width, button.rect.height))
                disabled_surface.fill(constants.DARK_GRAY)
                disabled_surface.set_alpha(128)
                self.screen.blit(disabled_surface, button.rect)

                text_surface = self.font_button.render(
                    button.text,
                    True,
                    constants.GRAY
                )
                text_rect = text_surface.get_rect(center=button.rect.center)
                self.screen.blit(text_surface, text_rect)
            else:
                button.draw(self.screen, self.font_button)

        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            self.handle_events()
            action = self.update()
            if action:
                return action
            self.draw()
            clock.tick(constants.FPS)
