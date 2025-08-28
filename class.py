 # Defining a class
class Batman:
    strength = "Strong"   # Attribute

    # Method
    def fly(self):
        print("Batman is flying! 🦇")


# Creating an object
my_batman = Batman()

# Accessing attribute
print(my_batman.strength)

# Calling method
my_batman.fly()

# OOP Concepts: Encapsulation, Inheritance, Polymorphism
class Superhero:
    def __init__(self, name, color):
        self._name = name      # Encapsulation (protected attribute)
        self._color = color

    def fly(self):
        print(f"{self._name} is flying!")  # Default fly method
    def get_color(self):
        return self._color

# (Inheritance)
class Batman(Superhero):
    def __init__(self, color, weapon):
        super().__init__("Batman", color)   
        self.weapon = weapon

    # Polymorphism 
    def fly(self):
        print(f"{self._name} is gliding with his cape!")

    def use_weapon(self):
        print(f"{self._name} uses {self.weapon}!")


# Create object
batman = Batman("Black", "Batarang")

# Test
print(batman.get_color())   # Access inherited method
batman.fly()            
batman.use_weapon()





