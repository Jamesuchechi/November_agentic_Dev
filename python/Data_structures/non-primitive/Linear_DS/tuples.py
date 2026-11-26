fruits = ("banana", "mango", "Orange")

edibles = list(fruits)
edibles[1] = "Cherry"
edibles.append("kiwi")
fruits = tuple(edibles)

print(fruits)



