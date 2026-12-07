"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : Loops
Day : 10
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/10_Day_Loops/10_loops.md

"""

from data.countries import countries
from data.countries_data import countries_data


"""
Exercises: Level 1

Q1: Iterate from 0 to 10 using a for loop and a while loop.
"""
for number in range(11):
    print(number)

number = 0
while number <= 10:
    print(number)
    number += 1


"""
Q2: Iterate from 10 to 0 using a for loop and a while loop.
"""
for number in range(10, -1, -1):
    print(number)

number = 10
while number >= 0:
    print(number)
    number -= 1


"""
Q3: Print a triangle of seven rows using seven calls to print().
"""
for row in range(1, 8):
    print('#' * row)


"""
Q4: Use nested loops to print an eight by eight pattern of hashes.
"""
for row in range(8):
    for column in range(8):
        print('#', end=' ')
    print()


"""
Q5: Print the multiplication pattern from 0 x 0 to 10 x 10.
"""
for number in range(11):
    print(f'{number} x {number} = {number * number}')


"""
Q6: Print each item in the given list using a for loop.
"""
technologies = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
for technology in technologies:
    print(technology)


"""
Q7: Iterate from 0 to 100 and print only even numbers.
"""
for number in range(101):
    if number % 2 == 0:
        print(number)


"""
Q8: Iterate from 0 to 100 and print only odd numbers.
"""
for number in range(101):
    if number % 2 != 0:
        print(number)


"""
Exercises: Level 2

Q1: Use a for loop to find the sum of numbers from 0 to 100.
"""
total = 0
for number in range(101):
    total += number
print(f'The sum of all numbers is {total}.')


"""
Q2: Find the sum of all evens and the sum of all odds from 0 to 100.
"""
even_sum = 0
odd_sum = 0
for number in range(101):
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number
print(f'The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.')


"""
Exercises: Level 3

Q1: Extract countries containing 'land' from countries.py using a loop.
"""
land_countries = []
for country in countries:
    if 'land' in country.lower():
        land_countries.append(country)
print(land_countries)


"""
Q2: Reverse the fruit list using a loop.
"""
fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []
for index in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[index])
print(reversed_fruits)


"""
Q3: Find the total number of distinct languages, the ten most spoken
languages by country count, and the ten most populated countries
using countries_data.py.
"""
language_counts = {}
for country in countries_data:
    for language in country['languages']:
        if language in language_counts:
            language_counts[language] += 1
        else:
            language_counts[language] = 1

print('Total number of languages:', len(language_counts))

language_ranking = []
for language, count in language_counts.items():
    language_ranking.append((count, language))
language_ranking.sort(reverse=True)

print('Ten most spoken languages by country count:')
for count, language in language_ranking[:10]:
    print(language, count)

population_ranking = []
for country in countries_data:
    population_ranking.append((country['population'], country['name']))
population_ranking.sort(reverse=True)

print('Ten most populated countries in the dataset:')
for population, name in population_ranking[:10]:
    print(name, population)
