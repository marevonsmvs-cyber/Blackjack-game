"""
Module containing game data for Blackjack.
Includes card information and configuration.
"""

# Suit information with symbols and ANSI colors
suits_info = {
    "hearts": {"symbol": "♥", "color": "\033[91m"},    # Red
    "diamonds": {"symbol": "♦", "color": "\033[91m"},  # Red
    "clubs": {"symbol": "♣", "color": "\033[0m"},      # Black
    "spades": {"symbol": "♠", "color": "\033[0m"}      # Black
}

suits = ["hearts", "clubs", "diamonds", "spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
