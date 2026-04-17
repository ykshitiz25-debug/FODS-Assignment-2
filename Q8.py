numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
unique_sorted = sorted(set(numbers))
print("List without duplicates, sorted:", unique_sorted)