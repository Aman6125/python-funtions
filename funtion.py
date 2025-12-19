#1. Write a Python function that takes a list of numbers as input and returns the sum of all even numbers in the list.
# def sum_even_numbers(lst):
#     total = 0
#     for num in lst:
#         if num % 2 == 0:
#             total += num
#     return total

# print(sum_even_numbers([1, 2, 3, 4, 6]))

# 2. Create a Python function that accepts a string and returns the reverse of that string.
# def reverse_string(s):
#     return s[::-1]

# print(reverse_string("Python")

# 3. Implement a Python function that takes a list of integers and returns a new list containing the squares of
# each number)
# def square_numbers(lst):
#     result = []
#     for num in lst:
#         result.append(num * num)
#     return result

# print(square_numbers([1, 2, 3, 4]))

# 4. Write a Python function that checks if a given number is prime or not from 1 to 200.
# def is_prime(n):
#     if n <= 1 or n > 200:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

# print(is_prime(17))

# 5. Create an iterator class in Python that generates the Fibonacci sequence up to a specified number of
# terms.
# class Fibonacci:
#     def __init__(self, n):
#         self.n = n
#         self.a = 0
#         self.b = 1
#         self.count = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.count >= self.n:
#             raise StopIteration
#         value = self.a
#         self.a, self.b = self.b, self.a + self.b
#         self.count += 1
#         return value

# for num in Fibonacci(5):
#     print(num)


# 6. Write a generator function in Python that yields the powers of 2 up to a given exponent.
# def power_of_two(n):
#     for i in range(n + 1):
#         yield 2 ** i

# for value in power_of_two(4):
#     print(value)

# 7. Implement a generator function that reads a file line by line and yields each line as a string.
# def read_file(filename):
#     with open(filename, 'r') as file:
#         for line in file:
#             yield line

# for line in read_file("sample.txt"):
#     print(line)

# 8. Use a lambda function in Python to sort a list of tuples based on the second element of each tuple.
# data = [(1, 4), (3, 2), (5, 1)]
# sorted_data = sorted(data, key=lambda x: x[1])

# print(sorted_data)

# 9. Write a Python program that uses `map()` to convert a list of temperatures from Celsius to Fahrenheit.
# celsius = [0, 10, 20, 30]

# fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
# print(fahrenheit)

# 10. Create a Python program that uses `filter()` to remove all the vowels from a given string.
# def remove_vowels(string):
#     vowels = "aeiouAEIOU"
#     return ''.join(filter(lambda x: x not in vowels, string))

# print(remove_vowels("Hello World"))

# 11 Imagine an accounting routine used in a book shop. It works on a list with sublists, which look like this:
orders = [
    [34587, "Learning Python, Mark Lutz", 4, 40.95],
    [98762, "Programming Python, Mark Lutz", 5, 56.80],
    [77226, "Head First Python, Paul Barry", 3, 32.95],
    [88112, "Einführung in Python3, Bernd Klein", 3, 24.99]
]

result = list(
    map(
        lambda x: (
            x[0],                                # Order number
            x[2] * x[3] + 10 if x[2] * x[3] < 100 else x[2] * x[3]
        ),
        orders
    )
)

print(result)
