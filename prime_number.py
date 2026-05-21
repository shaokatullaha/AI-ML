a = [8, 9, 10, 11, 13, 81, 101, 100, 94]

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

for number in a:
    if not is_prime(number):
        continue                          # skip non-prime numbers
    print(f"{number} is prime → square = {number ** 2}")