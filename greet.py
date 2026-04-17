def greet(name, *, formal=False):
    if formal:
        return f"Good day, {name}."
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
