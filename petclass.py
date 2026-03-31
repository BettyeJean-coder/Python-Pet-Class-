#Pet Classes 
# This code defines two classes, Cat and Dog, each with their own attributes and methods. The Cat class has a method to meow, while the Dog class has methods
# to bark and fetch. The code then creates instances of both classes and demonstrates their functionality by calling their methods and printing the results. Finally, it also shows the age of the cat.
# Made by: Bettye Taylor 
# Date: 10/2/2024
# Active Recall: Time for Completion: 15 minutes
class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def meow(self):
        return "Meow!"
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.breed = "Small Dog"

    def bark(self):
        return "Woof!"
    def fetch(self):
        return "Fetching the ball!"

#Creating instances of the classes

my_cat = Cat("Winston", 3)
my_dog = Dog("Buddy", 5)

input("Press Enter to see the cat's meow and the dog's bark...")
print(f"{my_cat.name} says: {my_cat.meow()}")
print(f"{my_dog.name} says: {my_dog.bark()}")
input("Press Enter to see the dog's fetch action...")
# Demonstrating the dog's fetch method and breed
print(f"{my_dog.name} is: {my_dog.fetch()}")
print(f"{my_dog.name} is a {my_dog.breed}.")

print(f"{my_cat.name} is {my_cat.age} years old.")
