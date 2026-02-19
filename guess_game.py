import random
name= input("enter your name:")
print(f"🎮 welcome {name} to sinchana's Guess The Number Game!")
print("Choose difficulty level: easy / medium / hard")
level =  input("enter level:").lower()
if level == "easy":
    max_num=10
    max_attempts=5
elif level == "medium":
    max_num=50
    max_attempts=10
else:
    max_num = 100
    max_attempts = 12
    
    secret = random.randint(1,max_num)
    attempts = 0
print(f"\nI have chosen a number between 1 and{max_num}.")
print(f"You have{max_attempts}atempts.Good Luck🍀\n")
while attempts <max_attempts:
    guess = int(input("enter your guess:"))
    attempts+=1
    if guess == secret:
        print(f"\n🎉 Congratulations! You guessed it in {attempts}attempts!")
        break
    elif guess < secret:
        print("📉 too low!")
    else:
        print("📈 too high!")
else:
    print(f"\n❌ Game Over! The number was{secret}")
    print("\nThanks for playing Sinchana's Guess Game❤️")    


                  

