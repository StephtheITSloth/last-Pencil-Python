import random

def num_pencil():
    while True:
    
        try:
            num_pencils = int(input("How many pencils would you like to use:\n"))
            if num_pencils <= 0:
                raise Exception
        except ValueError:
            print("The number of pencils should be numeric")
        except Exception:
            print("The number of pencils should be positive")
        else:
            return num_pencils



def first_to_play():
    while True:   
        try:
            turn = input("Who will be the first (John, Jack):\n")
            if turn == "John" or turn == "Jack":
                return turn
            else:
                raise Exception
        except Exception:
            print("Choose between 'John' and 'Jack'")






#def bot_losing(total_pencil, turn, current_pencil):
    current_pencil = random.randint(1,3)
    total_pencil -= current_pencil
    print("here, 39")
    print(current_pencil)
    return total_pencil


#def bot_winning(total_pencil, turn, current_pencil):
    if total_pencil % 4 == 0: 
        current_pencil = 3
        total_pencil -= current_pencil
    elif total_pencil % 4 == -1:
        current_pencil = 2
        total_pencil -= current_pencil
    elif total_pencil % 2 == 0:
        current_pencil = 1
        total_pencil -= current_pencil
        print("here, 53")
    print(current_pencil)
    return total_pencil




#def early_bot_winning(total_pencil, turn, current_pencil):
    if total_pencil == 4:
        current_pencil = 3
        total_pencil -= current_pencil
    elif total_pencil == 3:
        current_pencil = 2
        total_pencil -= current_pencil
    elif total_pencil == 2:
        current_pencil = 1
        total_pencil -= current_pencil
    print('here, 71')
    print(current_pencil)
    return total_pencil



    

def bot_move(num_pencils):
    # This is the single, consistent bot strategy for Nim
    print("Jack's turn:")
    if num_pencils % 4 == 1:
        # Losing position: take a random number of pencils
        pencils_to_take = random.randint(1, min(3, num_pencils))
    else:
        # Winning position: take enough to leave a multiple of 4
        pencils_to_take = (num_pencils - 1) % 4
        if pencils_to_take == 0:
            # If the remainder is 0, the bot can choose any valid move
            # (1, 2, or 3) to leave a non-multiple of 4.
            # We must ensure it's not 0 and not more than num_pencils.
            pencils_to_take = min(3, num_pencils)
            if pencils_to_take == 0:
                # Should only happen if num_pencils was 0, but added for safety
                pencils_to_take = 1
    
    print(pencils_to_take)
    return pencils_to_take

def player_turn(player, num_pencils):
    # bot turn
    if player == "Jack":
        pencils_to_take = bot_move(num_pencils)
        return num_pencils - pencils_to_take
    # John turn
    elif player == "John":
        print(f"{player}'s turn!")
        while True:
            try:
                pencil_removed = input()
                if pencil_removed not in ["1", "2", "3"]:
                    raise ValueError
                elif int(pencil_removed) > num_pencils:
                    raise Exception
            except ValueError:
                print("Possible values: '1', '2' or '3'")
            except Exception:
                print("Too many pencils were taken")
            else:                  
                if num_pencils == 0:
                    return num_pencils
                else:
                    num_pencils -= int(pencil_removed)
                    return num_pencils



    
def main():
    pencils = num_pencil()
    turn = first_to_play()
    
    while pencils > 0:
        print("|" * pencils)
        pencils = player_turn(turn, pencils)
        if pencils <= 0:
            turn = "Jack" if turn == "John" else "John"
            print(f'{turn} won!')
            break
            
        # switch player
        if pencils > 0:
            if turn == "John":
                turn = "Jack"
            else:
                turn = "John"

main()
