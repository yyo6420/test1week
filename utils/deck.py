import random
def create_card(rank:str,suite:str) -> dict:
    card_details = {"rank":rank,"suite":suite,"value":None}
    try:
        card_details["value"] = int(rank)
    except:
        if rank == "J":
            card_details["value"] = 11
        elif rank == "Q":
            card_details["value"] = 12
        elif rank == "K":
            card_details["value"] = 13
        elif rank == "A":
            card_details["value"] = 14
    return card_details


def compare_cards(p1_card:dict, p2_card:dict) -> str:
    if p1_card > p2_card:
        return "p1"
    if p1_card < p2_card:
        return "p2"
    else:
        return "WAR"

def create_deck() -> list[dict]:
    cards_deck=[]
    for card in range(2,15):
        if card <= 10:
            cards_deck.append (create_card(str(card),"H"))
            cards_deck.append (create_card(str(card),"C"))
            cards_deck.append (create_card(str(card),"D"))
            cards_deck.append (create_card(str(card),"S"))
        elif card == "J":
            cards_deck.append (create_card("J","H"))
            cards_deck.append (create_card("J","C"))
            cards_deck.append (create_card("J","D"))
            cards_deck.append (create_card("J","S"))
        elif card == "Q":
            cards_deck.append (create_card("Q","H"))
            cards_deck.append (create_card("Q","C"))
            cards_deck.append (create_card("Q","D"))
            cards_deck.append (create_card("Q","S"))
        elif card == "K":
            cards_deck.append (create_card("K","H"))
            cards_deck.append (create_card("K","C"))
            cards_deck.append (create_card("K","D"))
            cards_deck.append (create_card("K","S"))
        else:
            cards_deck.append (create_card("A","H"))
            cards_deck.append (create_card("A","C"))
            cards_deck.append (create_card("A","D"))
            cards_deck.append (create_card("A","S"))
    return cards_deck

def shuffle(deck:list[dict]) -> list[dict]:
    for card in range(1000):
        index_1 = random.randint(0,51)
        index_2 = random.randint(0,51)
        if index_1 == index_2:
            continue
        else:
            temporary = deck[index_1]
            deck[index_1] = deck[index_2]
            deck[index_2] = temporary
    return deck