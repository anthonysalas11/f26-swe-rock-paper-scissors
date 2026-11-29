from src.game_logic import determine_winner


def test_rock_beats_scissor():
    assert determine_winner("rock", "scissors") == "win"


def test_scissor_beats_paper():
    assert determine_winner("scissors", "paper") == "win"


def test_paper_loses_to_scissor():
    assert determine_winner("paper", "scissors") == "loss"


def test_same_choices_are_tie():
    assert determine_winner("rock", "rock") == "tie"
