from greet import greet


def test_default_returns_informal():
    assert greet("Ada") == "Hello, Ada!"


def test_formal_true_returns_formal():
    assert greet("Ada", formal=True) == "Good day, Ada."


def test_formal_false_explicit_matches_default():
    assert greet("Ada", formal=False) == greet("Ada")
