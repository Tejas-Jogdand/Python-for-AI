def withdraw(amount):

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    return f"Withdrawing {amount}"

try:
    print(withdraw(-100))

except ValueError as error:
    print(error)