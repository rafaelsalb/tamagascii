import json
from art import text2art
from ascii_magic import AsciiArt
from enum import Enum

import sys

from creature import Creature


images = {
    -1: "dead.jpg",
    0: "neutral.jpg",
    1: "happy.jpg",
    2: "sad.jpg"
}

class Skins(Enum):
    DEFAULT = 0

class Renderer:
    def __init__(self, skin: int = Skins.DEFAULT, lang: str = "pt"):
        self.skin = skin
        with open("localization.json", "r") as f:
            file = json.load(f)
            self.local = file[lang]

    def draw_to_terminal(self, game_state):
        # sys.stdout.write("\033[2J")
        sys.stdout.write("\033[H")
        frame = self._render(game_state)
        creature: AsciiArt = frame["creature"]
        print(frame["name"])
        print(f"{self.local["age"]}: {frame["age"]}")
        print("-" * 60)
        creature.to_terminal(60)
        print("-" * 60)
        print(frame["stats"])
        sys.stdout.write("\033[42;1H")
        sys.stdout.flush()

    def _render(self, game_state) -> dict:
        creature_status = game_state.creature.status()
        happiness = game_state.creature.happiness
        energy = game_state.creature.energy
        hunger = game_state.creature.hunger

        name = text2art(game_state.creature.name, font="small")
        art = AsciiArt.from_image(images[creature_status.value])

        frame = {
            "creature": art,
            "name": name,
            "stats": f"\n\n{self.local["happiness"]}:\t{"█" * happiness}{"░" * (10 - happiness)}\n{self.local["energy"]}:\t{"█" * energy}{"░" * (10 - energy)}\n{self.local["satiety"]}:\t{"█" * hunger}{"░" * (10 - hunger)}\n",
            "age": game_state.creature.age_s
        }

        return frame
