"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : Modules
Day : 12
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/12_Day_Modules/12_modules.md

"""

import random
import string


"""
Exercises: Level 1

Q1: Write random_user_id to generate a random ID of six letters or digits.
"""
def random_user_id():
    characters = string.ascii_letters + string.digits
    user_id = ''
    for index in range(6):
        user_id += random.choice(characters)
    return user_id

print(random_user_id())


"""
Q2: Write user_id_gen_by_user with no parameters. Take the number of
characters and the number of IDs from user input, then generate the IDs.
"""
def user_id_gen_by_user():
    number_of_characters = int(input('Enter the number of characters per ID: '))
    number_of_ids = int(input('Enter the number of IDs: '))

    if number_of_characters <= 0 or number_of_ids < 0:
        raise ValueError('ID length must be positive and ID count cannot be negative.')

    characters = string.ascii_letters + string.digits
    user_ids = []
    for index in range(number_of_ids):
        user_id = ''
        for position in range(number_of_characters):
            user_id += random.choice(characters)
        user_ids.append(user_id)
    return '\n'.join(user_ids)

print(user_id_gen_by_user())


"""
Q3: Write rgb_color_gen to generate an RGB color with each value from 0 to 255.
"""
def rgb_color_gen():
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)
    return f'rgb({red},{green},{blue})'

print(rgb_color_gen())


"""
Exercises: Level 2

Q1: Write list_of_hexa_colors to return the requested number of hex colors.
Each color starts with # followed by six hexadecimal characters.
"""
def list_of_hexa_colors(number=1):
    if type(number) is not int or number < 0:
        raise ValueError('Enter a non-negative integer for the number of colors.')

    colors = []
    for index in range(number):
        color = '#'
        for position in range(6):
            color += random.choice('0123456789abcdef')
        colors.append(color)
    return colors

print(list_of_hexa_colors(3))


"""
Q2: Write list_of_rgb_colors to return the requested number of RGB colors.
"""
def list_of_rgb_colors(number=1):
    if type(number) is not int or number < 0:
        raise ValueError('Enter a non-negative integer for the number of colors.')

    colors = []
    for index in range(number):
        colors.append(rgb_color_gen())
    return colors

print(list_of_rgb_colors(3))


"""
Q3: Write generate_colors to generate any number of hexa or RGB colors.
"""
def generate_colors(color_type, number):
    color_type = color_type.strip().lower()
    if color_type == 'hexa':
        return list_of_hexa_colors(number)
    elif color_type == 'rgb':
        return list_of_rgb_colors(number)
    raise ValueError('Color type must be hexa or rgb.')

print(generate_colors('hexa', 3))
print(generate_colors('hexa', 1))
print(generate_colors('rgb', 3))
print(generate_colors('rgb', 1))


"""
Exercises: Level 3

Q1: Write shuffle_list to take a list and return a shuffled list.
"""
def shuffle_list(items):
    shuffled_items = items.copy()
    random.shuffle(shuffled_items)
    return shuffled_items

print(shuffle_list([1, 2, 3, 4, 5]))


"""
Q2: Return a list of seven unique random numbers in the range 0 to 9.
"""
def seven_random_numbers():
    return random.sample(range(10), 7)

print(seven_random_numbers())
