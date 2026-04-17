def count_occurrences(lst):
    freq = {}
    for num in lst:
        freq[num] = freq.get(num, 0) + 1
    return freq

print(count_occurrences([1, 2, 3, 2, 1, 3, 4, 5, 4]))
print(count_occurrences([10, 20, 10, 30, 20, 10]))
print(count_occurrences([5, 5, 5, 5, 5]))