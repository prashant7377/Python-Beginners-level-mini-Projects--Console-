import random

#create Subject List

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Rohit Sharma",
    "MS Dhoni",
    "Prime minister Modi",
    "Cristiano Roaldo",
    "Messi",
    "Salman Khan",
    "A group of Dogs"
]

actions = [
    "dancing",
    "eating",
    "sleeping",
    "celebrates",
    "declares wars",
    "fighting",
    "climbing",
    "playing",
    "driving"
]

places_or_things = [
    "at Red Fort.",
    "in Mumbai local train.",
    "a plate of samosa.",
    "at Ganga ghat",
    "inside Parliment.",
    "at White House.",
    "in Kolhapur.",
    "at Rankala Lake.",
    "in Peth Vadgaon.",
    "in Pushire."
]

#Start Heading Generation

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BRAKING NEWS: {subject} {action} {places_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want to create another Headline? yes/no.").strip().lower()

    if user_input == "no":
        break

print("Thank You.")


