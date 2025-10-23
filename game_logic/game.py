from utils import deck
# # V
def create_player(name:str = "AI") -> dict:
    player = {"name":name, "hand":[]}
    return player

def init_game()->dict:
    player_name = input("Welcome, what is your name?")
    game_dict = {"dect": deck.shuffle(deck.create_deck()),
                 "player_1": create_player(player_name),
                 "player_2": create_player()
                 }
    return game_dict

print(init_game())

# def play_round(p1:dict,p2:dict):
#     pass