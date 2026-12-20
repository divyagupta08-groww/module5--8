import colorama
from colorama import Fore,Style
from textblob import TextBlob
# Initialize colorama for colored output
colorama.init()
# Emoji for the start of the program
print(f"{Fore.RED}THE MISSON TO THE MOON{Style.RESET_ALL}")
name = input("enter you name:").strip() or "secret space explorer"
chat_history = []
while True:
    text = input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip() 
    if not text:
        print("enter some text")
        continue
    if text.lower()=="exit":
        print("ok goodbye")
        break
    elif text.lower()=="reset":
        chat_history.clear()
        print("history clear")
        pass
    elif text.lower()=="history":
        for item in chat_history :
            print(item)
        continue
    polarity = TextBlob(text).sentiment.polarity
    if polarity >0.25:
        sentiment,emoji,colour = "you are happy,good to hear", "😃" , Fore.LIGHTYELLOW_EX
    elif polarity <-0.25 :
        sentiment,emoji,colour = "you are sad,what happend", "☹️" , Fore.BLACK
    elif polarity <-0.50 :
        sentiment,emoji,colour = "you are angry,what is the matter", "😡" , Fore.MAGENTA
    else:
        sentiment,emoji,colour = "you are nuetral:", "😐", Fore.GREEN
    chat_history.append((text,polarity,sentiment))
    print(f"{colour} {emoji} {sentiment}|polarity:{polarity:.2f}{Style.RESET_ALL}")
    
