"""Simple tests for greeter.py."""

from greeter import get_greeting


def test_morning():
    assert get_greeting("Alice", 5) == "Good morning, Alice!"
    assert get_greeting("Alice", 8) == "Good morning, Alice!"
    assert get_greeting("Alice", 11) == "Good morning, Alice!"


def test_afternoon():
    assert get_greeting("Alice", 12) == "Good afternoon, Alice!"
    assert get_greeting("Alice", 14) == "Good afternoon, Alice!"
    assert get_greeting("Alice", 16) == "Good afternoon, Alice!"


def test_evening():
    assert get_greeting("Alice", 17) == "Good evening, Alice!"
    assert get_greeting("Alice", 19) == "Good evening, Alice!"
    assert get_greeting("Alice", 20) == "Good evening, Alice!"


def test_night():
    assert get_greeting("Alice", 21) == "Good night, Alice!"
    assert get_greeting("Alice", 23) == "Good night, Alice!"
    assert get_greeting("Alice", 0) == "Good night, Alice!"
    assert get_greeting("Alice", 4) == "Good night, Alice!"


def test_blank_name_defaults_to_world():
    assert get_greeting("", 9) == "Good morning, World!"
    assert get_greeting("   ", 9) == "Good morning, World!"


def test_trims_extra_spaces():
    assert get_greeting("  Bob  ", 14) == "Good afternoon, Bob!"


if __name__ == "__main__":
    test_morning()
    test_afternoon()
    test_evening()
    test_night()
    test_blank_name_defaults_to_world()
    test_trims_extra_spaces()
    print("All tests passed!")
