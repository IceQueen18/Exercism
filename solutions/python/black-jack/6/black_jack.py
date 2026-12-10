"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    
    if card == 'J' or card == 'Q' or card == 'K':
        return 10
    if card == 'A':
        return 1
    for i in range(2,11):
        if card == str(i):
            return i

    pass           

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """
    if value_of_card(card_one) > value_of_card(card_two):
        return card_one
    elif value_of_card(card_two) > value_of_card(card_one):
        return card_two
    elif value_of_card(card_one) == value_of_card(card_two):
        return card_one, card_two
    pass

print(higher_card('K','3'))

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """

    
    if card_one == 'J' or card_one == 'Q' or card_one == 'K':
        card_two = 10
    if card_two == 'J' or card_two == 'Q' or card_two == 'K':
        card_two = 10        
    if card_one == 'A':
        card_one = 11
    if card_two == 'A':
        card_two = 11
    numerical = ['2','3','4','5','6','7','8','9','10']
    for i in numerical:
        if card_one == i:
            card_one = int(i)
        if card_two == i:
            card_two = int(i)
    total = card_one + card_two
    if total > 11:
        return 1
    elif total < 12:
        return 11

    pass

print(value_of_ace('3', '2'))
def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """
    
    if card_one == 'J' or card_two == 'J' or card_one == 'Q' or card_two == 'Q' or card_one == 'K' or card_two == 'K':
        card_one, card_two = 10
    if card_one == 'A':
        card_one = 11
    if card_two == 'A':
        card_two = 11
    for i in range(2,11):
        if card_one == str(i):
            card_one = i
        if card_two == str(i):
            card_two = i
    total = card_one + card_two
    print(total)
    if total == 21:
        return True
    else:
        return False
   

    pass
# print(is_blackjack('A', '10'))

def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """
    if value_of_card(card_one) == value_of_card(card_two):
        return True
    return False
    pass
# print(can_split_pairs('Q', 'K'))

def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    total = value_of_card(card_one) + value_of_card(card_two)
    if total == 9 or total == 10 or total == 11:
        return True
    return False
    pass
print(can_double_down('10', '2'))
