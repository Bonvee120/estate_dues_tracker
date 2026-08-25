from estate_tracker.logger import log_event


def register_member(data):
    """Register a new estate member."""

    name = input("Enter member's name: ").strip()

    if not name:
        print("Member name cannot be empty.")
        return

    if find_member(data, name):
        print("A member with that name already exists.")
        return

    phone = input("Enter member's phone number: ").strip()

    if not phone:
        print("Phone number cannot be empty.")
        return

    member = {
        "name": name,
        "phone": phone,
        "payments": []
    }

    data["members"].append(member)

    log_event(f"Member registered: {name}")

    print(f"{name} has been registered.")


def find_member(data, name):
    """Find a member by name."""

    for member in data["members"]:
        if member["name"].lower() == name.lower():
            return member

    return None