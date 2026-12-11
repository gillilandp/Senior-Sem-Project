# testing specific instances in app.py 
import pytest
from app import (calculate_substituted_measure, get_cooking_label, get_flag_emoji, get_prep_label)

@pytest.mark.parametrize("words,expected", [
    (59, "Quick and Easy"),
    (60, "Standard Cooking"),
    (100, "Standard Cooking"),
    (101, "Home cooked Special (Longer Recipe)"),
])


def test_cooking_label_thresholds(words, expected):
    assert get_cooking_label("word " * words) == expected

def test_cooking_label_accepts_list_and_none():
    assert get_cooking_label(["Mix.", "Bake."]) == "Quick and Easy"
    assert get_cooking_label(None) == "Quick and Easy"


