import json
import os
import constants


class SaveSystem:
    def __init__(self):
        self._ensure_save_directory()

    def _ensure_save_directory(self):
        if not os.path.exists(constants.SAVE_DIR):
            os.makedirs(constants.SAVE_DIR)

    def save_game(self, level, x, y):
        save_data = {
            "level": level,
            "x": x,
            "y": y
        }
        with open(constants.SAVE_FILE, "w") as f:
            json.dump(save_data, f)

    def load_game(self):
        if not os.path.exists(constants.SAVE_FILE):
            return None
        try:
            with open(constants.SAVE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return None

    def has_save(self):
        return os.path.exists(constants.SAVE_FILE)

    def mark_save_point_used(self, level, save_id):
        used_saves = self._load_used_saves()
        level_key = str(level)
        if level_key not in used_saves:
            used_saves[level_key] = []
        if save_id not in used_saves[level_key]:
            used_saves[level_key].append(save_id)
        with open(constants.USED_SAVE_FILE, "w") as f:
            json.dump(used_saves, f)

    def is_save_point_used(self, level, save_id):
        used_saves = self._load_used_saves()
        level_key = str(level)
        if level_key not in used_saves:
            return False
        return save_id in used_saves[level_key]

    def _load_used_saves(self):
        if not os.path.exists(constants.USED_SAVE_FILE):
            return {}
        try:
            with open(constants.USED_SAVE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}

    def clear_save(self):
        if os.path.exists(constants.SAVE_FILE):
            os.remove(constants.SAVE_FILE)
        if os.path.exists(constants.USED_SAVE_FILE):
            os.remove(constants.USED_SAVE_FILE)
