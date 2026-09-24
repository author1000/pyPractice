import random


def play():
    cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

    def calculateTotal(hand):
        total = sum(hand)

        while total > 21 and 11 in hand:
            hand.remove(11)
            hand.append(1)
            total = sum(hand)

        return total

    player = []
    dealer = []

    player.append(random.choice(cards))
    player.append(random.choice(cards))
    calculateTotal(player)

    dealer.append(random.choice(cards))
    dealer.append(random.choice(cards))
    calculateTotal(dealer)

    print("Your cards:", player, "Total:", sum(player))
    print("Dealer's cards:", dealer, "Total:", sum(dealer))

    while True:
        choice = input("Hit or stand? ").lower()

        if choice == "hit":
            player.append(random.choice(cards))
            calculateTotal(player)

            print("Your cards:", player, "Total:", sum(player))

            if calculateTotal(player) > 21:
                break

        elif choice == "stand":
            break

    while calculateTotal(dealer) < 17 and calculateTotal(player) <= 21:
        dealer.append(random.choice(cards))
        calculateTotal(dealer)

        print("Dealer's cards:", dealer, "Total:", sum(dealer))

    playerTotal = calculateTotal(player)
    dealerTotal = calculateTotal(dealer)

    if dealerTotal > 21:
        print("Dealer busted on", {dealerTotal}, "you win!")

    elif playerTotal > 21:
        print("You busted on", {playerTotal}, "you lose!")

    elif playerTotal > dealerTotal:
        print("You won on", {playerTotal}, "against dealer's", {dealerTotal})

    elif playerTotal < dealerTotal:
        print("You lost on", {playerTotal}, "against dealer's", {dealerTotal})

    else:
        print("It's a draw!", {playerTotal}, "against", {dealerTotal})
