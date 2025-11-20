# print(help(list))
# print(dir(list))



import pyjokes
import random

jokes = pyjokes.get_jokes()

two_random_jokes = random.sample(jokes, 2)

for i, j in enumerate(two_random_jokes, 1):
    print(f"{i}", j)
    print()