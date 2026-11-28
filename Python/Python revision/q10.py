def is_even(n):
    return n % 2 ==0

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i ==0:
            return False

    return True

def digit_sum(n):
    total = 0
    for digit in str(abs(n)):
        total += int(digit)
    return total

def analyze(n):
    even = is_even(n)
    prime = is_prime(n)
    digits = len(str(abs(n)))
    total = digit_sum(n)
    palindrome = str(n) == str(n)[::-1]

    return even, prime, digits, total, palindrome

print(analyze(121))
print(analyze(13))
