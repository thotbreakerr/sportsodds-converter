def decimalOddsToAmerican(user_input):
    decimal_odds = float(user_input)
    if decimal_odds >= 2.0:
        a_odds = (decimal_odds - 1) * 100   # Dogs
    else:
        a_odds = -100 / (decimal_odds - 1)  # Favorites

    return a_odds


def americanOddsToProbability(user_input):
    american_odds = float(user_input)
    if american_odds >= 100:
        implied_probability = (100 / (american_odds + 100)) * 100       # Positive odds(Underdog)
        print(f'{implied_probability:.3f}')
    else:
        implied_probability = (abs(american_odds) / 
            (abs(american_odds) + 100)) * 100   # Negative odds(Favorites)
        print(f"{implied_probability:.3f}")

    return implied_probability

def decimalOddsToProbability(user_input):
    american_odds = decimalOddsToAmerican(user_input)
    return americanOddsToProbability(str(american_odds))

def devig():
    underdog_decimal = input("Underdog odds(decimal): ")
    underdog_american = decimalOddsToAmerican(underdog_decimal)
    underdog_implied = americanOddsToProbability(str(underdog_american))

    favorite_decimal = input("Favorite odds(decimal): ")
    favorite_american = decimalOddsToAmerican(favorite_decimal)
    favorite_implied = americanOddsToProbability(str(favorite_american))

    implied_summation = underdog_implied + favorite_implied

    novig_favorite = favorite_implied / implied_summation
    novig_favorite *= 100
    novig_underdog = underdog_implied / implied_summation
    novig_underdog *= 100

    print("Favorite no vig percentage: " + f"{novig_favorite:.2f}" + "%")
    print("Underdog no vig percentage: " + f"{novig_underdog:.2f}" + "%")