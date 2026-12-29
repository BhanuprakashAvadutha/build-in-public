user = {"name": "ravi", "city": "Hyderabad"}

def show_age(person: dict) -> None:
    print("age:",person.get("age", "unknown"))

show_age(user)
show_age({"name": "sita", "age": 25})
