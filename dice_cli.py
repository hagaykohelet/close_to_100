import random
def  roll_two_d6() -> tuple[int, int]:
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    return dice1,dice2



def is_bust(score: int) -> bool:
    return score > 100

def is_exact_100(score:int) -> bool:
    return score == 100

def closer_to_target(a: int, b: int, target: int = 100) -> int |None:
    if a == b:
        return
    elif(target - a) > (target - b):
        return b
    elif(target - b) > (target - a):
        return a

    return


def tie_breaker(roller) -> int:
    pass


def turn_decision(input_fn) -> str:
    while not input_fn:
        choice = input("Enter 'r' for round 'p' for pass")
        if choice:
            break
    return choice



