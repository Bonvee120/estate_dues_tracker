from estate_tracker.members import find_member


MONTHLY_DUES = 5000


def record_payment(data):
    """Record a payment for a member."""
    name = input("Enter member's name: ").strip()

    member = find_member(data, name)

    if member is None:
        print("Member not found.")
        return

    month = input("Enter payment month: ").strip()

    for payment in member["payments"]:
        if payment["month"].lower() == month.lower():
            print(f"A payment for {month} has already been recorded.")
            return

    amount = float(input("Enter payment amount: "))

    payment = {
        "month": month,
        "amount": amount
    }

    member["payments"].append(payment)

    print(f"Payment recorded for {member['name']}.")


def show_payment_history(data):
    """Show all payments made by a member."""
    name = input("Enter member's name: ").strip()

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
    """Return the payment status for a member for a specific month."""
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

    print(f"\nPayment status for {month}:")

    for member in data["members"]:
        status, amount_owed = get_payment_status(member, month)

        if status == "Up to date":
            print(f"{member['name']}: Up to date")
        else:
            print(f"{member['name']}: Owing ₦{amount_owed:,.2f}")