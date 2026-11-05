def is_valid_password(password):
    """
    Check if a password is valid:
    - at least 8 characters
    - at least one uppercase letter
    - at least one lowercase letter
    - at least one symbol (not a letter and not a digit)
    - must not contain the word "password" (in any case)
    """
    if len(password) < 8:
        return False

    if "password" in password.lower():
        return False

    has_upper = False
    has_lower = False
    has_symbol = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif not ch.isdigit() and not ch.isspace():
            has_symbol = True

    return has_upper and has_lower and has_symbol


def main():
    password = input("type a password: ")
    if is_valid_password(password):
        print("valid password")
    else:
        print("invalid password")


if __name__ == "__main__":
    main()
