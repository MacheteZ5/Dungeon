from src import Dungeon
from src import welcome_menu, game_menu, show_statistics

def __check_game_over(life_points, exit_found, collected_treasures, number_treasures):
    if life_points <= 0:
        return True, "The player lost all his life points. Game lost"
    if exit_found and collected_treasures == number_treasures:
        return True, "The player collected all the treasures and found the exit. Game won"
    return False, None

def main():
    welcome_menu()
    dungeon = Dungeon()
    dungeon.create_map()
    number_enemies = round(dungeon.map_area * 0.05)
    number_treasures = round(dungeon.map_area * 0.06)
    number_obstacles = round(dungeon.map_area * 0.05)
    number_events = round(dungeon.map_area * 0.03)
    dungeon.position_elements_on_map(
        number_enemies, number_treasures, number_obstacles, number_events
    )
    collected_treasures = 0
    life_points = 100
    movements_performed = 0
    exit_game = False
    exit_found = False
    game_result = ""
    while True:
        print("-----------------------------------------------------------", end="\n\n")
        show_statistics(
            number_treasures, collected_treasures, life_points, movements_performed
        )
        dungeon.show_map()
        movement_option = game_menu()
        if movement_option == "exit":
            game_result = (
                "The player decided to leave the dungeon. There was no victory"
            )
            exit_game = True
        else:
            horizontal_moves = {"up": -1, "down": 1}
            vertical_moves = {"left": -1, "right": 1}
            row_move = horizontal_moves.get(movement_option, 0)
            column_move = vertical_moves.get(movement_option, 0)
            results_action = dungeon.play_dungeon(row_move, column_move, exit_found)
            life_points += results_action[0]
            collected_treasures += results_action[1]
            exit_found = results_action[2]
            movements_performed += 1
            life_points = max(0, min(life_points, 100))
            if life_points <= 0:
                exit_game = True
                game_result = "The player lost all his life points. Game lost"
            if exit_found and collected_treasures == number_treasures:
                exit_game = True
                game_result = "The player collected all the treasures and found the exit. Game won"
        if exit_game:
            break
    print(f"{game_result}", end="\n\n")
    show_statistics(
        number_treasures, collected_treasures, life_points, movements_performed
    )


if __name__ == "__main__":
    main()
