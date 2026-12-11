import random
print("welcome to the Rock,paper,scissors game:")
user=input("press enter to continue or type (Help) for the rules").capitalize()
if user=="Help":
	print('''                *******Rules*******
	   1)you choose and computer chooses 
	   2) Rock smashes scissors->Rock wins
	   3)scissors cut paper ->scissors win 
	   4)paper covers Rock ->paper win ''')
else:
	print()
game=input("enter your choice (rock , paper, scissors ):").lower()
rock="✊"
paper="🖐"
scissors="✌️"
if game=="rock":
	print ("your choose \n",rock)
elif game=="paper":
	print("your chosse\n",paper)
elif game=="scissors":
	print("your chooes \n",scissors)
else:
	print("invalid choice please run the program again and choose rock , paper , scissors")
list=["rock","scissors", "paper"]
computer=random.choice(list)
if computer=="rock":
    computer_1="✊"
elif computer=="scissors":
    computer_1="✌️"
else:
	computer_1="🖐"
print(f"the computer choose \n{computer_1}")
if computer=="rock" and game=="paper":
   print(" good your win")
elif computer=="rock" and game=="scissors":
     print("sorry your lost")
elif computer =="paper"and game =="rock":
     print("sorry you lost ")
elif computer=="paper" and game=="scissors":
     print("good your win")
elif computer =="scissors"and game =="rock":
	 print("good your win")
elif computer== "scissors" and game =="paper":
	 print("sorry your lost")
else:
	print("egule")
