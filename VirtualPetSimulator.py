import random

def create_pet():
    name = input("Enter your pet's name (or press Enter for 'Buddy'): ").strip()
    if not name:
        name = "Buddy"
    return {"name": name, "hunger": 50, "happiness": 50}

def feed_pet(pet):
    pet["hunger"] = max(0, pet["hunger"] - 20)
    pet["happiness"] = max(0, pet["happiness"] - 5)
    print(f"You fed {pet['name']}! 🍖 Hunger down, happiness slightly down.")

def play_with_pet(pet):
    pet["happiness"] = min(100, pet["happiness"] + 20)
    pet["hunger"] = min(100, pet["hunger"] + 5)
    print(f"You played with {pet['name']}! 🎮 Happiness up, hunger slightly up.")

def show_status(pet):
    print(f"\nStatus of {pet['name']}:")
    print(f"Hunger: {pet['hunger']} / 100")
    print(f"Happiness: {pet['happiness']} / 100")

    if pet["hunger"] > 80:
        print(f"{pet['name']} is very hungry and feeling sad... 😟")
        pet["happiness"] = max(0, pet["happiness"] - 10)

def time_passes(pet):
    pet["hunger"] = min(100, pet["hunger"] + 5)
    pet["happiness"] = max(0, pet["happiness"] - 3)

def is_game_over(pet):
    if pet["hunger"] >= 100:
        print(f"Game Over! {pet['name']} got too hungry and left... 💔")
        return True
    if pet["happiness"] <= 0:
        print(f"Game Over! {pet['name']} became too sad and ran away... 💔")
        return True
    return False

def menu():
    print("\n===== Virtual Pet Simulator =====")
    print("1) Feed pet")
    print("2) Play with pet")
    print("3) Show pet status")
    print("4) Quit")

def main():
    pet = create_pet()
    print(f"Welcome! You're now taking care of {pet['name']} 🐶")

    while True:
        if is_game_over(pet):
            break

        menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            feed_pet(pet)
        elif choice == "2":
            play_with_pet(pet)
        elif choice == "3":
            show_status(pet)
        elif choice == "4":
            print(f"Goodbye! {pet['name']} will miss you! 👋")
            break
        else:
            print("Invalid choice, please enter 1-4.")

        time_passes(pet)

if __name__ == "__main__":
    main()
