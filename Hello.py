print("Hello! I am AI Bot. What's your name? : ")

name = input()

print(f"Nice to meet you, {name}!")

print("How are you feeling today? : ")

mood = input().lower()

if mood == "good":
    print("Im glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that. I hope your day gets better!")
else:
    print("I see. Sometimes its hard to put our feeling into words.")

print(f"It was nice talking to you, {name}! Have a great day!")