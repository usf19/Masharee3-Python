want_play = ("Do you want to play?")

if want_play.lower() == "yes":
    quit()
else:
    print("Goodbye")

print("Let's go playing a game")

# what is name for my channel?
# who is the owner of tesla?
# who is the owner of space X?

answer = input("What is the name of the channel?")
if answer.lower() == "tesla":
    print("Correct")
else:
    print("Incorrect")
    quit()

print("-----------------------------")
answer = input("Who is the owner of tesla?")
if answer.lower() == "elon musk":
    print("Correct")
else:
    print("Incorrect")
    quit()

print("-----------------------------")
answer = input("Who is the owner of space X?")
if answer.lower() == "elon musk":
    print("Correct")
else:
    print("Incorrect")
    quit()

print("cangurolation, you win the game")
print("-----------------------------")