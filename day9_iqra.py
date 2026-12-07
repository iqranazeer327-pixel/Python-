"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : Conditionals
Day : 9
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/09_Day_Conditionals/09_conditionals.md

"""


"""
Exercises: Level 1

Q1: Get the user's age. If the user is 18 or older, print that they
are old enough to learn to drive. Otherwise, print the remaining years.
"""
age = int(input('Enter your age: '))

if age < 0:
    print('Please enter a valid age.')
elif age >= 18:
    print('You are old enough to learn to drive.')
else:
    remaining_years = 18 - age
    if remaining_years == 1:
        print('You need 1 more year to learn to drive.')
    else:
        print(f'You need {remaining_years} more years to learn to drive.')


"""
Q2: Compare my_age and your_age. Print who is older, use year for
a difference of one year, and print a message if both ages are equal.
"""
my_age = 20
your_age = int(input('Enter your age: '))

if your_age < 0:
    print('Please enter a valid age.')
elif your_age > my_age:
    difference = your_age - my_age
    if difference == 1:
        print('You are 1 year older than me.')
    else:
        print(f'You are {difference} years older than me.')
elif your_age < my_age:
    difference = my_age - your_age
    if difference == 1:
        print('I am 1 year older than you.')
    else:
        print(f'I am {difference} years older than you.')
else:
    print('We are the same age.')


"""
Q3: Get two numbers from the user and compare them.
"""
a = float(input('Enter number one: '))
b = float(input('Enter number two: '))

if a > b:
    print(f'{a:g} is greater than {b:g}')
elif a < b:
    print(f'{a:g} is smaller than {b:g}')
else:
    print(f'{a:g} is equal to {b:g}')


"""
Exercises: Level 2

Q1: Give a grade according to the student's score:
90-100: A, 80-89: B, 70-79: C, 60-69: D, 0-59: F.
"""
score = int(input('Enter your score: '))

if score < 0 or score > 100:
    print('Please enter a score between 0 and 100.')
elif score >= 90:
    print('A')
elif score >= 80:
    print('B')
elif score >= 70:
    print('C')
elif score >= 60:
    print('D')
else:
    print('F')


"""
Q2: Get a month from the user and print its season.
"""
month = input('Enter a month: ').strip().lower()

if month in ['september', 'october', 'november']:
    print('The season is Autumn.')
elif month in ['december', 'january', 'february']:
    print('The season is Winter.')
elif month in ['march', 'april', 'may']:
    print('The season is Spring.')
elif month in ['june', 'july', 'august']:
    print('The season is Summer.')
else:
    print('Please enter a valid month.')


"""
Q3: Add a fruit if it is not in the list and print the modified list.
If it already exists, print a message.
"""
fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = input('Enter a fruit: ').strip().lower()

if not fruit:
    print('Please enter a fruit name.')
elif fruit in fruits:
    print('That fruit already exist in the list')
else:
    fruits.append(fruit)
    print(fruits)


"""
Exercises: Level 3

Q1: Check the person's skills, print the middle skill, check for Python,
identify the developer title, and print the details if the person is
married and lives in Finland.
"""
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

if 'skills' in person:
    skills = person['skills']
    if skills:
        print(skills[len(skills) // 2])
    print('Python' in skills)

    if len(skills) == 2 and 'JavaScript' in skills and 'React' in skills:
        print('He is a front end developer')
    elif 'React' in skills and 'Node' in skills and 'MongoDB' in skills:
        print('He is a fullstack developer')
    elif 'Node' in skills and 'Python' in skills and 'MongoDB' in skills:
        print('He is a backend developer')
    else:
        print('unknown title')
else:
    print('unknown title')

if person['is_married'] and person['country'] == 'Finland':
    print(f"{person['first_name']} {person['last_name']} lives in Finland. He is married.")
