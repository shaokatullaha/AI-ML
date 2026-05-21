def is_in_list(numbers, target):
    return target in numbers

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter the number to search for: "))

result = is_in_list(numbers, target)

if result:
    print(f"{target} is in the list!")
else:
    print(f"{target} is not in the list.")