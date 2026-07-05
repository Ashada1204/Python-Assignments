words = []
count = int(input("How many words do you want to enter? "))
for i in range(count):
    word = input(f"Enter word {i + 1}: ")
    words.append(word)

long_words = list(filter(lambda s: len(s) > 5, words))
print(f"Words longer than 5 characters: {long_words}")
