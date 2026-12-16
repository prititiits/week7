from greeting import get_greeting


def say_hello(hour, name):
    greeting = get_greeting(hour)
    print(f"{greeting}, {name}!")
