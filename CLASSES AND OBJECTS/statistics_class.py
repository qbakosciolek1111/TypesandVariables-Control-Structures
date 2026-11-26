class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self, number):
        self.numbers.append(number)

    def display_numbers(self):
        print("Numbers:", " ".join(str(n) for n in self.numbers))

    def maximum(self):
        return max(self.numbers)

    def minimum(self):
        return min(self.numbers)

    def mean(self):
        return sum(self.numbers) / len(self.numbers)

    def median(self):
        sorted_numbers = sorted(self.numbers)
        n = len(sorted_numbers)
        middle = n // 2
        if n % 2 == 1:
            return sorted_numbers[middle]
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2

    def print_statistics(self):
        print(f"Minimum: {self.minimum()}")
        print(f"Maximum: {self.maximum()}")
        print(f"Mean:    {self.mean():.2f}")
        print(f"Median:  {self.median()}")