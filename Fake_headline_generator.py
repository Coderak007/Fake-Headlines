# 1 - Import the random module
import random

# 2 - create subjects
subjects = [
    "MS Dhoni",
    "Narendra Modi",
    "Donald Trump",
    "ACP pradyuman",
    "Four Kids",
    "Nine elephants",
    "Bar Dancer",
    "Halku re",
    "Salman bhai"

]

actions = [
    "laughs",
    "dancing"
    "declared lockdown",
    "drinking",
    "stealing",
    "celebrates",
    "dance with jeffry epstein",
    "dancing in bar",
    "abusing bad words"
]

places_or_things = [
    "Parliament",
    "at river ganga",
    "bar",
    "club",
    "in the streets of delhi",
    "in mumbai locals",
    "during world cup",
    "At Red Fort",
    "at paranthe waali gali"

]

# 3 - start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\n DO you another headline ? (yes/no) : ").strip().lower()
    if user_input == "no":
        break

# Print a goodbye message
print("\nThanks for visiting here . Take care of yourself")
