from hello.greeting import goodbye, greet


def test_greet():
    assert greet("world") == "Hello, world!"


def test_goodbye():
    assert goodbye("world") == "Goodbye, world!"
