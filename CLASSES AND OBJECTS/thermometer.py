import random


class Thermometer:
    def __init__(self):
        self.is_on = False
        self.temperature = None

    def turn_on(self):
        self.is_on = True
        print("Thermometer is on.")

    def turn_off(self):
        self.is_on = False
        print("Thermometer is off.")

    def measure(self):
        if not self.is_on:
            print("Cannot measure, the thermometer is off.")
            return
        # random value from 34.0 to 42.0, accuracy 0.1
        self.temperature = random.randint(340, 420) / 10

    def display(self):
        if self.temperature is None:
            print("No measurement yet.")
            return
        text = f"Temperature: {self.temperature:.1f}C"
        if self.temperature >= 37.0:
            text += " (fever)"
        print(text)
        if self.temperature >= 41.0:
            print("CRITICAL TEMPERATURE!!")