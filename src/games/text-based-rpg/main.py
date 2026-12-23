player_name: str = input("Enter your name: ")
player_health: int = 0
player_age: str = input("How old are you?: ")
player_damage: int = 0
question: bool = False
while not question:
    question_1: str = input("Do you wanna get stronger?").lower()
    if question_1 == "yes":
        for i in range(10):
            player_health += 10
            print("Health increased: ", player_health)
        question = True
    if question_1 == "no":
        print("Alright then...")
    else:
        print("Please say 'yes' or 'no'.")

