"""
Module containing the core game logic for Blackjack.
Includes functions for dealing cards, playing turns, and determining winners.
"""

from utils import create_deck, calculate_hand, display_hand, display_lives


def start_game():
    """
    Initializes and returns the game state dictionary.
    """
    game_state = {
        "score": 0,
        "lives": 3,
        "dealer_lives": 3,
        "game_over": False,
        "wins": 0,
        "losses": 0,
        "draws": 0,
        "rounds_played": 0
    }
    return game_state


def deal_initial_cards(deck, player_hand, dealer_hand):
    """
    Deals 2 cards to the player and 2 to the dealer.
    """
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())


def play_player_turn(deck, player_hand, player_name):
    """
    Allows the player to hit or stand.
    Returns (score, is_busted).
    """
    while True:
        score = calculate_hand(player_hand)
        print(f"\n{player_name}'s hand: {display_hand(player_hand)}")
        print(f"{player_name}'s score: {score}")

        if score > 21:
            print(f"\n💥 {player_name} busted! Score: {score}")
            return score, True

        choice = get_player_choice_from_utils(player_name)
        if choice == "stand":
            return score, False
        else:
            player_hand.append(deck.pop())


def play_dealer_turn(deck, dealer_hand, difficulty="medium"):
    """
    Dealer draws cards until reaching the threshold.
    Returns the final dealer score.
    """
    # Threshold based on difficulty
    thresholds = {
        "easy": 15,
        "medium": 16,
        "hard": 17
    }
    threshold = thresholds.get(difficulty, 17)

    print(f"\nDealer's turn (threshold: {threshold})...")

    while calculate_hand(dealer_hand) < threshold:
        dealer_hand.append(deck.pop())
        print(f"Dealer draws: {display_hand(dealer_hand)}")

    dealer_score = calculate_hand(dealer_hand)
    print(f"Dealer's final hand: {display_hand(dealer_hand)}")
    print(f"Dealer's score: {dealer_score}")

    if dealer_score > 21:
        print("💥 Dealer busted!")

    return dealer_score


def determine_winner(player_score, dealer_score, player_name):
    """
    Determines the winner of the round.
    Returns 'player', 'dealer', or 'draw'.
    """
    if player_score > 21:
        return "dealer"
    if dealer_score > 21:
        return "player"
    if player_score > dealer_score:
        return "player"
    elif dealer_score > player_score:
        return "dealer"
    else:
        return "draw"


def display_game_over(player_name, game_state):
    """
    Displays the final game over message.
    """
    print(f"\n{'=' * 50}")
    print(f"       GAME OVER")
    print(f"{'=' * 50}")
    if game_state["lives"] <= 0:
        print(f"💀💀💀 {player_name} ran out of lives! 💀💀💀")
    elif game_state["dealer_lives"] <= 0:
        print(f"🏆🏆🏆 {player_name} eliminated the dealer! YOU WIN! 🏆🏆🏆")


def display_statistics(player_name, game_state):
    """
    Displays final game statistics.
    """
    print(f"\n{'=' * 50}")
    print(f"       FINAL STATISTICS")
    print(f"{'=' * 50}")
    print(f"Player: {player_name}")
    print(f"Rounds played: {game_state['rounds_played']}")
    print(f"Wins: {game_state['wins']}")
    print(f"Losses: {game_state['losses']}")
    print(f"Draws: {game_state['draws']}")
    print(f"{'=' * 50}")


def play_round(game_state, player_name, difficulty="medium"):
    """
    Executes a full round of the game.
    """
    deck = create_deck()
    player_hand = []
    dealer_hand = []

    print(f"\n{'=' * 40}")
    print(f"       ROUND {game_state['rounds_played'] + 1}")
    print(f"{'=' * 40}")

    deal_initial_cards(deck, player_hand, dealer_hand)

    print(f"\n{player_name}'s hand: {display_hand(player_hand)}")
    print(f"Dealer shows: {dealer_hand[0]['color']}{dealer_hand[0]['name']}\033[0m + ?")

    player_score, player_busted = play_player_turn(deck, player_hand, player_name)

    if player_busted:
        game_state["losses"] += 1
        game_state["lives"] -= 1
        display_lives(game_state["lives"], game_state["dealer_lives"], player_name)

        print(f"\n{player_name}'s Score: {player_score} | Dealer's Score: N/A (Player Busted)")

        if game_state["lives"] <= 0:
            print(f"\n💀💀💀 {player_name} ran out of lives! Game Over! 💀💀💀")
            game_state["game_over"] = True
            return game_state, player_score, "N/A"

        winner = determine_winner(player_score, 0, player_name)
        game_state["rounds_played"] += 1
        return game_state, player_score, "N/A"

    # If the player didn't bust, dealer plays
    dealer_score = play_dealer_turn(deck, dealer_hand, difficulty)

    winner = determine_winner(player_score, dealer_score, player_name)

    if winner == "player":
        game_state["dealer_lives"] -= 1
        game_state["wins"] += 1
    elif winner == "dealer":
        game_state["lives"] -= 1
        game_state["losses"] += 1
    else:
        game_state["draws"] += 1

    display_lives(game_state["lives"], game_state["dealer_lives"], player_name)

    if game_state["lives"] <= 0:
        print(f"\n💀💀💀 {player_name} ran out of lives! Game Over! 💀💀💀")
        game_state["game_over"] = True
    elif game_state["dealer_lives"] <= 0:
        print(f"\n🏆🏆🏆 {player_name} eliminated the dealer! You WIN the game! 🏆🏆🏆")
        game_state["game_over"] = True

    game_state["rounds_played"] += 1

    return game_state, player_score, dealer_score


# Need to import get_player_choice inside this module since it's used by play_player_turn
def get_player_choice_from_utils(player_name):
    """Wrapper to get player choice with validation."""
    while True:
        try:
            choice = input(f"\n{player_name}, do you want another card? (hit/stand): ").strip().lower()
            if choice in ["hit", "stand"]:
                return choice
            else:
                print("Invalid entry. Please choose 'hit' or 'stand'.")
        except EOFError:
            print("\nInput error. Exiting game.")
            return "stand"
