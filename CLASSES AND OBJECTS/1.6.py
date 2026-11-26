class Phone():
    def __init__(self, brand, model, battery_level):
        # states (attributes)
        self.brand = brand
        self.model = model
        self.battery_level = battery_level  # in percent
        self.is_on = False
        self.volume = 5

    # behaviors (methods)
    def turn_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is turned on.")

    def turn_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is turned off.")

    def call(self, number):
        if self.is_on:
            print(f"Calling {number}...")
            self.battery_level -= 2
        else:
            print("Cannot call, the phone is turned off.")

    def charge(self, percent):
        self.battery_level = min(100, self.battery_level + percent)
        print(f"Charging... battery level: {self.battery_level}%")

    def show_properties(self):
        print("PHONE PROPERTIES")
        print("================")
        print(f"Brand:   {self.brand}")
        print(f"Model:   {self.model}")
        print(f"Battery: {self.battery_level}%")
        print(f"Volume:  {self.volume}")
        print(f"State:   {'on' if self.is_on else 'off'}")


def main():
    my_phone = Phone("Samsung", "Galaxy S23", 60)

    my_phone.show_properties()
    print()
    my_phone.call("123456789")   # phone is off
    my_phone.turn_on()
    my_phone.call("123456789")
    my_phone.charge(50)
    print()
    my_phone.show_properties()
    my_phone.turn_off()

if __name__ == "__main__":
    main()