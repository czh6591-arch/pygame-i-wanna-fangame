import constants

T = 1
S = 2
N = 0


def create_level(tiles_data, spikes_data, save_points_data, portal_data, player_start):
    return {
        "tiles": tiles_data,
        "spikes": spikes_data,
        "save_points": save_points_data,
        "portal": portal_data,
        "player_start": player_start
    }


def get_tiles_from_map(map_data):
    tiles = []
    tile_size = constants.TILE_SIZE
    for row_idx, row in enumerate(map_data):
        for col_idx, cell in enumerate(row):
            if cell == T:
                tiles.append((col_idx * tile_size, row_idx * tile_size))
    return tiles


level1_map = [
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, N, N, N, T, T, T, N, N, N, T, T, T, N, N, N, T, T, T, T, T, T],
]

level1_data = create_level(
    tiles_data=get_tiles_from_map(level1_map),
    spikes_data=[
        (4 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (7 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (11 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (14 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (18 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
    ],
    save_points_data=[
        (1 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "spawn_1"),
        (8 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "mid_1"),
        (15 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "mid_2"),
    ],
    portal_data=(23 * constants.TILE_SIZE, 15 * constants.TILE_SIZE),
    player_start=(2 * constants.TILE_SIZE, 16 * constants.TILE_SIZE)
)

level2_map = [
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, T, T, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]

level2_data = create_level(
    tiles_data=get_tiles_from_map(level2_map),
    spikes_data=[
        (4 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (6 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (8 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (10 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (12 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (14 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (16 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (18 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (20 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (22 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
    ],
    save_points_data=[
        (1 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "spawn_2"),
        (7 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "jump_1"),
        (10 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "jump_2"),
        (14 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "jump_3"),
        (18 * constants.TILE_SIZE, 7 * constants.TILE_SIZE, "jump_4"),
    ],
    portal_data=(22 * constants.TILE_SIZE, 15 * constants.TILE_SIZE),
    player_start=(2 * constants.TILE_SIZE, 16 * constants.TILE_SIZE)
)

level3_map = [
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, N, N, N, T, T, T, N, N, N, T, T, T, N, N, N, T, T, T, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]

level3_data = create_level(
    tiles_data=get_tiles_from_map(level3_map),
    spikes_data=[
        (3 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (6 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (9 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (12 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (15 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (18 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (21 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "down"),
        (3 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (6 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (9 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (12 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (15 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (18 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (21 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
    ],
    save_points_data=[
        (1 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "spawn_3"),
        (1 * constants.TILE_SIZE, 10 * constants.TILE_SIZE, "upper_1"),
        (7 * constants.TILE_SIZE, 10 * constants.TILE_SIZE, "upper_2"),
        (13 * constants.TILE_SIZE, 10 * constants.TILE_SIZE, "upper_3"),
        (19 * constants.TILE_SIZE, 10 * constants.TILE_SIZE, "upper_4"),
    ],
    portal_data=(22 * constants.TILE_SIZE, 15 * constants.TILE_SIZE),
    player_start=(2 * constants.TILE_SIZE, 16 * constants.TILE_SIZE)
)

level4_map = [
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, T, T, T, T, T, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]

level4_data = create_level(
    tiles_data=get_tiles_from_map(level4_map),
    spikes_data=[
        (3 * constants.TILE_SIZE, 14 * constants.TILE_SIZE, "down"),
        (5 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (6 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (7 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (10 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "down"),
        (11 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "down"),
        (12 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "down"),
        (14 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (15 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (16 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (17 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (18 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (19 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (20 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (21 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (22 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
    ],
    save_points_data=[
        (1 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "spawn_4"),
        (2 * constants.TILE_SIZE, 12 * constants.TILE_SIZE, "plat_1"),
        (10 * constants.TILE_SIZE, 14 * constants.TILE_SIZE, "plat_2"),
    ],
    portal_data=(22 * constants.TILE_SIZE, 15 * constants.TILE_SIZE),
    player_start=(2 * constants.TILE_SIZE, 16 * constants.TILE_SIZE)
)

level5_map = [
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, T, T, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [N, N, N, N, T, T, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N, N],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]

level5_data = create_level(
    tiles_data=get_tiles_from_map(level5_map),
    spikes_data=[
        (6 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (7 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (8 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (9 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (10 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (11 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (12 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (13 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (14 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (15 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (16 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (17 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (18 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (19 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (20 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (21 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (22 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "up"),
        (6 * constants.TILE_SIZE, 15 * constants.TILE_SIZE, "down"),
        (7 * constants.TILE_SIZE, 15 * constants.TILE_SIZE, "down"),
        (10 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "down"),
        (11 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "down"),
        (14 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "down"),
        (15 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "down"),
        (6 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "up"),
        (7 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "up"),
        (10 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "up"),
        (11 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "up"),
        (14 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "up"),
        (15 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "up"),
        (20 * constants.TILE_SIZE, 7 * constants.TILE_SIZE, "up"),
        (21 * constants.TILE_SIZE, 7 * constants.TILE_SIZE, "up"),
        (20 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "down"),
        (21 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "down"),
    ],
    save_points_data=[
        (1 * constants.TILE_SIZE, 16 * constants.TILE_SIZE, "spawn_5"),
        (4 * constants.TILE_SIZE, 15 * constants.TILE_SIZE, "f1"),
        (6 * constants.TILE_SIZE, 13 * constants.TILE_SIZE, "f2"),
        (10 * constants.TILE_SIZE, 11 * constants.TILE_SIZE, "f3"),
        (14 * constants.TILE_SIZE, 9 * constants.TILE_SIZE, "f4"),
        (20 * constants.TILE_SIZE, 7 * constants.TILE_SIZE, "f5"),
    ],
    portal_data=(22 * constants.TILE_SIZE, 5 * constants.TILE_SIZE),
    player_start=(2 * constants.TILE_SIZE, 16 * constants.TILE_SIZE)
)

levels = [
    level1_data,
    level2_data,
    level3_data,
    level4_data,
    level5_data
]


def get_level(index):
    if 0 <= index < len(levels):
        return levels[index]
    return None
