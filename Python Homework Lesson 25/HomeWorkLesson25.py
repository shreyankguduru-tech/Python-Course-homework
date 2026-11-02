class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

dog1 = Dog("Labrador", "Golden")
dog2 = Dog("Pug", "Black")




print("Animal:", Dog.animal)
print(" Dog 1 Breed:", dog1.breed)
print(" Dog 1 Colour:", dog1.colour)

print()

print("Animal:", Dog.animal)
print("Dog 2 Breed:", dog2.breed)
print("dog 2 Colour:", dog2.colour)