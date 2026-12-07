"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : List Comprehension
Day : 13
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/13_Day_List_comprehension/13_list_comprehension.md

"""


"""
Q1: Filter only negative numbers and zero using list comprehension.
"""
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
filtered_numbers = [number for number in numbers if number <= 0]
print(filtered_numbers)


"""
Q2: Flatten the given list of lists into a one dimensional list.
"""
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [number for row in list_of_lists for number in row]
print(flattened_list)


"""
Q3: Create a list of tuples containing each number from 0 to 10,
followed by its powers from 0 to 5, using list comprehension.
"""
powers = [(number, 1, number, number ** 2, number ** 3, number ** 4, number ** 5)
          for number in range(11)]
print(powers)


"""
Q4: Flatten the countries list into uppercase country names,
three-letter abbreviations and city names.
"""
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flattened_countries = [[country.upper(), country[:3].upper(), city.upper()]
                       for row in countries for country, city in row]
print(flattened_countries)


"""
Q5: Change the countries list into a list of dictionaries
with uppercase country and city names.
"""
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
country_dictionaries = [{'country': country.upper(), 'city': city.upper()}
                        for row in countries for country, city in row]
print(country_dictionaries)


"""
Q6: Change the names list into a list of concatenated full names.
"""
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
full_names = [firstname + ' ' + lastname
              for row in names for firstname, lastname in row]
print(full_names)


"""
Q7: Write lambda functions to find the slope and y-intercept
of a line written as ax + by + c = 0, where a and b are not both zero.
"""
calculate_slope = lambda a, b, c: -a / b if b != 0 else 'Slope is undefined.'
calculate_y_intercept = lambda a, b, c: -c / b if b != 0 else 'No unique y-intercept.'

print(calculate_slope(2, -1, 3))
print(calculate_y_intercept(2, -1, 3))
