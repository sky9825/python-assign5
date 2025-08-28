class Dove:
    def move(self):
        return "fly!"

class fish:
    def move(self):
        return "swim!"

# Polymorphism in action
for animal in [Dove(), fish()]:
    print(animal.move())