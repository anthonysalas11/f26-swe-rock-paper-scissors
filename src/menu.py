from game_logic import play_round, view_stats


def show_menu():
    while True:
        print("1: play round")
        print("2: view stats")
        print("3: exit")
        users_choice = input("choose actions (1-3) player ").strip()
        if users_choice == "1":
            play_round()
        elif users_choice == "2":
            view_stats()
        elif users_choice == "3":
            print("goodbye player 🤣")
            view_stats()
            break
        else:
            print("invalid choice please select 1-3")
