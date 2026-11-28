# main.py
from thermometer import Thermometer


def main():
    thermometer = Thermometer()        # 1. tworzy termometr
    thermometer.turn_on()              # 2. włącza
    thermometer.measure()              # 3. mierzy (losuje)
    thermometer.display()              # 4. wyświetla wynik
    thermometer.turn_off()             # 5. wyłącza

if __name__ == "__main__":
    main()