import random

def number_ninja():
    print("⚔️ Welcome to Number Ninja ⚔️")
    print("A secret number between 1 and 100 has been chosen.")
    print("You have 10 moves to find it using your ninja abilities!\n")
    
    secret = random.randint(1, 100)
    moves = 10
    
    while moves > 0:
        print(f"\nMoves left: {moves}")
        print("Choose your ability:")
        print("1. 🥷 Slice  - Guess the number directly")
        print("2. 🔮 Scan   - Reveal if the number is higher or lower than your guess")
        print("3. 🎯 Strike - Reveal if the number is divisible by your guess")
        
        choice = input("Enter ability (1/2/3): ")
        
        if choice == "1":  # Slice
            guess = int(input("Enter your guess: "))
            if guess == secret:
                print("🎉 You struck true! The number was:", secret)
                return
            else:
                print("❌ Wrong slice! The number still stands.")
        
        elif choice == "2":  # Scan
            guess = int(input("Scan with number: "))
            if guess < secret:
                print("📈 The secret number is HIGHER than", guess)
            elif guess > secret:
                print("📉 The secret number is LOWER than", guess)
            else:
                print("🎉 Perfect scan! You found the number:", secret)
                return
        
        elif choice == "3":  # Strike
            guess = int(input("Strike with number: "))
            if secret % guess == 0:
                print(f"⚡ The secret number IS divisible by {guess}.")
            else:
                print(f"❌ Not divisible by {guess}.")
        
        else:
            print("Invalid move. Try again.")
            continue
        
        moves -= 1
    
    print("\n💀 Out of moves! The secret number was:", secret)


if __name__ == "__main__":
    import os
if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")  # clear screen
    number_ninja()
    input("\nPress Enter to exit...")

