from dataclasses import dataclass


@dataclass 
class rename:
    name: str
    age: int


a = rename("bhanu", 23)
b = rename("shivani", 34)

print(a)
print(a.age)
print(b)
print(b.name)


@dataclass
class broken:
    name: str
    age: int
    place = name * age


r = broken("sha", 12)
print(r)