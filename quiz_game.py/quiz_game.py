print("welcome to my computer quiz!")
playing = input("Do you want to play?  ")
if playing!= "yes":
    quit()
print("okay! let's play :)")
score = 0

answer = input("what does cpu stand for? ")
if answer == "central processing unit":
    print('correct!')
    score += 1
else:
    print("incorrect!")

answer = input("what does GPU stand for? ")
if answer == "graphics processing unit":
    print('correct!')
    score += 1
else:
    print("incorrect!")

answer = input("what does RAM stand for? ")
if answer == "random access memory":
    print('correct!')
    score += 1
else:
    print("incorrect!")

answer = input("what does ATM stand for? ")
if answer == "automated teller machine":
    print('correct!')
    score += 1
else:
    print("incorrect!")
print("you got "+ str(score) + "question correct!")
print("you got "+ str((score / 4 ) *100)  + "%.  ")

