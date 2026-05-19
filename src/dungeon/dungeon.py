from random import randint


class Dungeon:
    def __init__(self):
        self.__rows_size = 0
        self.__columns_size = 0
        self.__map_area = 0
        self.__map = [[]]
        self.__actual_row_position = 0
        self.__actual_column_position = 0

    @property
    def map_area(self) -> int:
        return self.__map_area

    def create_map(self):
        print("Enter the row and column sizes for the map")
        print("Each value to be entered must be a positive integer greater than 6")
        while True:
            rows_size = input("Enter the rows size for the map: ")
            columns_size = input("Enter the columns size for the map: ")
            if (
                rows_size.isdigit()
                and columns_size.isdigit()
                and int(rows_size) > 6
                and int(columns_size) > 6
            ):
                self.__rows_size = int(rows_size)
                self.__columns_size = int(columns_size)
                self.__map_area = int(rows_size) * int(columns_size)
                break
            else:
                print(
                    "The values ​​to be entered must be positive integers greater than 6"
                )
        self.__map = [
            ["." for columns in range(int(columns_size))]
            for rows in range(int(rows_size))
        ]

    def position_elements_on_map(
        self,
        number_enemies: int,
        number_treasures: int,
        number_obstacles: int,
        number_events: int,
    ):
        self.__position_elements_on_map(number_enemies, "E")
        self.__position_elements_on_map(number_treasures, "T")
        self.__position_elements_on_map(number_obstacles, "X")
        self.__position_elements_on_map(number_events, "?")
        self.__position_elements_on_map(1, "S")
        self.__position_elements_on_map(1, "J")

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

    def __position_elements_on_map(self, numbers: int, symbol: str):
        while numbers > 0:
            random_position_rows = randint(0, self.__rows_size - 1)
            random_position_columns = randint(0, self.__columns_size - 1)
            if self.__map[random_position_rows][random_position_columns] == ".":
                self.__map[random_position_rows][random_position_columns] = symbol
                self.__actual_row_position = (
                    random_position_rows if symbol == "J" else 0
                )
                self.__actual_column_position = (
                    random_position_columns if symbol == "J" else 0
                )
                numbers -= 1
