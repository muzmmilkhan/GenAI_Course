from typing import TypedDict


class Person(TypedDict):

    name: str
    age: int

new_person: Person = {'name':'Muzammil', 'age': 33}

print(new_person)
print(type(new_person))