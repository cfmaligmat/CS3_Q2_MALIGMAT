class Person:
    """Parent class representing a general person."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name:\t{self.name}")
        print(f"Age:\t{self.age}")


# Instantiate person1 and display its information
person1 = Person("Lina", 20)
person1.display_info()