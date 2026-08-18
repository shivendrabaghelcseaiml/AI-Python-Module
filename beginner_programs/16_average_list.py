numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

total = 0

for number in numbers:
    total += number

average = total / len(numbers)

print("Average:", average)