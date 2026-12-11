import art
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def deal_card():
    """Return a random card from the unlimited deck."""
    return random.choice(cards)


def calculate_score(hand):
    """Calculate the score of a hand; return 0 for a natural Blackjack."""
    if sum(hand) == 21 and len(hand) == 2:
        return 0

    while 11 in hand and sum(hand) > 21:
        hand.remove(11)
        hand.append(1)

    return sum(hand)


def compare_cards_give_result(user_score, computer_score):
    """Compare final scores and return the outcome message."""
    if user_score == computer_score:
        return "Draw!"
    elif computer_score == 0:
        return "Opponent got Blackjack. You lose!"
    elif user_score == 0:
        return "You got Blackjack. You win!"
    elif user_score > 21:
        return "You went over 21. You lose!"
    elif computer_score > 21:
        return "Opponent went over 21. You win!"
    elif user_score > computer_score:
        return "You win!"
    else:
        return "You lose!"


def play_game():
    """Run a single round of Blackjack."""
    print(art.logo)
    user_cards = [deal_card(), deal_card()]
    computer_cards = [deal_card(), deal_card()]

    is_game_over = False
    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"    Your cards: {user_cards}, current score: {user_score}")
        print(f"    Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            get_another_card = input("Type 'y' to get another card, type 'n' to pass: ").strip().lower()
            if get_another_card == "y":
                user_cards.append(deal_card())
            elif get_another_card == "n":
                is_game_over = True
            else:
                print("Invalid input. Please type 'y' or 'n'.")

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"    Your Final Hand: {user_cards}, final score: {user_score}")
    print(f"    Computer's Final Hand: {computer_cards}, final score: {computer_score}")
    print(compare_cards_give_result(user_score, computer_score))


if __name__ == "__main__":
    while True:
        want_to_play_game = input("Do you want to play a game of Blackjack? (y/n): ").strip().lower()
        if want_to_play_game == "y":
            print("\n" * 20)
            play_game()
        elif want_to_play_game == "n":
            break
        else:
            print("Invalid input. Please type 'y' or 'n'.")
