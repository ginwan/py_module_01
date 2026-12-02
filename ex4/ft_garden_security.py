class Plant():
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = height
        self._age = age

    def get_height(self) -> float:
        return self._height

    def set_height(self, new_height: float):
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height

    def get_age(self) -> int:
        return self._age

    def set_age(self, new_age: int):
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age

    def show(self, text) -> str:
        name = self.name.capitalize()
        return (
            f"{text}: {name}:"
            f"{float(self.get_height())}cm, "
            f"{self.get_age()} days old"
            )


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print(f"{plant.show('Plant created')}\n")
    plant.set_height(25)
    plant.set_age(30)
    print(f"Height updated: {plant.get_height()}cm")
    print(f"Age updated: {plant.get_age()} days\n")
    plant.set_height(-4)
    plant.set_age(-5)
    print(f"\n{plant.show('Current state')}")


if __name__ == "__main__":
    ft_garden_security()
