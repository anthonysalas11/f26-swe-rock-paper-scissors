# Start your CLI app here.
#
# Run it with:  python3 src/main.py
#
# The brief is in PROJECT.md.

from menu import show_menu


def greet_player():
    print("Welcome to rock, paper, scissors ")
    show_menu()


if __name__ == "__main__":
    greet_player()
