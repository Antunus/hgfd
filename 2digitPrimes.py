def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_two_digit_primes():
    """Find all prime numbers with exactly 2 digits (10-99)."""
    primes = []
    
    for num in range(10, 100):
        if is_prime(num):
            primes.append(num)
    
    return primes

# Find and display all 2-digit primes
two_digit_primes = find_two_digit_primes()

print("All 2-digit prime numbers:")
print(two_digit_primes)
print(f"\nTotal count: {len(two_digit_primes)} primes")

# Display in a formatted grid
print("\nFormatted display:")
for i in range(0, len(two_digit_primes), 10):
    print(" ".join(f"{p:2d}" for p in two_digit_primes[i:i+10]))