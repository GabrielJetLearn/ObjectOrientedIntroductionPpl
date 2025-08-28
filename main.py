class Fruit:
    def __init__(self, color, taste, shape, preference):
        self.color = color
        self.taste = taste
        self._shape = shape         # use _shape to protect with property
        self.preference = preference

    # Getter & Setter using @property
    @property
    def shape(self):
        return self._shape

    @shape.setter
    def shape(self, new_shape):
        self._shape = new_shape

    # Custom method to increase preference
    def increase_preference(self):
        self.preference += 1

    # Show fruit details
    def show(self):
        print(f"Hello I am a fruit with {self.color}, {self._shape}, {self.taste}, {self.preference}")

# ----- Example usage -----
apple = Fruit("red", "sour", "round", 1)

apple.show()
apple.increase_preference()
print(apple.shape)     # Getter works like a normal attribute
apple.shape = "sphere" # Setter works like assignment
apple.show()
