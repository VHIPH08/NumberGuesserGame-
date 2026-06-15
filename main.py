import random
from dataclasses import dataclass
import sys
import json
from enum import Enum

class NumberGuesser:

    def int_input(self, text = None):
        #inputing and validating the data

        default_text = "Please input a number: "

        if text is None:
            text = default_text

        while True:
            try:
                number = int(input(text))
                return number
            except ValueError:
                print("Invalid input. Please input a valid number")

    def input_bool(self, text = None):
        default_text = "Please input a Y/N."
        if text is None:
            text = default_text

        true_options = ["y", "yes", "true", "1"]
        false_options = ["n", "no", "false", "0"]

        while True:
            answer = input(text).lower()

            if answer in true_options or answer == "":
                return True

            if answer in false_options:
                return False

    def randomise_number(self, minr, maxr):
        guess_number = random.randint(minr, maxr)
        return guess_number

    class GuessResult(Enum):
        EQUAL = "equal"
        MORE = "more"
        LESS = "less"

    def check_number(self, guess_number, try_number):
        if guess_number == try_number:
            return self.GuessResult.EQUAL
        # 5 > 3
        if guess_number > try_number:
            return self.GuessResult.MORE

        return self.GuessResult.LESS

    def display_of_range(self, minr, maxr):
        print(f"Your number is between {minr} and {maxr}")

    def win_message(self):
        print("You won!")

    def lose_message(self, text):
        print(f"You lost! Your number was {text}")

    def smaller_message(self):
        print("Your number is smaller!")

    def larger_message(self):
        print("Your number is larger!")

    def bad_move_message(self, scenario):
        if scenario == 1:
            print("Your number is impossible! Its smaller than the range!")
        else:
            print("Your number is impossible! Its larger than the range!")

    def display_of_attemps(self, number, ammount_of_attemps):
        print(f"The number of your try is {number}/{ammount_of_attemps}")

    def cut_off_message(self):
        print("________________________________")

    def stats_deleted_message(self):
        print("Stats was deleted!")

    def settings(self):
        tries = self.int_input("How many tries you want?")

        while True:
            if tries < 1:
                tries = self.int_input("How many tries you want?")
            else:
                break

        min_range = self.int_input("Minimum number?")
        max_range = self.int_input("Maximum number?")

        if min_range > max_range:
            min_range, max_range = max_range, min_range
            print("Your min_range was bigger than max_range. So we поміняли їх місцями.")

        return {"tries": tries, "min_range": min_range, "max_range": max_range}

    @dataclass
    class Statistic:
        ammount_of_game: int
        ammount_of_win: int
        ammount_of_lose: int
        win_rate: float

    def print_statistic(self, statistic):
        print(f"You played {statistic["ammount_of_game"]}, you winned {statistic["ammount_of_win"]}, you losed {statistic["ammount_of_lose"]}, yours win rate is {statistic["win_rate"] * 100}%")

    def save_stats(self, stats):
        data = self.input_data_from_file()
        final_data = {}

        for keys in stats:
            if keys != "win_rate":
                final_data[keys] = stats[keys] + data[keys]
            else:
                final_data.update({"win_rate": final_data["ammount_of_win"] / final_data["ammount_of_game"]})
        stats_json = json.dumps(final_data, indent=4)

        with open("statistics.json", "w") as f:
            f.write(stats_json)

    def input_data_from_file(self):
        try:
            with open("statistics.json", "r") as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            return {
                "ammount_of_game": 0,
                "ammount_of_win": 0,
                "ammount_of_lose": 0,
                "win_rate": 0
            }

    def delete_stats(self):
        data = self.input_data_from_file()

        for keys in data:
            data[keys] = 0

        stats_json = json.dumps(data, indent=4)
        with open(f"statistics.json", "w") as f:
            f.write(stats_json)

    def run(self):
        choice_to_start = self.input_bool("Would you like to start(Y/N)?")
        statistic = self.Statistic(0, 0, 0, 0)

        if not choice_to_start:
            print("Whatever")
            sys.exit()

        while True:
            statistic.ammount_of_game += 1
            self.cut_off_message()
            game_settings = self.settings()
            random_number = self.randomise_number(game_settings["min_range"], game_settings["max_range"])
            minr = game_settings["min_range"]
            maxr = game_settings["max_range"]

            for _ in range(1, game_settings["tries"] + 1):

                self.display_of_attemps(_, game_settings["tries"])

                player_guess = self.int_input("What is your guess?")
                result = self.check_number(random_number, player_guess)

                if result == self.GuessResult.EQUAL:
                    self.win_message()
                    statistic.ammount_of_win = statistic.ammount_of_win + 1
                    break

                elif result == self.GuessResult.MORE:
                    if minr < player_guess:
                        minr = player_guess + 1
                    else:
                        self.bad_move_message(1)
                    self.smaller_message()
                else:
                    if maxr > player_guess:
                        maxr = player_guess - 1
                    else:
                        self.bad_move_message(2)
                    self.larger_message()

                self.display_of_range(minr, maxr)
            else:
                self.lose_message(random_number)
                statistic.ammount_of_lose = statistic.ammount_of_lose + 1

            choice_to_end = self.input_bool("Would you like to continue(Y/N)?")
            statistic.win_rate = statistic.ammount_of_win / statistic.ammount_of_game

            if not choice_to_end:
                print("Thank you for playing")

                choice_to_show_stats = self.input_bool("Would you like to show statistics?(Y/N)?")
                if choice_to_show_stats:
                    self.save_stats({"ammount_of_game": statistic.ammount_of_game, "ammount_of_win": statistic.ammount_of_win, "ammount_of_lose": statistic.ammount_of_lose, "win_rate": statistic.win_rate})
                    self.print_statistic(self.input_data_from_file())

                choice_to_delete_stats = self.input_bool("Would you like to delete statistics?(Y/N)?")
                if choice_to_delete_stats:
                    self.delete_stats()
                    self.stats_deleted_message()
                    self.print_statistic(self.input_data_from_file())
                sys.exit()



if __name__ == '__main__':
    numberguesser = NumberGuesser()
    numberguesser.run()
    #numberguesser.save_stats({"ammount_of_game": 1, "ammount_of_win": 1, "ammount_of_lose": 1, "win_rate": 0})