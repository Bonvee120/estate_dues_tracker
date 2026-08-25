from estate_tracker.members import find_member
from estate_tracker.logger import log_event


MONTHLY_DUES = 5000


def record_payment(data):
    """Record a payment for a member."""
    name = input("Enter member's name: ")

    if not name:
        print("Member name cannot be empty.")
        return

    member = find_member(data, name)

    if member is None:
        print("Member not found.")
        return

    month = input("Enter payment month: ")

    if not month:
        print("Payment month cannot be empty.")
        return

    for payment in member["payments"]:
        if payment["month"].lower() == month.lower():
            print(f"A payment for {month} has already been recorded.")
            return

    while True:
        try:
            amount = float(input("Enter payment amount: "))

            if amount <= 0:
                print("Payment amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter a number.")

    payment = {
        "month": month,
        "amount": amount
    }

    member["payments"].append(payment)

    log_event(
        f"Payment recorded: {member['name']}, {month}, ₦{amount:,.2f}"
    )

    print(f"Payment recorded for {member['name']}.")


def show_payment_history(data):
    """Show all payments made by a member."""
    name = input("Enter member's name: ").strip()

    if not name:
        print("Member name cannot be empty.")
        return

    member = find_member(data, name)

    if member is None:
        print("Member not found.")
        return

    print(f"\nPayment history for {member['name']}:")

    if not member["payments"]:
        print("No payments recorded.")
        return

    for payment in member["payments"]:
        print(f"{payment['month']}: ₦{payment['amount']:,.2f}")


def get_payment_status(member, month):
    """Return payment status for a member for a specific month."""
    for payment in member["payments"]:
        if payment["month"].lower() == month.lower():
            amount_paid = payment["amount"]

            if amount_paid >= MONTHLY_DUES:
                return "Up to date", 0

            amount_owed = MONTHLY_DUES - amount_paid
            return "Owing", amount_owed

    return "Owing", MONTHLY_DUES


def show_payment_status(data):
    """Show payment status for all members for a specific month."""
    month = input("Enter month to check: ").strip()

    if not month:
        print("Payment month cannot be empty.")
        return

    print(f"\nPayment status for {month}:")

    for member in data["members"]:
        status, amount_owed = get_payment_status(member, month)

        if status == "Up to date":
            print(f"{member['name']}: Up to date")
        else:
            print(f"{member['name']}: Owing ₦{amount_owed:,.2f}")

    log_event(f"Payment status checked for {month}")