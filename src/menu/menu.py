import readchar


def welcome_menu() -> None:
    print("Welcome to Dig a hole - Dungeon")
    print("Have fun exploring the dungeon")
    print("First of all, you need to create the map of the dungeon", end="\n\n")


def game_menu() -> str:
    print("Press one of the following keys to move the player: ")
    print("w => Up")
    print("s => Down")
    print("d => Right")
    print("a => Left")
    print("e => Exit Game", end="\n\n")
    moves = {"w": "up", "s": "down", "a": "left", "d": "right", "e": "exit"}
    while True:
        key = readchar.readkey().lower()
        if key in moves:
            return moves.get(key)
        print("You must press only the values from the menu\n")


def show_statistics(
    number_treasures: int,
    collected_treasures: int,
    life_points: int,
    movements_performed: int,
) -> None:
    print("----------------------- STATISTICS -------------------------")
    print(f"Treasures inside the dungeon: {number_treasures}")
    print(f"Collected treasures: {collected_treasures}")
    print(f"Life points: {life_points}")
    print(f"Movements performed: {movements_performed}", end="\n\n")
