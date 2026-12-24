    #0 will be for snake, 1 for water and 2 for gun
    #               S W G
    # computer =    0 1 2
    # player =    0 D W L
    #             1 L D W
    #             2 W L D this is the frame rn


import random

def greet(func):
    def decoratedfunc():
        print("Welcome to our Snake Water Gun Game 🙏🙌")
        func()
        print("Hope You Enjoyed The Game.. We'll be looking back for you to come and enjoy again 😊")
    return decoratedfunc()

@greet
def play():
    player_choice = ""

    while not player_choice in (0,1,2):
        player_choice = input("What would you like to choose?: ").strip().lower()
        player_choice = 0 if player_choice=="snake" else (1 if player_choice=="water" else 2 if player_choice=="gun" else "")

    computer_choice = random.choice((0,1,2))

    #in player's pov
    d="draw"
    w="win"
    l="lose"
    result_matrix = [[d,w,l],
                    [l,d,w],
                    [w,l,d]]

    def result_check():
        result = result_matrix[player_choice][computer_choice]
        return result

    final_result = {d:"The Game Was Draw! 🤐",w:"You Won The Game! 🎉🎉",l:"Computer Won The Game 🥲"}.get(result_check(),"Result Had An Error.... We Are Sorry For That....")
    
    computer_choice_remake = {0:"Snake",1:"Water",2:"Gun"}.get(computer_choice)
    player_choice_remake = {0:"Snake",1:"Water",2:"Gun"}.get(player_choice)
    print(f"Computer Chose {computer_choice_remake} and You Chose {player_choice_remake} and as a result\n{final_result}")



