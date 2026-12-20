class Dog:
    def __init__(self, name, bread):
        self.name = name
        self.bread = bread

# Create dog objects - using positional arguments
dog1 = Dog("Buddy" "Golden Retriever")
dog2 = Dog("Max", "Beagle")

# Or with named arguments (clearer)
dog3 = Dog(name="Charlie", bread="Poodie")

print(dog1.name)
print(dog2.bread)