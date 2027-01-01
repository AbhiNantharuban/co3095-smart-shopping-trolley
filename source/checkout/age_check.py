# age_check.py
# CHK-08 - Age-restricted item verification
# Written by Hemanth (hdpc1)

# minimum age for each restricted category
AGE_LIMITS = {"alcohol": 18, "tobacco": 18, "knife": 18, "energy drink": 16}


def verify_age(trolley, date_of_birth, today, staff_approved=False):
    # checks if the shopper is old enough for restricted items in the trolley
    # dates are strings like "2009-06-15"
    # trolley looks like {"P1": {"name": "Beer", "category": "alcohol"}}

    result = {"passed": False, "message": "", "blocked_items": [], "age": None}

    # check 1 - find the restricted items
    restricted = []
    for pid in trolley:
        category = trolley[pid].get("category", "other")
        if category in AGE_LIMITS:
            restricted.append(pid)

    # no restricted items so nothing to check
    if len(restricted) == 0:
        result["passed"] = True
        result["message"] = "No age-restricted items"
        return result

    # check 2 - staff can approve it and skip the check
    if staff_approved:
        result["passed"] = True
        result["message"] = "Approved by staff"
        return result

    # check 3 - if we dont know the date of birth staff have to approve
    if date_of_birth is None or date_of_birth == "":
        result["message"] = "Staff approval needed - date of birth missing"
        return result

    # check 4 - date of birth must be in the right format
    parts = date_of_birth.split("-")
    if len(parts) != 3 or not parts[0].isdigit() or not parts[1].isdigit() or not parts[2].isdigit():
        result["message"] = "Date of birth must be in YYYY-MM-DD format"
        return result

    # work out the age
    birth_year, birth_month, birth_day = int(parts[0]), int(parts[1]), int(parts[2])
    today_parts = today.split("-")
    year, month, day = int(today_parts[0]), int(today_parts[1]), int(today_parts[2])

    age = year - birth_year
    if month < birth_month or (month == birth_month and day < birth_day):
        age = age - 1  # birthday has not happened yet this year

    if age < 0:
        result["message"] = "Date of birth cannot be in the future"
        return result

    result["age"] = age

    # check 5 - go through each restricted item and block if too young
    for pid in restricted:
        category = trolley[pid]["category"]
        need = AGE_LIMITS[category]
        if age < need:
            name = trolley[pid].get("name", pid)
            result["blocked_items"].append({"product_id": pid,
                                            "reason": name + " requires age " + str(need) + "+"})

    if len(result["blocked_items"]) > 0:
        result["message"] = "Some items are age-restricted"
        return result

    result["passed"] = True
    result["message"] = "Age verified"
    return result