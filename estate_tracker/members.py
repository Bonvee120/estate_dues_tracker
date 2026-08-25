def register_member(data):
    """Register a new estate member."""
    name = input("Enter member's name: ").strip()
    phone = input("Enter member's phone number: ").strip()

    member = {
        "name": name,
        "phone": phone,
        "payments": []
    }

    data["members"].append(member)

    print(f"{name} has been registered.")


def find_member(data, name):
    """Find a member by name."""
    for member in data["members"]:
        if member["name"].lower() == name.lower():
            return member

    return None