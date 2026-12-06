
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

    def show(self) -> str:
        status = (
            f"{self.name.capitalize()} is blooming beautifully!"
            if self.is_bloomed
            else f"{self.name.capitalize()} has not bloomed yet"
        )
        return (
                f"{super().show()}\n"
                f" Color: {self.color}\n"
                f"{status}"
                )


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
        return (
            f"{super().show()}\n Trunk diameter: {self.trunk_diameter:.1f}cm"
            )


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5

    def show(self) -> str:
        return (f"{super().show()}\n"
                f" Harvest season: {self.harvest_season}\n"
                f" Nutritional value: {int(self.nutritional_value)}"
                )


def ft_plant_types() -> None:
    rose = Flower("rose", 15, 10, "red")
    oak = Tree("Oak", 200, 365, 5)
    tomato = Vegetable("Tomato", 5, 10, "April", 0)
    print("=== Garden Plant Types ===")

    print("=== Flower")
    print(rose.show())
    print("[asking the rose to bloom]")
    rose = Flower("rose", 15, 10, "red")
    rose.bloom()
    print(rose.show())

    print("\n=== Tree")
    print(oak.show())
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    print(tomato.show())
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    print(tomato.show())


if __name__ == "__main__":
    ft_plant_types()
