class Plant():
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.stats = self.Stats()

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

    def grow(self, amount: float) -> None:
        self._height += amount
        self.stats.increment_grow()

    def age(self, num) -> None:
        self._age += num
        self.stats.increment_age()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show(self) -> str:
        self.stats.increment_show()
        name = self.name.capitalize()
        return (
            f"{name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
            )

    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def increment_grow(self) -> None:
            self._grow_calls += 1

        def increment_age(self) -> None:
            self._age_calls += 1

        def increment_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, "
                  f"{self._show_calls} show"
                  )


class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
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
            f" {status}"
        )


class Tree(Plant):
    def __init__(self, name, height, age,  trunk_diameter) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.stats = self.Stats()

    def produce_shade(self):
        self.stats.increment_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def increment_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade_calls} shade")

    def show(self) -> str:
        return (
            f"{super().show()}\n Trunk diameter: {self.trunk_diameter:.1f}cm"
            )


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self) -> str:
        return f"{super().show()}\n Seeds: {self.seeds}"


def display_plant_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.stats.display()


def ft_garden_analytics() -> None:
    rose = Flower("rose", 15, 10, "red")
    oak = Tree("oak", 200, 365, 5)
    sunflower = Seed("sunflower", 80, 45, "yellow")
    anonymous = Plant.create_anonymous()

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("\n=== Flower")
    print(rose.show())
    print("[statistics for Rose]")
    rose.stats.display()
    rose.grow(8)
    rose.bloom()
    print(rose.show())
    print("[statistics for Rose]")
    rose.stats.display()

    print("\n=== Tree")
    print(oak.show())
    print("[statistics for Oak]")
    oak.stats.display()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    oak.stats.display()

    print("\n=== Seed")
    print(sunflower.show())
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    print(sunflower.show())
    print("[statistics for Sunflower]")
    sunflower.stats.display()

    print("\n=== Anonymous")
    print(anonymous.show())
    display_plant_stats(anonymous)


if __name__ == "__main__":
    ft_garden_analytics()
