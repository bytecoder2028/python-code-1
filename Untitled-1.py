from random import choice


people = ["MOM", "DAD", "SISTER", "BROTHER", "noone"]

while True:
    person = choice(people)

    if person == "noone":
        input("Nobody wins this time. Better luck next time? Press Enter to try again or type 'exit' to quit.")
		if input == \n:
			print("Thanks for playing! See you next time!")
		elif input == 'exit':
			print("Quitting...")
			break
		else:
			print("Invalid input.\nPlease try again.")
    else:
		print(f"{person} IS THE WINNER!!!")


    print(f"YAY!! {person} IS THE WINNER!!!")
    break