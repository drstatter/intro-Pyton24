MIN_LENGTH = 8
FORBIDDEN_WORD = "password"


def check_length(password):
    """Return True if the password has at least MIN_LENGTH characters."""
    return len(password) >= MIN_LENGTH


def check_characters(password):
    """Return True if the password has an uppercase letter,
    a lowercase letter and a symbol (not a letter, digit or space)."""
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


def check_not_forbidden_word(password):
    """Return True if the password does not contain the word "password"."""
    return FORBIDDEN_WORD not in password.lower()


def is_valid_password(password):
    """Main method: the password is valid only if it passes all checks."""
    return (check_length(password)
            and check_characters(password)
            and check_not_forbidden_word(password))


def main():
    password = input("type a password: ")

    if not check_length(password):
        print("too short - at least", MIN_LENGTH, "characters")
    if not check_characters(password):
        print("must contain an uppercase letter, a lowercase letter and a symbol")
    if not check_not_forbidden_word(password):
        print("must not contain the word", FORBIDDEN_WORD)

    if is_valid_password(password):
        print("valid password")
    else:
        print("invalid password")


if __name__ == "__main__":
    main()
