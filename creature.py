from enum import Enum


class CreatureMoods(Enum):
    DEAD = -1
    NEUTRAL = 0
    HAPPY = 1
    SAD = 2


class Creature:
    name: str
    happiness: int
    energy: int
    hunger: int
    alive: bool
    age_s: int

    def __init__(self, name: str, happiness: int = 5, energy: int = 5, hunger: int = 5, alive: bool = True, age_s: int = 0):
        self.name = name
        self.happiness = happiness
        self.energy = energy
        self.hunger = hunger
        self.alive = alive
        self.age_s = age_s

    def status(self):
        if not self.alive:
            return CreatureMoods.DEAD
        if self.happiness < 4:
            return CreatureMoods.SAD
        elif self.happiness < 8:
            return CreatureMoods.NEUTRAL
        else:
            return CreatureMoods.HAPPY

    def play(self):
        if self.alive:
            is_satisfied = self.happiness == 10
            self.happiness = self.happiness - 1 if is_satisfied else self.happiness + 1

    def feed(self):
        if self.alive:
            is_satisfied = self.hunger == 10
            self.hunger = self.hunger - 1 if is_satisfied else self.hunger + 1

    def sleep(self):
        if self.alive:
            is_satisfied = self.energy == 10
            self.energy = self.energy - 1 if is_satisfied else self.energy + 1

    def update(self, delta_s: int) -> None:
        if self.alive:
            self.age_s += delta_s
            if self.age_s % 5 == 0:
                self.hunger -= 1
            if self.age_s % 10 == 0:
                self.energy -= 1
            if self.age_s % 20 == 0:
                self.happiness -= 1

            self.alive = min(self.happiness, self.energy, self.hunger) > 0
            if not self.alive:
                self.happiness = 0
                self.hunger = 0
                self.energy = 0
