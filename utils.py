"""
Module with utility functions for the Blackjack game.
Includes functions for displaying information and getting user input.
"""

import random


def create_deck():
    """
    Creates a full deck of 52 cards as a list.
    Each element is a dictionary with 'name', 'color_code', and 'value'.
    """
    from data import suits_info, suits, ranks
    
    deck = []
    for suit in suits:
        for rank in ranks:
            card = {
                "name": f"{rank} {suits_info[suit]['symbol']}",
                "color": suits_info[suit]["color"],
                "value": 10 if rank in ["J", "Q", "K"] else (11 if rank == "A" else int(rank))
            }
            deck.append(card)
    random.shuffle(deck)
    return deck


def calculate_hand(hand):
    """
    Calculates the total score of a hand.
    Aces count as 11, but if the total exceeds 21, they count as 1.
    """
    total = 0
    aces = 0
    
    for card in hand:
        if card["value"] == 11:
            aces += 1
        total += card["value"]
    
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    
    return total


def display_hand(hand):
    """Displays the cards in a hand with colors."""
    if not hand:
        return "Empty"
    cards_with_color = []
    for card in hand:
        cards_with_color.append(f"{card['color']}{card['name']}\033[0m")
    return ", ".join(cards_with_color)


def get_player_choice(player_name):
    """
    Prompts the player to choose between 'hit' or 'stand'.
    Includes input validation.
    """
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


def display_lives(lives, dealer_lives, player_name):
    """Displays the current lives of the player and the dealer with stars."""
    print(f"\n{'=' * 40}")
    print(f"{player_name}'s lives: {'⭐' * lives}")
    print(f"Dealer's lives: {'⭐' * dealer_lives}")
    print(f"{'=' * 40}")