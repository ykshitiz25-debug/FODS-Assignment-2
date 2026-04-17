def is_armstrong(s):
    digits = [int(d) for d in s if d.isdigit()]
    n = int(''.join(str(d) for d in digits))
    power = len(digits)
    total = sum(d ** power for d in digits)
    if total == n:
        print(f"'{s}' is an Armstrong number")
    else:
        print(f"'{s}' is not an Armstrong number")

string_input = input("Enter a string: ")
is_armstrong(string_input)