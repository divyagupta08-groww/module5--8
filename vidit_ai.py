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
    print("really I feel bad")
elif mood == "3":
    angry = input("why are you angry")
    print("i undertand you")
else:
    print("wrong input write a number")
calculator = input("so what's on your mind \n"
"maybe a calculator maths solves \n"
"yes or no:")
if calculator == "yes":
    try:
        number = int(input("choose a number:"))
        number2 = int(input("choose a another number:"))
    except ValueError:
        print("invalid input")
    opr = input("choose the operater")
    if opr=="+":
        print(number+number2)
    if opr=="-":
        print(number-number2)
    if opr=="/":
        print(number/number2)
    if opr=="*":
        print(number*number2)
else:
    print()

print(" I think you can learn about south american countries or ask me about sports and which is better")
sporty = input("type A for south america countries\n" \
"or B for sports\n"
"C to exit:")
if sporty == "A":
    print("• Countries: Argentina, Bolivia, Brazil, Chile, Colombia, Ecuador, Guyana, Paraguay, Peru, Suriname, Uruguay, and Venezuela plus territories such as French Guiana and the Falkland Islands.\n"
    "• Geography: Bordered by the Pacific Ocean to the west, the Atlantic Ocean to the north and east, and the Drake Passage to the south; home to the Andes Mountains and the Amazon River basin.\n",
    "• Languages: Spanish is the most widely spoken language, alongside Portuguese in Brazil, English in Guyana, Dutch in Suriname, and indigenous languages such as Quechua and Guaraní.\n")
elif sporty == "B":
    print("There is no single objective best sport in the world, though football (soccer) is widely considered the most popular globally with roughly 3.5 to 5 billion fans across over 200 countries. Which sport ranks best depends on how you measure it—such as global fan following, participation, or personal taste")
else:
    print("bye")
    exit()
print("do want to hear a riddle")
yes_NO = input("yes or no:")
if yes_NO == "yes":
    riddle = input("where does tommorow come before yesterday:")
    if riddle == "dictionary":
        print("well done")
        exit()
        print("bye")
    else:
        print("that is wrong")
        exit()
        print("bye")
else:
    print("bye")
    exit()
    