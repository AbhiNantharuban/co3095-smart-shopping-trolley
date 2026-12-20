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