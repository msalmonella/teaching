stones = 20

for i in range(5):
    player = int(input("1, 2 veya 3 taş al: "))
    computer = 4 - player
    stones = stones - player - computer
    print("Ben", computer, "aldım. \nKalan:", stones)

print("Son taşı ben aldım, kazandım!")
