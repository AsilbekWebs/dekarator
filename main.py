# 1 Convert a string to an array
# def string_to_array(s):
#     if s == "":
#         return [""]
#     result = s.split(" ")
#     return result

# 2 If you can't sleep, just count sheep!!
# def count_sheep(n):
#     result = ""
#     for i in range(1, n+1):
#         result += f"{i} sheep..."
#     return result

# 3 DNA to RNA Conversion
# def dna_to_rna(dna):
#     return dna.replace


# 4 Convert a String to a Number!
# def string_to_number(s):
#     return int(s)

# 5 Is there a vowel in there?
# def is_vow(inp):
#     vowels = {97:"a", 101:"e", 105:"i", 111:"o", 117:"u"}
#     result = []
#     for i in inp:
#         if i in vowels:
#             result.append(vowels[i])
#         else:
#             result.append(i)
#     return result

# 1
# def positive_numbers(func):
#     def wrapper(*args, **kwargs):
#         for i in args:
#             if i < 0:
#                 raise ValueError("Manfiy son kiritish mumkin emas!")
#         return func(*args, **kwargs)
#     return wrapper
#
# @positive_numbers
# def add(a, b):
#     return a + b
#
# print(add(5, 3))
# print(add(-5, 3))

# 2
# def uppercase(func):
#     def wrapper(*args, **kwargs):
#         return func(*args, **kwargs).upper()
#     return wrapper
#
# @uppercase
# def greet(name):
#     return f"{name}"
#
# print(greet("sewd"))

# 3
# def password_checker(func):
#     def wrapper(password, *args, **kwargs):
#         if len(password) < 8:
#             raise ValueError("Parol kamida 8 ta belgidan iborat bo‘lishi kerak!")
#         return func(password, *args, **kwargs)
#     return wrapper
#
# @password_checker
# def login(password):
#     return f"Parol qabul qilindi {password}"
#
# print(login("12345678"))
#

# 4
# def only_even(func):
#     def wrapper(*args, **kwargs):
#         for i in list(args) + list(kwargs.values()):
#             if i % 2 != 0:
#                 raise ValueError("Faqat juft sonlarga ruxsat!")
#         return func(*args, **kwargs)
#     return wrapper
#
# @only_even
# def multiply(a, b):
#     return a * b
#
# print(multiply(4, 6))

# 5
# def call_counter(func):
#     def wrapper(*args, **kwargs):
#         wrapper.count += 1
#         print(f"Function called {wrapper.count} times")
#         return func(*args, **kwargs)
#     wrapper.count = 0
#     return wrapper
#
# @call_counter
# def my_function():
#     print("Hello!")
#
# my_function()
# my_function()
# my_function()
#

# 6
# def int_only(func):
#     def wrapper(*args, **kwargs):
#         for arg in list(args) + list(kwargs.values()):
#             if not isinstance(arg, int):
#                 print("Faqat integer mumkin")
#                 return
#         return func(*args, **kwargs)
#     return wrapper
#
# @int_only
# def add(a, b):
#     return a + b
#
#
# print(add(2, 3))
# print(add(2, "salom"))

# 7
# def logger(func):
#     def wrapper(*args, **kwargs):
#         print(f"Function: {func.__name__}")
#         print(f"Arguments: args={args}, kwargs={kwargs}")
#         result = func(*args, **kwargs)
#         print(f"Result: {result}")
#         return result
#     return wrapper
#
# @logger
# def add(a, b):
#     return a + b
#
# @logger
# def greet(name):
#     return f"Salom, {name}!"
#
#
# add(2, 3)
# greet("Ali")

# 8
# def safe_divide(func):
#     def wrapper(a, b):
#         if b == 0:
#             print("Nolga bo‘lish mumkin emas")
#             return
#         return func(a, b)
#     return wrapper
#
# @safe_divide
# def divide(a, b):
#     return a / b
#
#
# print(divide(10, 2))
# print(divide(10, 0))

# 10
# import time
#
# def logger(func):
#     def wrapper(*args, **kwargs):
#         print(f"[LOGGER] Function: {func.__name__}")
#         print(f"[LOGGER] Arguments: args={args}, kwargs={kwargs}")
#         result = func(*args, **kwargs)
#         print(f"[LOGGER] Result: {result}")
#         return result
#     return wrapper
#
# def timer(func):
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"[TIMER] Execution time: {end - start:.6f} seconds")
#         return result
#     return wrapper
#
# def uppercase(func):
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         if isinstance(result, str):
#             return result.upper()
#         return result
#     return wrapper
#
# @logger
# @timer
# @uppercase
# def greet(name):
#     return f"Salom, {name}!"


# print(greet("Ali"))
