import random
from IPprefloprange import ip_range
from OOPprefloprange import oop_range
from vs_three_bet import vs_three_bet
from Basics import sort, hand_to_notation


def choose_action(freq_tuple):
    call_p, raise_p, fold_p = freq_tuple
    r = random.random()  # random float between 0 and 1

    if r < call_p:
        return "comp_call"
    elif r < call_p + raise_p:
        return "comp_raise"
    else:
        return "comp_fold"


def get_ai_decision(hand, board, street, position, action_history, three_bet_state=False):
    if street == "preflop":
        return decide_preflop(hand, position, three_bet_state)

    if street == "flop":
        return decide_flop(hand, board, position, action_history)

    if street == "turn":
        return decide_turn(hand, board, position, action_history)

    if street == "river":
        return decide_river(hand, board, position, action_history)

    raise ValueError("Invalid street")

def decide_preflop(hand, position, three_bet_state=False):
    h = hand_to_notation(sort(hand))

    if position == "IP":
        if three_bet_state == True:
            range_data = vs_three_bet.get(h)
            print(range_data)
        else:
            range_data = ip_range.get(h)
            print(range_data)
    elif position == "OOP":
        range_data = oop_range.get(h)
        print(range_data)
    else:
        raise ValueError("Invalid position")


    freq = (
        range_data.get("call", 0),
        range_data.get("raise", 0),
        range_data.get("fold", 0)
    )
    print(freq)
    return choose_action(freq)

#TEMP
def decide_flop(hand, board, position, action_history):
    # TODO plug in heuristics later
    return "comp_call"

def decide_turn(hand, board, position, action_history):
    return "comp_call"

def decide_river(hand, board, position, action_history):
    return "comp_call"