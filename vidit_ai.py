print("hello what is your name,what's on your mind today")                  
name = input()
print(f"hello {name} it is nice to meet you")
mood = input("how are you feeling today \n"
"say 1 if you are happy\n"
"say 2 if you are sad  \n"
"say 3 if you are angry ")
if mood == "1":
    print("that's nice to hear")
elif mood == "2":
    sad = input("why are you sad")
elif mood == "3":
    sad = input("why are you angry")
else:
    print("wrong input write a number")
print("it was nice meeting you", name)
    