class Car:
    def __init__(self, engine, color, brand, wheels):
        self.engine = engine
        self.color = color
        self.brand = brand
        self.wheels = wheels

    def beep(self):
        print("I'm a", self.brand, "car and I say beep!")
        
henry = Car("v8", "black", "Honda", 3)
henry.beep()

neel= Car("v9000", "royal blue", "Ferrari", -1)
neel.beep()

neel.brand = "tesla"
neel.beep()