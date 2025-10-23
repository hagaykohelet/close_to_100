import random
def  roll_two_d6() -> tuple[int, int]:
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    return dice1,dice2



def is_bust(score: int) -> bool:
    sum = roll_two_d6()
