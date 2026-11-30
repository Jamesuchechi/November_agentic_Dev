person = {
    "name": "Anthony",
    "age": 46,
    "skin_color": "black",
    "course": "Agentic enginering",
    "score": 87
}

person["email"] = "anthony@example.com"
person["age"] = 56
person.pop("skin_color")

for key in person:
    print(key)

for value in person.values():
    print(value)