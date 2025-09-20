import random
import sys
from threading import Thread
import time

from creature import Creature
from input_handler import InputHandler
from renderer import Renderer


class GameState:
    def __init__(self, creature):
        self.creature = creature


def game(renderer, delta, game_state):
    while True:
        renderer.draw_to_terminal(game_state)
        time.sleep(delta)
        game_state.creature.update(delta)


def main():
    delta = 1
    creature = Creature(sys.argv[1])
    game_state = GameState(creature)
    renderer = Renderer()
    input_handler = InputHandler()

    input_thread = Thread(target=input_handler.handle, args=(game_state,))
    game_thread = Thread(target=game, args=(renderer, delta, game_state))

    game_thread.start()
    input_thread.start()
    game_thread.join()
    input_thread.join()


if __name__ == "__main__":
    main()
