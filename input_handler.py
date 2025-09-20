class InputHandler:
    @staticmethod
    def handle(game_state):
        while True:
            creature = game_state.creature

            action = input()
            match action:
                case "1":
                    creature.feed()
                case "2":
                    creature.play()
                case "3":
                    creature.sleep()
                case _:
                    return
