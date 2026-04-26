import pygame
import constants
from title_screen import TitleScreen
from game import Game
from save_system import SaveSystem


def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode(
        (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
    )
    pygame.display.set_caption("I Wanna Be The Fangame")

    title_screen = TitleScreen(screen)
    game = Game(screen)
    save_system = SaveSystem()

    current_screen = "title"

    while True:
        if current_screen == "title":
            title_screen.set_has_save(save_system.has_save())
            action = title_screen.run()

            if action == "quit":
                break
            elif action == "start":
                save_system.clear_save()
                current_screen = "game"
                game_result = game.run(start_level=0)
            elif action == "load":
                save_data = save_system.load_game()
                if save_data:
                    current_screen = "game"
                    game_result = game.run(
                        start_level=save_data.get("level", 0),
                        player_x=save_data.get("x"),
                        player_y=save_data.get("y")
                    )
                else:
                    game_result = "title"
            else:
                game_result = "title"

            if game_result == "quit":
                break
            elif game_result == "title":
                current_screen = "title"
            else:
                current_screen = "title"

    pygame.quit()


if __name__ == "__main__":
    main()
