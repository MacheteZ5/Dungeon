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

    @property
    def map(self):
        for row in self.__map:
            print(row)
        print()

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
        self.__map[0][0] = "J"

    def play_dungeon(
        self,
        row_movement: int,
        column_movement: int,
        exit_found: bool,
    ):
        collected_treasures = 0
        life_points = 0
        if (
            (self.__actual_row_position + row_movement) < 0
            or (self.__actual_column_position + column_movement) < 0
            or (self.__actual_row_position + row_movement) >= self.__rows_size
            or (self.__actual_column_position + column_movement) >= self.__columns_size
        ):
            print(
                "The action to be carried out was denied because it attempts to exceed the limits of the dungeon"
            )
        else:
            if exit_found:
                self.__map[self.__actual_row_position][
                    self.__actual_column_position
                ] = "S"
                exit_found = False
            position_row_to_change = self.__actual_row_position + row_movement
            position_column_to_change = self.__actual_column_position + column_movement
            match self.__map[position_row_to_change][position_column_to_change]:
                case "E":
                    life_points = -30
                case "T":
                    collected_treasures = 1
                case "S":
                    exit_found = True
                case "X":
                    life_points = -20
                case "?":
                    random_result = randint(0, 2)
                    life_points_options = (30, 20, -10)
                    life_points = life_points_options[random_result]
            self.__map[self.__actual_row_position][self.__actual_column_position] = (
                "."
                if (
                    self.__map[self.__actual_row_position][
                        self.__actual_column_position
                    ]
                    != "S"
                )
                else "S"
            )
            self.__map[position_row_to_change][position_column_to_change] = "J"
            self.__actual_row_position = position_row_to_change
            self.__actual_column_position = position_column_to_change
        return (life_points, collected_treasures, exit_found)

    def __position_elements_on_map(self, numbers: int, symbol: str):
        while numbers > 0:
            random_position_rows = randint(0, self.__rows_size - 1)
            random_position_columns = randint(0, self.__columns_size - 1)
            if self.__map[random_position_rows][random_position_columns] == ".":
                if random_position_rows == 0 and random_position_columns == 0:
                    continue
                else:
                    self.__map[random_position_rows][random_position_columns] = symbol
                    numbers -= 1
