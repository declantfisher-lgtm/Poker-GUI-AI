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


    

def computer_action(hand, computer_position, preflop=False, three_bet=False, seed=""):
  #Returns tuple of (Call, Raise, Fold) where each is frequency of action
    if preflop == True:
        
        if computer_position == "OOP":
            
            sort(hand)
            h = hand_to_notation(hand)
            if h in oop_range:
                info = oop_range[h]
                call_prob  = info.get('call', 0)
                raise_prob = info.get('raise', 0)
                fold_prob  = info.get('fold', 0)
                freq = (call_prob, raise_prob, fold_prob)
                action = choose_action(freq)
    
                  
                
                return action
                
        elif computer_position == "IP":
            if three_bet == False:
                
                sort(hand)
                h = hand_to_notation(hand)
                if h in ip_range:
                    info = ip_range[h]
                    call_prob  = info.get('call', 0)
                    raise_prob = info.get('raise', 0)
                    fold_prob  = info.get('fold', 0)
                    freq = (call_prob, raise_prob, fold_prob)
                    print(freq)
                    action = choose_action(freq)
                    return action
                    
            if three_bet == True:
    
                sort(hand)
                h = hand_to_notation(hand)
                if h in vs_three_bet:
                    info = vs_three_bet[h]
                    call_prob  = info.get('call', 0)
                    raise_prob = info.get('raise', 0)
                    fold_prob  = info.get('fold', 0)
                    action = choose_action(freq)
                    return action
            else:
                print("Not Valid Computer Position")
        
    elif preflop == False:
        

        
        return 



def computer_take_action(gui, action, amount=25):
        
    if action =="comp_call":
        
        gui.update_pot(gui.pot + amount)
        print("Computer Calls")
        
    elif action =="comp_raise":
        
        gui.update_pot(gui.pot + amount)
        print("Computer Bets/Raises")
      


