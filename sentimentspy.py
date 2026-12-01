import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}Welcome to Sentiment Spy!{Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()

if not user_name:
    user_name = "The Mental"

conversation_history = []

print(f"\n{Fore.CYAN}Hello, Agent {user_name}! I'm here to analyze your sentiments. Let's get started!{Style.RESET_ALL}\n")
print(f"Type a Sentence and I will analyze your sentences with TextBlob and show you the sentiment. ")
print(f"Type {Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}history{Fore.CYAN}, "
    f"or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}Please enter a valid sentence.{Style.RESET_ALL}")
        continue
    if user_input.lower() == "exit":
        print(f"{Fore.BLUE}Goodbye, Agent {user_name}! Stay positive!{Style.RESET_ALL}")
        break

    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"{Fore.CYAN}Conversation history has been reset.{Style.RESET_ALL}")
        continue

    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history available.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}Conversation History:{Style.RESET_ALL}")
            for idx, (text, polarity, sentiment_type) in enumerate (conversation_history, start=1):

                if sentiment_type == "Positive":
                    color = Fore.GREEN
                    emoji = "😊"

                elif sentiment_type == "Negative":
                    color = Fore.RED
                    emoji = "😞"

                else:
                    color = Fore.YELLOW
                    emoji = "😭"

                print(f"{idx}. {color}{emoji} {text} " f"Polarity: {polarity:.2f}, {sentiment_type}{Style.RESET_ALL}")

        continue

    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
        emoji = "😊"

    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
        emoji = "😞"

    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
        emoji = "😭"

    conversation_history.append((user_input, polarity, sentiment_type))

    print(f"{color}{emoji} {sentiment_type} Sentiment Detected! " f"Polarity: {polarity:.2f}")