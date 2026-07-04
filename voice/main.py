from brain.core import Brain

brain = Brain()

while True:
    user_input = input("You > ")
    response = brain.think(user_input)
    print(response)