from estate_tracker.storage import load_data, save_data
from estate_tracker.members import register_member
from estate_tracker.logger import log_event
import estate_tracker.payments as payments


data = load_data()

log_event("Estate dues tracker started")


while True:
    print("\n=================================")
    print("      ESTATE UNION DUES TRACKER")
    print("=================================")
    print("1. Register member")
    print("2. Record payment")
    print("3. View payment history")
    print("4. Check payment status")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        register_member(data)
        save_data(data)

    elif choice == "2":
        payments.record_payment(data)
        save_data(data)

    elif choice == "3":
        payments.show_payment_history(data)
        log_event("Payment history viewed")

    elif choice == "4":
        payments.show_payment_status(data)
        log_event("Payment status checked")

    elif choice == "5":
        log_event("Estate dues tracker closed")
        print("Thank you. Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-5.")