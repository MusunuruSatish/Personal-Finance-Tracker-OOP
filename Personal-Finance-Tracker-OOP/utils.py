def get_positive_float(message):
    """
    Accepts only positive numeric input.
    """
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("Amount must be greater than zero.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number.")


def get_non_empty_string(message):
    """
    Accepts only non-empty text input.
    """
    while True:
        value = input(message).strip()
        if value:
            return value
        else:
            print("Input cannot be empty.")
