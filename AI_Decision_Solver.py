import random
import subprocess
import re
from IPprefloprange import ip_range
from OOPprefloprange import oop_range
from vs_three_bet import vs_three_bet
from Basics import sort, hand_to_notation

solver = subprocess.Popen(
    [r"C:\PioSOLVER\PioSOLVER3-pro.exe"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1,
    cwd=r"C:\PioSOLVER",
)

def tens(cards):
    """
    Convert any rank '10' -> 'T' in a list of (rank, suit) tuples.
    """
    return [
        ("T" if rank == "10" else rank, suit)
        for rank, suit in cards
    ]

def convert_format(cards):
    """ Converts a list of cards [("A","s"),("K","s"),("Q","h")] -> "AsKsQh" """
    
    suit_map = {
        "s": "s", "h": "h", "d": "d", "c": "c",
        "♠": "s", "♥": "h", "♦": "d", "♣": "c"
        }
    suit_order = {"s": 4, "h": 3, "d": 2, "c": 1}
    norm = [(rank, suit_map[suit]) for rank, suit in cards]
    out = []
    i = 0
    while i < len(norm):
        r = norm[i][0]
        j = i + 1
        while j < len(norm) and norm[j][0] == r:
            j += 1
        group = norm[i:j]
        if len(group) > 1:
            group.sort(key=lambda c: suit_order[c[1]], reverse=True)
        out.extend(group)
        i = j
    return "".join(f"{rank}{suit}" for rank, suit in out)

def choose_action(weighted_actions: dict):
    """ weighted_actions = { action: probability } """

    total = sum(weighted_actions.values())
    if total <= 0:
        raise ValueError("Total probability must be positive")

    r = random.random()
    cumulative = 0.0

    for action, prob in weighted_actions.items():
        cumulative += prob / total
        if r < cumulative:
            return action

    # fallback (numerical safety)
    return "Error"
    
def choose_action_pf(freq_tuple):
    call_p, raise_p, fold_p = freq_tuple

    r = random.random()  # uniform in [0, 1)

    if r < call_p:
        return "c"
    elif r < call_p + raise_p:
        return "raise"
    else:
        return "f"

def decide_preflop(hand, position, three_bet_state):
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
    return choose_action_pf(freq)

#TEMP
def decide_flop(hand, board, position, action_history, three_bet_state):

    info = get_solver_actions(hand,board,action_history, three_bet_state)
    choice = choose_action(info)
    return choice
    

def decide_turn(hand, board, position, action_history, three_bet_state):

    info = get_solver_actions(hand,board,action_history,three_bet_state)
    choice = choose_action(info)
    return choice

def decide_river(hand, board, position, action_history, three_bet_state):

    info = get_solver_actions(hand,board,action_history,three_bet_state)
    choice = choose_action(info)
    return choice



def send_cmd(cmd):
    solver.stdin.write(cmd + "\n")
    solver.stdin.flush()
    lines = []
    while True:
        line = solver.stdout.readline()
        if not line or line.strip() == "END":
            break
        lines.append(line.strip())
    return "\n".join(lines)


def freqs(hand, data):

    strategy = {}
    for line in data.splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        key, vals = line.split(":", 1)
        key = key.strip()
        numbers = [round(float(x), 2) for x in re.findall(r"[-+]?\d*\.\d+|\d+", vals)]
        strategy[key] = numbers
    result = strategy.get(hand)
    
    return result

def child_act(show_children, history):

    lines = show_children.strip().splitlines()
    actions = []

    for i, line in enumerate(lines):
        line = line.strip()
        if line.startswith("child "):
            
            child = lines[i + 1].strip()
            if not child.startswith(history):
                continue

            suffix = child[len(history):].lstrip(":")

            if suffix.startswith("b"):
                actions.append(suffix[1:])

            else:
                actions.append(suffix)
    return actions

def act_freqs(hand, flop, show_children, data, history):
    
    actions = child_act(show_children, history)
    freq = freqs(hand, data)

    if not actions or not freq:
        return {"f": 1.0}
    
    return dict(zip(actions , freq))
    
    

def get_solver_actions(hand, flop, history, three_bet_state):
    """""Returns a tuple of the action and frequency of said action, eg: [("3",0.25),("c", 0.25),("f", 0.5)]"""""
    if three_bet_state == False:
        send_cmd(r"set_end_string END")
        send_cmd(rf"load_tree C:\PioSOLVER\saves\{flop}.cfr")
        show_children = send_cmd(rf"show_children {history}")
        data = send_cmd(rf"show_strategy_pp {history}")
        #print(show_children, data)
        results = act_freqs(hand,flop,show_children, data, history)
        
        return results

    elif three_bet_state == True:

        send_cmd(r"set_end_string END")
        send_cmd(rf"load_tree C:\PioSOLVER\saves\3bet{flop}.cfr")
        show_children = send_cmd(rf"show_children {history}")
        data = send_cmd(rf"show_strategy_pp {history}")
        #print(show_children, data)

        results = act_freqs(hand,flop,show_children, data, history)

        return results


def get_ai_decision(hand, board, street, position, action_history, three_bet_state):
    if board:
        board = board[:3]
    
    if street == "preflop":
        return decide_preflop(hand, position, three_bet_state)

    hand = convert_format(tens(hand))
    board = convert_format(tens(board))
    #print(hand, board)
    if street == "flop":
        return decide_flop(hand, board, position, action_history, three_bet_state)

    if street == "turn":
        return decide_turn(hand, board, position, action_history, three_bet_state)

    if street == "river":
        return decide_river(hand, board, position, action_history, three_bet_state)

    raise ValueError("Invalid street")
#Information about solver bets/raises
#Frequencies are from Highest Bet -> Fold,               eg: if freq are (0.9,0.01,0,04,0.05) -> (Bigbet, medbet, smallbet, check)
#Raises are 3x, but anything past 3bets are 2.333(7/3)x