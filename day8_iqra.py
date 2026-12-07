"""
Name : Iqra Nazir
Roll : 5905

Topic of Exercise : Dictionaries
Day : 8
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/08_Day_Dictionaries/08_dictionaries.md

"""


"""
Q1: Create an empty dictionary called dog.
"""
dog = {}
print(dog)


"""
Q2: Add name, color, breed, legs, age to the dog dictionary.
"""
dog['name'] = 'Buddy'
dog['color'] = 'Brown'
dog['breed'] = 'Labrador'
dog['legs'] = 4
dog['age'] = 3
print(dog)


"""
Q3: Create a student dictionary and add first_name, last_name, gender,
age, marital status, skills, country, city and address as keys.
"""
student = {
    'first_name': 'Iqra',
    'last_name': 'Nazir',
    'gender': 'Female',
    'age': 20,
    'marital_status': 'Single',
    'skills': ['Python', 'HTML'],
    'country': 'Pakistan',
    'city': 'Lahore',
    'address': {
        'street': 'Street 5',
        'house': 'House 10'
    }
}
print(student)


"""
Q4: Get the length of the student dictionary.
"""
print(len(student))


"""
Q5: Get the value of skills and check the data type, it should be a list.
"""
skills = student['skills']
print(skills)
print(type(skills))


"""
Q6: Modify the skills values by adding one or two skills.
"""
student['skills'].append('CSS')
student['skills'].append('JavaScript')
print(student['skills'])


"""
Q7: Get the dictionary keys as a list.
"""
keys = list(student.keys())
print(keys)


"""
Q8: Get the dictionary values as a list.
"""
values = list(student.values())
print(values)


"""
Q9: Change the dictionary to a list of tuples using items() method.
"""
items = list(student.items())
print(items)


"""
Q10: Delete one of the items in the dictionary.
"""
del student['marital_status']
print(student)


"""
Q11: Delete one of the dictionaries.
"""
del dog
