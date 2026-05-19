from keyboard import read_event, KEY_UP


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
    while True:
        key = read_event()
        if key.event_type == KEY_UP:
            if key.name == "w":
                return "up"
            elif key.name == "s":
                return "down"
            elif key.name == "a":
                return "left"
            elif key.name == "d":
                return "right"
            elif key.name == "e":
                return "exit"
            else:
                print("You must press only the values ​​from the menu", end="\n\n")


def show_statistics(
    number_treasures: int,
    collected_treasures: int,
    life_points: int,
    movements_performed: int,
):
    print("----------------------- STATISTICS -------------------------")
    print(f"Treasures inside the dungeon: {number_treasures}")
    print(f"Collected treasures: {collected_treasures}")
    print(f"Life points: {life_points}")
    print(f"Movements performed: {movements_performed}", end="\n\n")
