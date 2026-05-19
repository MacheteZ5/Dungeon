from random import randint, sample


class Dungeon:
    def __init__(self):
        self.__rows_size = 0
        self.__columns_size = 0
        self.__map_area = 0
        self.__map = []
        self.__actual_row_position = 0
        self.__actual_column_position = 0

    def create_map(self):
        print("Enter the row and column sizes for the map")
        print("Each value to be entered must be a positive integer greater than 6")
        self.__rows_size = self.__validate_map_dimensions(
            "Enter the rows size for the map: "
        )
        self.__columns_size = self.__validate_map_dimensions(
            "Enter the columns size for the map: "
        )
        self.__map_area = self.__rows_size * self.__columns_size
        self.__map = [
            ["." for columns in range(int(self.__columns_size))]
            for rows in range(int(self.__rows_size))
        ]

    def position_elements_on_map(self) -> int:
        proportions = {"E": 0.05, "T": 0.06, "X": 0.05, "?": 0.03}
        for symbol, ratio in proportions.items():
            self.__position_elements_on_map(round(self.__map_area * ratio), symbol)
        self.__position_elements_on_map(1, "S")
        self.__position_elements_on_map(1, "J")
        return round(self.__map_area * proportions["T"])

    def show_map(self):
        for row in self.__map:
            print(row)
        print()

    def play_dungeon(
        self,
        row_movement: int,
        column_movement: int,
        exit_found: bool,
    ):
        collected_treasures = 0
        life_points = 0
        current_row_position = self.__actual_row_position
        current_column_position = self.__actual_column_position
        position_row_to_change = current_row_position + row_movement
        position_column_to_change = current_column_position + column_movement
        print("----------------------- RESULT -------------------------")
        result_action_text = ""
        if not (0 <= (position_row_to_change) < self.__rows_size) or not (
            0 <= (position_column_to_change) < self.__columns_size
        ):
            result_action_text = "The action to be carried out was denied because it attempts to exceed the limits of the dungeon"
        else:
            if exit_found:
                self.__map[current_row_position][current_column_position] = "S"
                exit_found = False
            match self.__map[position_row_to_change][position_column_to_change]:
                case "E":
                    life_points = -30
                    result_action_text = "The enemy took away 30 life points from us"
                case "X":
                    life_points = -20
                    result_action_text = "The obstacle took away 20 life points from us"
                case "T":
                    collected_treasures = 1
                    result_action_text = "One treasure collected"
                case "S":
                    exit_found = True
                    result_action_text = "Exit Found. To escape the dungeon, all the treasures must be collected"
                case "?":
                    random_result = randint(0, 2)
                    life_points_options = (30, 20, -10)
                    life_points = life_points_options[random_result]
                    result_action_text = (
                        "Event: 30 life points recovered."
                        if random_result == 0
                        else "Event: 20 life points recovered."
                        if random_result == 1
                        else "Event: 10 life points lost."
                    )
            current_symbol = self.__map[current_row_position][current_column_position]
            new_symbol = "." if (current_symbol != "S") else "S"
            self.__map[current_row_position][current_column_position] = new_symbol
            self.__map[position_row_to_change][position_column_to_change] = "J"
            self.__actual_row_position = position_row_to_change
            self.__actual_column_position = position_column_to_change
        print(result_action_text, end="\n\n")
        return (life_points, collected_treasures, exit_found)

    def __validate_map_dimensions(self, prompt: str) -> int:
        while True:
            size = input(f"{prompt}")
            if size.isdigit() and int(size) > 6:
                return int(size)
            else:
                print(
                    "The values ​​to be entered must be positive integers greater than 6",
                    end="\n\n",
                )

    def __position_elements_on_map(self, count: int, symbol: str):
        free_positions = [
            (row, column)
            for row in range(self.__rows_size)
            for column in range(self.__columns_size)
            if self.__map[row][column] == "."
        ]
        for row, column in sample(free_positions, k=count):
            self.__map[row][column] = symbol
            if symbol == "J":
                self.__actual_row_position = row
                self.__actual_column_position = column
