from collections import Counter
from Basics import sort
from collections import defaultdict

RANK_ORDER = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
    "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
}


HAND_RANK_ORDER = {
    "high_card":       1,
    "pair":            2,
    "two_pair":        3,
    "trips":           4,
    "straight":        5,
    "flush":           6,
    "full_house":      7,
    "quads":           8,
    "straight_flush":  9
}



def sort_counter(rank_list):
    c = Counter(rank_list)
    sorted_items = sorted(
        c.items(),
        key=lambda x: (x[1], RANK_ORDER[x[0]]),
        reverse=True
    )
    return sorted_items

def is_flush(cards):
    """""Determine the flush suit and rankings of flush:"""""
    
    suits = [s for (_, s) in cards]
    f_count = Counter(suits)

    flush_suit = None
    for s, cnt in f_count.items():
        if cnt >= 5:
            flush_suit = s
            break

    if flush_suit is None:
        return None, None 

    

    suited_ranks = [r for (r, s) in cards if s == flush_suit]

    suited_ranks.sort(key=lambda r: RANK_ORDER[r], reverse=True)

    best5 = suited_ranks[:5]

    suit_vals = [RANK_ORDER[r] for r in best5]

    return flush_suit, suit_vals


def is_pair_type(group):
    """""Determine if the cards are paired, two pair, fullhouses"""""
    hand = "high_card"
    ranks = [RANK_ORDER[rank] for (rank,suit) in group]
    cards = [c for (c,_) in group ]
    p_count = Counter(cards)
    most_common_card, p_how_many = p_count.most_common(1)[0]

    #print(sort_counter(cards))
    if p_how_many == 2:
        sec_common, s_how_many = p_count.most_common(2)[1]

        if s_how_many == 2:
            top_pair  = RANK_ORDER[most_common_card]
            low_pair  = RANK_ORDER[sec_common]
            kicker = None
            for r, s in group:
                if r != most_common_card and r != sec_common:   # exclude both pair ranks
                    rv = RANK_ORDER[r]
                    if kicker is None or rv > kicker:
                        kicker = rv
            ranks = [top_pair, low_pair, kicker]  
            return "two_pair", ranks
            
        else:
            kicker = []
            for r, s in group:
                if r != most_common_card:
                    kicker.append(RANK_ORDER[r])
            kicker = kicker[:3]
            ranks = (most_common_card, kicker)
            return "pair", ranks
        
    elif p_how_many == 3:  

        sec_common, s_how_many = p_count.most_common(2)[1]
        
        if s_how_many <= 1:
            
            kicker = []
            for r, s in group:
                if r != most_common_card:
                    kicker.append(RANK_ORDER[r])
            kicker = kicker[:2]
            ranks = (most_common_card, kicker)
            
            return "trips", ranks
            
        elif s_how_many == 3:

            if RANK_ORDER[sec_common] > RANK_ORDER[most_common_card]:
                ranked = [sec_common, most_common_card]
                ranks = (ranked[0], ranked[1])
                return "full_house", ranks                    #Returns the main and secondary fullhouse values

            else: 
                ranked = [most_common_card, sec_common]
                ranks = (ranked[0], ranked[1])
                return "full_house", ranks
        
        else: 
        
            ranked = [most_common_card, sec_common]
            ranks = (ranked[0], ranked[1])
            return "full_house", ranks                    #Returns the main and secondary fullhouse values
        
    elif p_how_many == 4:
        print("Quads of", most_common_card)

        kicker = None
        for r, s in group:
            if r != most_common_card:
                rv = RANK_ORDER[r]
                if kicker is None or rv > kicker:
                    kicker = rv
        ranks = (most_common_card, kicker)
        return "quads", ranks
    else:
        return hand, ranks


def find_best_straight(rank_values):
    """""Determine the best straight rank"""""
    uniq = sorted(set(rank_values))
    if len(uniq) < 5:
        return None

    best_high = None
    run_len = 1

    for i in range(1, len(uniq)):
        if uniq[i] == uniq[i-1] + 1:
            run_len += 1
        else:
            run_len = 1

        if run_len >= 5:
            best_high = uniq[i]

    if best_high is not None:
        # high down to low (5 cards)
        return [best_high - i for i in range(0, 5)]

    # wheel: A-2-3-4-5
    if 14 in uniq and {2, 3, 4, 5}.issubset(uniq):
        return [5, 4, 3, 2, 14]

    return None


def is_straight(cards):
    """""Determine if theres a straight"""""
    # straight flush
    by_suit = defaultdict(list)   # suit: list of rank values
    for r, s in cards:
        by_suit[s].append(RANK_ORDER[r])

    best_sf = None
    for suit, vals in by_suit.items():
        if len(vals) < 5:
            continue
        seq = find_best_straight(vals)
        if seq is not None:
            if best_sf is None or seq[0] > best_sf[0]:
                best_sf = seq

    if best_sf is not None:
        return "straight_flush", best_sf[0]

    # reg straight
    all_ranks = [RANK_ORDER[r] for (r, s) in cards]
    straight_seq = find_best_straight(all_ranks)
    if straight_seq is not None:
        return "straight", straight_seq[0]

    # no straight
    high_cards = sorted(set(all_ranks), reverse=True)[:5]
    return "high_card", high_cards



def eval_7cards(cards):
    
    hand1 = "high_card"
    
    ranks = [RANK_ORDER[rank] for (rank,suit) in cards]
    #Flush Determination
    suit, suit_ranks = is_flush(cards)
    
    if suit is not None:
        hand1 = ("flush")

    elif suit is None:
        pass

    #Pairs, Trips, Fullhouses Quads
    hand2, pair_ranks = is_pair_type(cards)

    #Straights
    hand3, str_ranks = is_straight(cards)

    val1 = HAND_RANK_ORDER[hand1]
    val2 = HAND_RANK_ORDER[hand2]
    val3 = HAND_RANK_ORDER[hand3]

    winner_val, winner_hand = max(
        (val1, hand1),
        (val2, hand2),
        (val3, hand3),
        key=lambda x: x[0]
    )
    
    hand = winner_hand


    if hand == "high_card":
        return hand, ranks
    elif hand == "pair":
        return hand, pair_ranks
    elif hand == "two_pair":
        return hand, pair_ranks
    elif hand == "trips":
        return hand, pair_ranks
    elif hand == "straight":
        return hand, str_ranks
    elif hand == "flush":
        return hand, suit_ranks
    elif hand == "full_house":
        return hand, pair_ranks
    elif hand == "quads":
        return hand, pair_ranks
    elif hand == "straight_flush":
        return hand, str_ranks
    else:
        print("Serious Problem you need to look into")
        return hand, ranks



def FinalHands(hand_1, hand_2, community):
    """""Used to determine the winning hand at showdown"""""

    One = sort(community.copy() + hand_1)
    Two = sort(community.copy() + hand_2)

    hand1, ranks1 = eval_7cards(One)
    hand2, ranks2 = eval_7cards(Two)
    
    val1 = HAND_RANK_ORDER[hand1]
    val2 = HAND_RANK_ORDER[hand2]

    if val1 > val2:
        print(hand1, ranks1)
        return 1, (hand1, ranks1), (hand2, ranks2)     # hand1 wins
        
    elif val2 > val1:
        print(hand2, ranks2)
        return 2, (hand1, ranks1), (hand2, ranks2)     # hand2 wins
        
    else:
        if ranks1 > ranks2:
            print(hand1, ranks1)
            return 1, (hand1, ranks1), (hand2, ranks2)    #hand1 wins
            
        elif ranks2 > ranks1:
            print(hand2, ranks2)
            return  2, (hand1, ranks1), (hand2, ranks2)   #hand2 wins
            
        elif ranks1 == ranks2:
            print(hand1, ranks1)
            return 0, (hand1, ranks1), (hand2, ranks2)
