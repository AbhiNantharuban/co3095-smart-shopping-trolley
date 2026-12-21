# payments.py
# CHK-02 - Card payment validation
# Written by Hemanth (hdpc1)


def validate_card(card_number, expiry, cvv, name, amount, current_month, current_year):
    # checks the card details before taking a payment
    # expiry is "MM/YY", current_month is 1-12, current_year is 2 digits e.g. 26
    # returns a dictionary with "valid" (True/False) and a "message"

    result = {"valid": False, "message": ""}

    # check 1 - card number has to be exactly 16 characters
    if card_number is None or len(card_number) != 16:
        result["message"] = "Card number must be 16 digits"
        return result

    # check 2 - card number can only have digits
    if not card_number.isdigit():
        result["message"] = "Card number must contain digits only"
        return result

    # check 3 - only visa (starts with 4) or mastercard (starts with 5)
    if card_number[0] != "4" and card_number[0] != "5":
        result["message"] = "Card type not supported"
        return result

    # check 4 - expiry must look like MM/YY
    if expiry is None or len(expiry) != 5 or expiry[2] != "/":
        result["message"] = "Expiry date must be in MM/YY format"
        return result

    month_text = expiry[0:2]
    year_text = expiry[3:5]
    if not month_text.isdigit() or not year_text.isdigit():
        result["message"] = "Expiry date must be in MM/YY format"
        return result

    month = int(month_text)
    year = int(year_text)
    if month < 1 or month > 12:
        result["message"] = "Expiry month must be between 01 and 12"
        return result

    # check 5 - card cant be expired (still ok in the same month)
    if year < current_year or (year == current_year and month < current_month):
        result["message"] = "Card has expired"
        return result

    # check 6 - cvv must be 3 digits
    if cvv is None or len(cvv) != 3 or not cvv.isdigit():
        result["message"] = "CVV must be 3 digits"
        return result

    # check 7 - name on card cant be empty
    if name is None or name.strip() == "":
        result["message"] = "Cardholder name is required"
        return result

    # check 8 - amount has to be more than 0
    if amount <= 0:
        result["message"] = "Payment amount must be greater than 0"
        return result

    result["valid"] = True
    result["message"] = "Card is valid"
    return result


# CHK-03 - Payment method selection
# Written by Hemanth (hdpc1)


def process_payment(method, amount, card=None, gift_code=None, gift_cards=None,
                    current_month=12, current_year=26):
    # lets the shopper pay by card, contactless or gift card
    # card is a dictionary: {"number", "expiry", "cvv", "name"}
    # gift_cards is a dictionary of codes: {"GC1": {"balance": 50.0, "expiry": "12/27"}}
    # returns success, message and the gift card balance left (if used)

    result = {"success": False, "message": "", "remaining_balance": None}

    # check 1 - amount has to be more than 0
    if amount <= 0:
        result["message"] = "Payment amount must be greater than 0"
        return result

    # check 2 - only these 3 methods are allowed
    if method != "card" and method != "contactless" and method != "gift card":
        result["message"] = "Payment method not supported"
        return result

    # contactless - limit is 100 pounds
    if method == "contactless":
        if amount > 100:
            result["message"] = "Contactless limit is £100"
            return result
        result["success"] = True
        result["message"] = "Contactless payment accepted"
        return result

    # card - must pass the card checks from CHK-02
    if method == "card":
        if card is None:
            result["message"] = "Card details are required"
            return result
        check = validate_card(card["number"], card["expiry"], card["cvv"], card["name"],
                              amount, current_month, current_year)
        if not check["valid"]:
            result["message"] = check["message"]
            return result
        result["success"] = True
        result["message"] = "Card payment accepted"
        return result

    # gift card - must exist
    if gift_cards is None or gift_code not in gift_cards:
        result["message"] = "Gift card not found"
        return result

    gift = gift_cards[gift_code]
    month = int(gift["expiry"][0:2])
    year = int(gift["expiry"][3:5])

    # gift card cant be expired
    if year < current_year or (year == current_year and month < current_month):
        result["message"] = "Gift card has expired"
        return result

    # gift card needs enough money on it
    if gift["balance"] < amount:
        result["message"] = "Not enough gift card balance"
        return result

    # take the money off the gift card
    gift["balance"] = round(gift["balance"] - amount, 2)
    result["success"] = True
    result["message"] = "Gift card payment accepted"
    result["remaining_balance"] = gift["balance"]
    return result