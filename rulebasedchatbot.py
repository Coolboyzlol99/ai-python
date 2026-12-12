import re, random
from colorama import Fore, init
init(autoreset=True)

destinations = {
    "beaches": ["Maldives", "Bali", "Bora Bora"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["New York", "Paris", "Tokyo"],
}

jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why did the math book look sad? Because it had too many problems.",
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "You"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBoat: Beaches, Mountains or Cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBoat: I recommend visiting {suggestion}.")
        print(Fore.CYAN + "TravelBot: Do you like it?")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + "TravelBot: Great! I hope you have a wonderful trip!")

        elif answer == "no":
            print(Fore.RED + "TravelBot: I'm sorry to hear that. Maybe you can explore other options.")
            recommend()

        else:
            print(Fore.RED + "TravelBot: I didn't understand your response. Please answer with 'yes' or 'no'.")
            recommend()

def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TravelBot: For a trip to {location} for {days} days, here are some packing tips:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers/adapters.")
    print(Fore.GREEN + "- Check the weather forecast.")

def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing')")
    print(Fore.GREEN + "- Tell a joke (say 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")

def chat():
    print(Fore.CYAN + "TravelBot: Hello! I'm TravelBot. How can I assist you today?")
    name = input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"TravelBot: Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + "You: ")
        normalized_input = normalize_input(user_input)

        if normalized_input in ["exit", "bye"]:
            print(Fore.CYAN + f"TravelBot: Goodbye, {name}! Safe travels!")
            break

        elif "recommendation" in normalized_input:
            recommend()

        elif "packing" in normalized_input:
            packing_tips()

        elif "joke" in normalized_input:
            tell_joke()

        else:
            print(Fore.RED + "TravelBot: I'm sorry, I didn't understand that. Please try again.")
            show_help()

if __name__ == "__main__":
    chat()