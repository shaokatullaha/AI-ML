a = list(map(int, input("Enter numbers separated by spaces: ").split()))

new_list = [a[0], a[-1]]

print("Original list:", a)
print("New list:", new_list)