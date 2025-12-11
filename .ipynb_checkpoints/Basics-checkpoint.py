

def hand_to_notation(hand):
    """
    Converts a hand like [('K', '♥'), ('10', '♥')] to 'KTs'
    or [('A', '♠'), ('K', '♦')] to 'AKo'
    or [('7', '♣'), ('7', '♦')] to '77'
    """
    RANK_ORDER = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
    "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
    }
    # Extract ranks and suits
    r1, s1 = hand[0]
    r2, s2 = hand[1]

    # Sort by rank strength (so 'AK' not 'KA')
    rank_order = {'2': 2, '3': 3, '4': 4, '5': 5,
                  '6': 6, '7': 7, '8': 8, '9': 9,
                  '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}

    if rank_order[r1] < rank_order[r2]:
        r1, r2, s1, s2 = r2, r1, s2, s1

    # Pair case
    if r1 == r2:
        return f"{r1}{r2}"

    # Suited or offsuit
    suited = s1 == s2
    suffix = "s" if suited else "o"

    # Return formatted shorthand
    # Replace '10' with 'T' for standard poker notation
    r1 = 'T' if r1 == '10' else r1
    r2 = 'T' if r2 == '10' else r2
    return f"{r1}{r2}{suffix}"

def sort(cards):
    RANK_ORDER = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
    "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
    }
    return sorted(cards, key=lambda c: RANK_ORDER[c[0]], reverse=True)

def New_deck():
    suits = {"s": "♠", "c": "♣", "h": "♥", "d": "♦"}
    ranks = ["A","K","Q","J","10","9","8","7","6","5","4","3","2"]
    return [(r, suits[s]) for s in suits for r in ranks]

def new_list(community_cards, cards):

    all_cards = []

    for i in range(len(community_cards)):
            all_cards.append(community_cards[i])
    for i in range(len(cards)):
            all_cards.append(cards[i])
    
    
    return all_cards

def Deal_hand(deck):
    return [deck.pop(), deck.pop()]

def deal_flop(deck):
    return [deck.pop(),deck.pop(),deck.pop()]

def deal_turn(deck):
    return [deck.pop()]

def deal_river(deck):
    return [deck.pop()]

def close_action(self):

    return


