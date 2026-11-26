from thermometer import Thermometer


def main():
    # 1. Create a thermometer
    thermometer = Thermometer()

    # 2. Turn thermometer on
    thermometer.turn_on()

    # 3. Measure temperature
    thermometer.measure()

    # 4. Display temperature
    thermometer.display()

    # 5. Turn thermometer off
    thermometer.turn_off()

if __name__ == "__main__":
    main()