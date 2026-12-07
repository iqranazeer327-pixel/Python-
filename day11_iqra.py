"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : Functions
Day : 11
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/11_Day_Functions/11_functions.md

"""

import cmath
import keyword
import math
from data.countries_data import countries_data


"""
Exercises: Level 1

Q1: Declare add_two_numbers, which takes two parameters and returns their sum.
"""
def add_two_numbers(a, b):
    return a + b

print(add_two_numbers(5, 7))


"""
Q2: Write area_of_circle to calculate the area using pi x r x r.
"""
def area_of_circle(radius):
    if radius < 0:
        raise ValueError('Radius cannot be negative.')
    return math.pi * radius ** 2

print(area_of_circle(2))


"""
Q3: Write add_all_nums to sum any number of numeric arguments.
Give feedback if an argument is not a number.
"""
def add_all_nums(*numbers):
    total = 0
    for number in numbers:
        if type(number) not in (int, float, complex):
            return 'All arguments must be numbers.'
        total += number
    return total

print(add_all_nums(2, 3, 5))
print(add_all_nums(2, 'three', 5))


"""
Q4: Convert Celsius to Fahrenheit using (C x 9/5) + 32.
"""
def convert_celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

print(convert_celsius_to_fahrenheit(25))


"""
Q5: Write check_season, which takes a month and returns its season.
"""
def check_season(month):
    month = month.strip().lower()
    if month in ['september', 'october', 'november']:
        return 'Autumn'
    elif month in ['december', 'january', 'february']:
        return 'Winter'
    elif month in ['march', 'april', 'may']:
        return 'Spring'
    elif month in ['june', 'july', 'august']:
        return 'Summer'
    return 'Invalid month.'

print(check_season('December'))


"""
Q6: Calculate the slope of a line through two points (x1, y1) and (x2, y2).
"""
def calculate_slope(x1, y1, x2, y2):
    if x1 == x2:
        return 'Slope is undefined.'
    return (y2 - y1) / (x2 - x1)

print(calculate_slope(1, 2, 3, 6))


"""
Q7: Solve ax squared + bx + c = 0 and return its solution set.
"""
def solve_quadratic_eqn(a, b, c):
    if a == 0:
        if b != 0:
            return {-c / b}
        if c == 0:
            return 'Infinitely many solutions.'
        return set()

    discriminant = b ** 2 - 4 * a * c
    if discriminant >= 0:
        root = math.sqrt(discriminant)
    else:
        root = cmath.sqrt(discriminant)
    return {(-b + root) / (2 * a), (-b - root) / (2 * a)}

print(solve_quadratic_eqn(1, -5, 6))


"""
Q8: Write print_list to print each element of a list.
"""
def print_list(items):
    for item in items:
        print(item)

print_list(['Python', 'HTML', 'CSS'])


"""
Q9: Write reverse_list to reverse a list using a loop.
"""
def reverse_list(items):
    reversed_items = []
    for index in range(len(items) - 1, -1, -1):
        reversed_items.append(items[index])
    return reversed_items

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(['A', 'B', 'C']))


"""
Q10: Write capitalize_list_items to return a list of capitalized strings.
"""
def capitalize_list_items(items):
    capitalized_items = []
    for item in items:
        capitalized_items.append(item.capitalize())
    return capitalized_items

print(capitalize_list_items(['python', 'html', 'css']))


"""
Q11: Write add_item to add an item at the end of a list and return the list.
"""
def add_item(items, item):
    items.append(item)
    return items

print(add_item(['Potato', 'Tomato', 'Mango', 'Milk'], 'Meat'))
print(add_item([2, 3, 7, 9], 5))


"""
Q12: Write remove_item to remove an item from a list and return the list.
"""
def remove_item(items, item):
    if item in items:
        items.remove(item)
    return items

print(remove_item(['Potato', 'Tomato', 'Mango', 'Milk'], 'Mango'))
print(remove_item([2, 3, 7, 9], 3))


"""
Q13: Write sum_of_numbers to add all numbers from 0 to the given number.
"""
def sum_of_numbers(number):
    total = 0
    for value in range(number + 1):
        total += value
    return total

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))


"""
Q14: Write sum_of_odds to add all odd numbers from 0 to the given number.
"""
def sum_of_odds(number):
    total = 0
    for value in range(number + 1):
        if value % 2 != 0:
            total += value
    return total

print(sum_of_odds(100))


"""
Q15: Write sum_of_even to add all even numbers from 0 to the given number.
"""
def sum_of_even(number):
    total = 0
    for value in range(number + 1):
        if value % 2 == 0:
            total += value
    return total

print(sum_of_even(100))


"""
Exercises: Level 2

Q1: Write evens_and_odds to count even and odd numbers from 0 to a positive integer.
"""
def evens_and_odds(number):
    if type(number) is not int or number < 0:
        raise ValueError('Enter a non-negative integer.')
    evens = 0
    odds = 0
    for value in range(number + 1):
        if value % 2 == 0:
            evens += 1
        else:
            odds += 1
    return f'The number of odds are {odds}.\nThe number of evens are {evens}.'

print(evens_and_odds(100))


"""
Q2: Write factorial, which takes a whole number and returns its factorial.
"""
def factorial(number):
    if type(number) is not int or number < 0:
        raise ValueError('Enter a non-negative integer.')
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result

print(factorial(5))


"""
Q3: Write is_empty to check if a value is empty.
"""
def is_empty(value):
    if value is None:
        return True
    if isinstance(value, (str, list, tuple, dict, set, frozenset, range, bytes, bytearray)):
        return len(value) == 0
    return False

print(is_empty([]))
print(is_empty([1, 2]))


"""
Q4: Write functions for mean, median, mode, range, variance and standard deviation.
Return all tied modes as a list. Use population variance and standard deviation.
"""
def calculate_mean(numbers):
    if not numbers:
        raise ValueError('The list cannot be empty.')
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    if not numbers:
        raise ValueError('The list cannot be empty.')
    ordered_numbers = sorted(numbers)
    middle = len(ordered_numbers) // 2
    if len(ordered_numbers) % 2 == 0:
        return (ordered_numbers[middle - 1] + ordered_numbers[middle]) / 2
    return ordered_numbers[middle]

def calculate_mode(numbers):
    if not numbers:
        raise ValueError('The list cannot be empty.')
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1
    highest_count = max(counts.values())
    modes = []
    for number, count in counts.items():
        if count == highest_count:
            modes.append(number)
    return modes

def calculate_range(numbers):
    if not numbers:
        raise ValueError('The list cannot be empty.')
    return max(numbers) - min(numbers)

def calculate_variance(numbers):
    mean = calculate_mean(numbers)
    total = 0
    for number in numbers:
        total += (number - mean) ** 2
    return total / len(numbers)

def calculate_std(numbers):
    return math.sqrt(calculate_variance(numbers))

numbers = [2, 4, 4, 4, 5, 5, 7, 9]
print(calculate_mean(numbers))
print(calculate_median(numbers))
print(calculate_mode(numbers))
print(calculate_range(numbers))
print(calculate_variance(numbers))
print(calculate_std(numbers))


"""
Q5: Write greet with a default name of Guest.
"""
def greet(name='Guest'):
    print(f'Hello, {name}!')

greet()
greet('Alice')


"""
Q6: Write show_args to print any number of named arguments and their values.
"""
def show_args(**args):
    details = []
    for name, value in args.items():
        details.append(f'{name}: {value}')
    print('Received: ' + ', '.join(details))

show_args(name='Alice', age=30, city='New York')
show_args(name='Bob', pet='Fluffy, the bunny')


"""
Exercises: Level 3

Q1: Write is_prime to check if a number is prime.
"""
def is_prime(number):
    if type(number) is not int or number < 2:
        return False
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True

print(is_prime(7))
print(is_prime(9))


"""
Q2: Check if all items in a list are unique.
"""
def all_items_unique(items):
    seen = []
    for item in items:
        if item in seen:
            return False
        seen.append(item)
    return True

print(all_items_unique([1, 2, 3]))
print(all_items_unique([1, 2, 1]))


"""
Q3: Check if all items in a list have the same data type.
"""
def all_same_type(items):
    if not items:
        return True
    first_type = type(items[0])
    for item in items:
        if type(item) is not first_type:
            return False
    return True

print(all_same_type([1, 2, 3]))
print(all_same_type([1, 'two', 3]))


"""
Q4: Check if a provided name is a valid Python variable name.
"""
def is_valid_variable(name):
    return (isinstance(name, str) and name.isidentifier()
            and not keyword.iskeyword(name) and name != '__debug__')

print(is_valid_variable('student_name'))
print(is_valid_variable('2name'))
print(is_valid_variable('class'))


"""
Q5: Using countries_data.py, return the top 10 or 20 languages by country
count and the top 10 or 20 countries by population in descending order.
"""
def most_spoken_languages(data, number=10):
    counts = {}
    for country in data:
        for language in country['languages']:
            counts[language] = counts.get(language, 0) + 1
    ranking = []
    for language, count in counts.items():
        ranking.append((count, language))
    ranking.sort(reverse=True)
    return ranking[:number]

def most_populated_countries(data, number=10):
    ranking = sorted(data, key=lambda country: country['population'], reverse=True)
    result = []
    for country in ranking[:number]:
        result.append({'country': country['name'], 'population': country['population']})
    return result

print(most_spoken_languages(countries_data, 10))
print(most_spoken_languages(countries_data, 20))
print(most_populated_countries(countries_data, 10))
print(most_populated_countries(countries_data, 20))
