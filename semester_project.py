'''
Joshua Kindall
CS3080 Python
Semester Project
This program has several games using random chance that can be played in the terminal, including Street Craps, Blackjack, and Wheel of Fortune.
You can bet various amounts on these games, and even cheat in money. At the end, you will receive a report about how the games went and how much money you made.
'''

import random
from collections import deque

#52 Cards for the Blackjack game, could be repurposed for other card games
class Card:

    def __init__(self, number, suit_index):
        self.number = number
        self.name = self.find_name(number)
        self.suit = self.find_suit(suit_index)

    #returns a string that corresponds to the suit index
    def find_suit(self,suit_index):
        match suit_index:
            case 0:
                return " of Spades"
            case 1:
                return " of Diamonds"
            case 2:
                return " of Clubs"
            case 3:
                return " of Hearts"

    def find_name(self,number):
        match number:
            case 1:
                self.number = 11
                return "Ace"
            case 11:
                self.number = 10
                return "Jack"
            case 12:
                self.number = 10
                return "Queen"
            case 13:
                self.number = 10
                return "King"

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return str(self.name) + self.suit


# Plinko class

class Plinko:
    minimum_bet = 5
    maximum_bet = 100
    cups = [24, 6, 2.8, 1.2, 0.5, 0.2,
                 0.2, 0.5, 1.2, 2.8, 6, 24]

    def play(bet):
        global cash

        if(cash >= bet and bet >= Plinko.minimum_bet and bet <= Plinko.maximum_bet):
            print("Betting $" + str(bet)  + " on Plinko!")
            if (cash == bet):
                print("Going all in!")
            cash -= bet
            px = 5.5
            py = 11

            print("")
            print("Plinko ball is falling!")
            while(py > 0):
                # Increase px by 0.5 or -0.5
                px += random.randint(0,1) - 0.5
                py -= 1
                
            
            print("Plinko ball has landed!")
            plinko_multiplier = Plinko.cups[int(px)]
            if (plinko_multiplier > 1):
                print("You won " + str(plinko_multiplier) + "x your bet! Congrats!")
            else:
                print("You got " + str(plinko_multiplier) + "x your bet back. You lose...")

            cash += bet * plinko_multiplier
            
            print("You now have $" + str(cash))
            print("")

            return True
        else:
            print("Invalid bet: $" + str(bet))
            print("")
            return False


        
class StreetCraps:
    minimum_bet = 35
    maximum_bet = 750

    def roll():
        score = 0
        score1 = random.randint(1,6)
        print("You rolled a " + str(score1)) 
        score2 = random.randint(1,6)
        print("You rolled a " + str(score2))
        score = score1 + score2
        return score

    def play(bet):
        global cash
        winning_numbers = [7,11]
        losing_numbers = [2,3,12]


        if (cash >= bet and bet >= StreetCraps.minimum_bet and bet <= StreetCraps.maximum_bet):
            print("Betting $" + str(bet)  + " on Stret Craps!")

            if (cash == bet):
                print("Going all in!")
            # Bet player's bet
            cash -= bet
            num_rolls = 0

            while(True):
                print("Winning Numbers: " + str(winning_numbers))
                print("Losing Numbers: " + str(losing_numbers))
    
                # Get score and print both die rolls
                score = StreetCraps.roll()
                num_rolls += 1
    
                if (score in winning_numbers):
                    print("Your score is " + str(score))
                    print("You won 2x, earning $" + str(bet * 2) + "!")

                    cash += (bet * 2)

                    print("You now have $" + str(cash))
                    print("")

                    return True
    
                elif(score in losing_numbers):
                    print("Your score is " + str(score))
                    print("You lost! Better luck next time!")
                    print("You now have $" + str(cash))
                    print("")
                    return True

                elif(num_rolls == 1):

                    # On the first neutral roll, update the winning/losing numbers
                    winning_numbers = [score]
                    losing_numbers = [7]
                    print("The winning and losing numbers have updated!")

                elif(num_rolls > 4):

                    # To prevent extremely long games, refund the player after 4 neutral rolls
                    print("You have rolled too many times!")
                    print("You will now be refunded.")

                    cash += bet

                    print("$" + str(bet) + " refunded.")
                    print("You still have $" + str(cash))
                    print("")
                    return True

            

        else:
            print("Invalid bet: $" + str(bet))
            print("")
            return False

class Wheel:
    minimum_bet = 20
    maximum_bet = 250

    def __init__(self):
        self.spaces = [-1, -1, 0, 0.1, 0.1,
                        0.1, 0.1, 0.1, 0.25, 0.25,
                        0.25, 0.25, 0.5, 0.5, 0.5,
                          2, 2, 3, 3, 5]

    def find_average_score(self):
        sum = 0
        sum += sum(x for x in self.spaces if x >= 0)
        avg = sum/len(self.spaces)
        print("The average spin yielded by the Wheel of Fortune gives a " + str(avg) + "x multiplier!")

    def spin(self, bet):
        global cash

        if (cash >= bet and bet >= Wheel.minimum_bet and bet <= Wheel.maximum_bet):
            print("Betting $" + str(bet) + " on Wheel of Fortune!")
            if (cash == bet):
                print("Going all in!")
            # Bet player's bet
            cash -= bet
            # Simulate initial spin
            result = self.spaces[random.randint(0,19)]
            while (result == -1):
                # Spin Again!
                print("Spin Again!")
                result = self.spaces[random.randint(0,19)]
                    
            cash += bet*result
            print("You spun " + str(result) + "x, earning $" + str(bet*result) + "!")
            if (result > 1):
                print("Congratulations, you won!")
            else:
                print("You lost...")
            print("You now have $" + str(cash))
            print("")
            return True
        
        else:
            print("Invalid bet: $" + str(bet))
            print("")
            return False
        
        
class Blackjack:
    minimum_bet = 50
    maximum_bet = 1000

    @staticmethod
    def rules():
        # Explains rules of Blackjack
        print("Blackjack is a card game using a standard deck of 52 cards.\n"
              "Your goal is to get a higher score than the dealer, but either of you can lose by going over 21 points.\n\n"
              "Point Scores:\n"
              "Ace: 1 or 11 Points, depending on which is better.\n"
              "2-10: Points as listed\n"
              "Jack, Queen, King: 10 Points\n\n"
              "When it is your turn, the dealer will show you their first card. If you do not have 21 points or more, you can do the following:\n"
              "Hit: The dealer will give you another card, and it will be your turn again.\n"
              "Stand: You will receive no more cards and the dealer will reveal their cards.\n"
              )

    def deal_card(deck):
        card = deck.pop()
        print("Dealing " + str(card))
        deck.appendleft(card)
        return card        
    
    def calculate_score(cards):
        score = sum(card.number for card in cards)
        aces = sum(1 for card in cards if card.name == "Ace")

        while(score > 21 and aces > 0):
            aces -= 1
            score -= 10

        return score

    # This function allows the player to input a bet, and play a game of Blackjack.
    def play(deck, bet):
        # Initialize game variables
        global cash
        dealer_cards = []
        player_cards = []
        bj_multiplier = 1

        if (cash >= bet and bet >= Blackjack.minimum_bet and bet <= Blackjack.maximum_bet):
            print("Betting $" + str(bet) + " on Blackjack!")
            if (cash == bet):
                print("Going all in!")
            cash -= bet
            # Shuffle the deck of cards
            print("Shuffling the deck!")
            random.shuffle(deck)

            # Deal one card to the Player and Dealer
            player_cards.append(Blackjack.deal_card(deck))
            dealer_cards.append(Blackjack.deal_card(deck))
            player_cards.append(Blackjack.deal_card(deck))
            is_turn_over = False

            # Main loop for Blackjack game
            while(not is_turn_over):
                # Display prompts/get input
                print("Player's cards: " + str(player_cards))
                print("Dealer's cards: " + str(dealer_cards))
                p_score = Blackjack.calculate_score(player_cards)
                print("Current score: " + str(p_score))
                print("Hit or Stand?")
                choice = str(input().lower())

                # Choice game logic
                if (choice == "hit"):

                    # Deal the player another card
                    player_cards.append(Blackjack.deal_card(deck))
                    p_score = Blackjack.calculate_score(player_cards)

                    # Check if the player has too many points or has a Blackjack
                    if(p_score < 21):
                        print("")
                    elif(p_score == 21):
                        print("=|=|=|=|=|= BLACKJACK! =|=|=|=|=|=")
                        print("You scored 21 points!")

                        bj_multiplier = 2
                        is_turn_over = True
                    else:
                        # Dealer has won by default
                        print("You lost! Your score went over 21 points...")
                        print("Your cards: " + str(player_cards))
                        print("Your score: " + str(p_score))
                        print("You now have $" + str(cash))
                        print("")
                        return True
                elif (choice == "stand"):
                    p_score = Blackjack.calculate_score(player_cards)
                    if (p_score == 21):

                        print("=|=|=|=|=|= INSTANT BLACKJACK! =|=|=|=|=|=")
                        print("You scored 21 points!")

                    print("Turn over, Your score: " + str(p_score))
                    is_turn_over = True
                else:
                    print("")
                    print("Please input \"hit\" or \"stand\".")
                    print("")

            # Broken out of while() loop, Player has 21 or less points
            print("")
            print("Dealer's Turn!")
            print("")
            dealer_cards.append(Blackjack.deal_card(deck))

            d_score = Blackjack.calculate_score(dealer_cards)
            print("Dealer's score: " + str(d_score))
            print("")
            while (d_score < 17 and d_score < p_score):
                print("Dealer is hitting...")
                dealer_cards.append(Blackjack.deal_card(deck))
                d_score = Blackjack.calculate_score(dealer_cards)
                print("Dealer's score: " + str(d_score))
                print("")
                if (d_score > 21):
                    # Player wins by default
                    print("Dealer has exceeded 21 points! You win!")
                    print("You won $" + str(bet * bj_multiplier))
                    cash += bet * bj_multiplier * 2
                    print("You now have $" + str(cash))
                    
                    return True
            
            if (p_score > d_score):
                # Player wins by points
                print("You have more points than the dealer! You win!")
                print("You won $" + str(bet + bj_multiplier))
                print("Your cards: " + str(player_cards))
                print("Dealer's cards: " + str(dealer_cards))
                print(str(p_score) + ":" + str(d_score))
                cash += bet * bj_multiplier * 2
                print("You now have $" + str(cash))
                

            elif (p_score < d_score):
                # Dealer wins by points
                print("You have less points than the dealer. You lose...")
                print("Your cards: " + str(player_cards))
                print("Dealer's cards: " + str(dealer_cards))
                print(str(p_score) + ":" + str(d_score))
                print("You now have $" + str(cash))
                return True

            else:
                # Tie
                print("It's a tie! You will now be refunded.")
                print("Your cards: " + str(player_cards))
                print("Dealer's cards: " + str(dealer_cards))
                print(str(p_score) + ":" + str(d_score))
                cash += bet
                "You still have $" + str(cash)
                
            
        else:
            print("Invalid bet: $" + str(bet))
            return False

# This is the "main menu" function that runs and allows the player to choose games and bets.
def game_loop(bj_deck):
    global cash
    initial_cash = cash
    times_cheated = 0
    games_played = 0

    # Print initial prompt
    print("Hello, player! Welcome to Joshua's Digital Casino!")
    print("Disclaimer: No actions in this game are meant to, nor should be used to gamble real money.\n")
    while (True):
        # Game selection
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("What game would you like to play?")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

        print("1 for Blackjack")
        print("2 for Wheel of Fortune")
        print("3 for Plinko")
        print("4 for Street Craps")
        print("5 for Money Cheats")
        print("6 to Quit Game")
        print("")
        game = int(input())
        match game:
            case 1:

                # Blackjack: Play or View Rules
                print("To play Blackjack, you must bet between $" + str(Blackjack.minimum_bet) + " and $" + str(Blackjack.maximum_bet))
                print("How much will you bet on Blackjack? You may also type \"rules\" to see the rules of Blackjack.")
                bet = input()
                print("")
                if (str(bet) != "rules"):

                    # Ensures the bet is an integer and attempts to play Blackjack
                    bet = int(bet)
                    if (Blackjack.play(bj_deck, bet)):
                        games_played += 1
                else:
                    # Shows the rules of Blackjack and returns to Game Selection
                    Blackjack.rules()
            
            case 2:
                # Wheel of Fortune
                print("To play Wheel of Fortune, you must bet between $" + str(Wheel.minimum_bet) + " and $" + str(Wheel.maximum_bet))
                print("How much will you bet on Wheel of Fortune? ")
                bet = int(input())
                print("")
                if (wheel_of_fortune.spin(bet)):
                    games_played += 1

            case 3:
               # Plinko
               print("To play Plinko, you must bet between $" + str(Plinko.minimum_bet) + " and $" + str(Plinko.maximum_bet))
               print("How much will you bet on Plinko? ")
               bet = int(input())
               print("")
               if (Plinko.play(bet)):
                   games_played += 1


            case 4:
                # Street Craps
                print("To play Street Craps, you must bet between $" + str(StreetCraps.minimum_bet) + " and $" + str(StreetCraps.maximum_bet))
                print("How much will you bet on Street Craps? ")
                bet = int(input())
                print("")
                if (StreetCraps.play(bet)):
                    games_played += 1


            case 5:
                print("Would you like to:")
                print("A: Add $1,000")
                print("B: Add $100,000")
                print("C: Reset Funds")
                choice = input().upper()
                match choice:
                    case 'A':
                        cash += 1000
                        print("$1,000 added to funds.")
                        times_cheated += 1
                    case 'B':
                        cash += 100000
                        print("$100,000 added to funds.")
                        times_cheated += 1
                    case 'C':
                        cash = initial_cash
                        print("Cash set to " + str(initial_cash))
                        times_cheated += 1
                print("")

            case 6:
                print("Your final earnings is: $" + str(cash))
                print("You played " + str(games_played) + " games!")
                if (times_cheated > 0):
                    print("You cheated " + str(times_cheated) + " times!")
                else:
                    percent_profit = ((cash - initial_cash) / initial_cash) * 100
                    if (percent_profit > 100):
                        print(" === You're leaving with " + str(percent_profit) + "% more cash than you arrived with! Amazing haul! === ")
                    elif(percent_profit > 0):
                        print("You're leaving with " + str(percent_profit) + "% more cash than you arrived with! Nice work!")
                    else:
                        print("You're leaving with " + str(round(-1 * percent_profit, 2)) + "% less cash than you arrived with. Better luck next time!")
                break

            case _:
                print("You have not selected a number 1-6. Please try again.")
                print("")


# ---SETUP--- 
print("")
# Gives the player $1,000
cash = 1000

# Makes and shuffles 52 Cards for the Blackjack game
bj_deck = deque([])

for i in range(1,14):
    for j in range(4):
        bj_deck.append(Card(i,j))

random.shuffle(bj_deck)

# Creates Wheel instance for Wheel of Fortune game
wheel_of_fortune = Wheel()

# Start test instances

# Runs the casino!
game_loop(bj_deck)