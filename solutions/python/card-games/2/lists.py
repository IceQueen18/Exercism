"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """
    """Another way of solving this is
    num = list(range(number, number + 3))
    What this is doing is that it takes the number which is (27 then, 27 + 3 = 30)
    then the range function range(starts from 27 then stops at 29) which will be 27, 28, 29.
    range(start, stop) includes the starting number but excludes the stopping number"""
    num = list((number,number+1, number+2))
    return num 
    pass
# print(get_rounds(27))

def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """
    combined_rounds = rounds_1 + rounds_2
    return combined_rounds
    pass
# print(concatenate_rounds([27, 28, 29], [35, 36]))

def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """
    if number in rounds:
        return True
    else:
        return False
    pass
# print(list_contains_round([27, 28, 29, 35, 36], 29))
def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """
    sum = 0
    for h in hand:
        sum += h
        average = sum / len(hand)
    return average
    pass
# print(card_average([5,6,7]))

def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """
    first_hand = hand[0]
    last_hand = hand[-1]
    
    average = (first_hand + last_hand) / 2
    median = (len(hand) + 1) /2
    if average == card_average(hand) or median == card_average(hand) :
        return True
    else:
        return False 
    pass

print(approx_average_is_average([2, 3, 4, 8, 8]))
def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """
    if len(hand) % 2 == 0:
        return False
    else:
        return True
    pass
print(average_even_is_average_odd([1,2,3]))

def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """
    if hand[-1] == 11:
        hand[-1] *= 2
    return hand
    pass
print(maybe_double_last([5,9,11]))