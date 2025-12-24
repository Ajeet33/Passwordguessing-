import random

easy_words = ["apple","train", "money", "india"]
mediuem_words = ["python", "bottle", "monkey", "plannet", "Laptop"]
hard_words = ["elephent", "ajexstar", "umbrella","Computer"]

print("welcome to the password gussing game: ")
print("Choose difficulty lever easy medium or hard ")

level = input("Enter difficulty: ").lower()
if level == "easy":
  secret = random.choice(easy_words)
  print(secret)
elif level == mediuem_words:
  secret = random.choice(mediuem_words)
elif level == hard_words:
  secret = random.choice(hard_words)
else:
  print("Invalid choice. defaulting to easy easy level")
  secret = random.choice(easy_words)

attempts = 0
print("\n Geuss the secret password ")
while True:
  guess = input("Enter your guess: ").lower()
  attempts += 1

  if guess == secret:
    print(f"Congratulations! You  guessed it in {attempts} attempts.")
    break
  hint = ""
  

  for i in range(len(secret)):
    if i < len(guess) and guess[i] == secret[i]:
      hint += guess[i]
    else:
      hint += "_"

  print("Hint: ", hint)      
print("Game over")