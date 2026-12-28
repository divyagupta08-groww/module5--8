#name the file as main.py , uncomment the imports and basic functions, complete  the code by writing remainig functions 
import re, random
from colorama import Fore, init 
# # Initialize colorama (autoreset ensures each print resets after use)
init(autoreset=True)

# # Destination & joke data
destinations = {
"beaches": ["Bali", "Maldives", "Phuket"],
"mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
"cities": ["Tokyo", "Paris", "New York"]
}
jokes = [
"Why don't programmers like nature? Too many bugs!",
"Why did the computer go to the doctor? Because it had a virus!",
"Why do travelers always feel warm? Because of all their hot spots!"
]
weatheer = [
"sunny",
"rainy",
"cloudy",
"pleasent"
]
news = [
"world peace maintained",
"vatican city wants independence",
"brazil wins the olympics",
"india is cricket champions "]
time = [
"iran -2 hours ist",
"austraillia +6:30 hours ist",
"china 1 hour ahead of ist"]

# # Helper function to normalize user input (remove extra spaces, make lowercase)
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

#Provide travel recommendations (recursive if user rejects suggestions)
def reccomend():
    print(Fore.MAGENTA + (r"\s+bot: you want to travel beaches, mountains or cities "))
    preference = input(Fore.YELLOW + (r"\s+you:"))
    preference = normalize_input(preference)
    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(f"how about {suggestion}")
        print("bot:do you like it yes or no")
        answer = input().lower()
        if answer == "yes":
            print("bot:nice to hear😁")
        elif answer == "no":
            print("bot:ok let me suggest you again")
            reccomend()
        else:
            print("i will suggest again")
            reccomend()
    else:
        print("sorry i didnt receive any input from you")
        reccomend()
# Offer packing tips based on user’s destination and duration
def packing_tips():
    print("bot:where are you going")
    location = normalize_input(input())
    print("bot:how many days")
    days = input("")
    print("packing_tips")
    print("pack charger")
    print("pack clothes")
    print("check the weather")
    

# Tell a random joke
def joke():
    print(Fore.LIGHTMAGENTA_EX+ f"bot:{random.choice(jokes)}")
def weather():
    print(Fore.LIGHTRED_EX+ f"BOT:the weather is {random.choice(weatheer)}")
def newss():
    print(Fore.LIGHTRED_EX+ f"BOT:the news is {random.choice(news)}")
def times():
    print(Fore.LIGHTRED_EX+ f"BOT:{random.choice(time)}")
# Display help menu
def help():
    print(Fore.CYAN + f"\nwhat kind of support do you want")
    print(Fore.CYAN + "suggest travel spot,offer packing tips or tella joke or type end to exit")
# Main chat loop
def main():
    print("hello i am travel bot")
    name = input("your name:")
    print(f"nice to meet you {name}")
    help()
    while True:
        user_input = input(f"{name}:")
        user_input = normalize_input(user_input)
        if "suggest" in user_input:
            reccomend()
        elif "packing tips" in user_input:
            packing_tips()
        elif "joke" in user_input:
            joke()
        elif "news" in user_input:
            newss()
        elif "wheather" in user_input:
            weather()
        elif "time" in user_input:
            times()        
        elif "help" in user_input:
            help()
        elif "end" in user_input:
            print("bot:safe travels goodbye")
            break
        else:
            print("bot:i couldnt understand")
#Run the chatbot
if __name__ == "__main__":
    main()
