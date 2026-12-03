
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

    def grow(self) -> None:
        self._height += 2.1

    def age(self) -> None:
        self._age += 1

    def show(self) -> str:
        name = self.name.capitalize()
        return (
            f"{name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
            )


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.is_bloomed = False

    def bloom(self):
        self.is_bloomed = True
        name = self.name.capitalize()
        print(f"{name} is blooming beautifully!")

    def show(self) -> str:
        return f"{super().show()}\n Color: {self.color}"


class Tree(Plant):
    def __init__(self, name, height, age,  trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> str:
        return f"{super().show()}\n Trunk diameter: {self.trunk_diameter}"
