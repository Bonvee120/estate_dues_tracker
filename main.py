from estate_tracker.storage import save_data, load_data


data = load_data()

print("Current data:")
print(data)

data["members"].append({
    "name": "John Doe",
    "phone": "08012345678",
    "payments": []
})

save_data(data)

print("Data saved.")

from estate_tracker.storage import load_data, save_data
from estate_tracker.members import register_member


data = load_data()

register_member(data)

save_data(data)

from estate_tracker.storage import load_data, save_data
from estate_tracker.payments import record_payment, show_payment_history


data = load_data()

record_payment(data)

save_data(data)

show_payment_history(data)

from estate_tracker.storage import load_data
from estate_tracker.payments import show_payment_status


data = load_data()

show_payment_status(data)