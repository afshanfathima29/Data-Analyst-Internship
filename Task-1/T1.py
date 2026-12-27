#2.1 
nums = [3, 8, 12, 5 ,20]

# Loop + condition inside a list
even_squares = [n ** 2 for n in nums if n % 2== 0]
print(even_squares)

#2.2
def factorial(n):
    """Return n! using recursion."""
    return 1 if n <= 1 else n * factorial(n - 1)
 
print(factorial(5))          
