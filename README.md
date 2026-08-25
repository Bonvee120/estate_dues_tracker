# Estate Dues Tracker

Estate Dues Tracker is a simple Python command-line application for managing members of an estate union and keeping track of their monthly dues.

The project allows you to register members, record payments, view payment history, check who has paid or still owes, and keep a simple activity log.

## Features

* Register estate members
* Store member names and phone numbers
* Prevent duplicate member registration
* Record monthly dues payments
* Prevent duplicate payments for the same month
* View a member's payment history
* Check payment status for a particular month
* Calculate outstanding dues
* Save member and payment information to `data.json`
* Keep a timestamped activity log in `diary.txt`
* Handle invalid user input
* Handle missing or corrupted JSON data

## Project Structure

```text
estate_dues_tracker/
│
├── estate_tracker/
│   ├── __init__.py
│   ├── logger.py
│   ├── members.py
│   ├── payments.py
│   └── storage.py
│
├── data.json
├── diary.txt
├── main.py
├── README.md
└── .gitignore
```

## How It Works

The application starts from `main.py`, which provides the menu and connects the different parts of the project.

### `main.py`

Handles the main program and menu.

Users can:

1. Register a member
2. Record a payment
3. View payment history
4. Check payment status
5. Exit the application

### `members.py`

Handles member-related operations.

It is responsible for:

* Registering members
* Finding members
* Checking for duplicate members
* Validating member information
* Logging new registrations

### `payments.py`

Handles payment-related operations.

It is responsible for:

* Recording payments
* Preventing duplicate monthly payments
* Viewing payment history
* Checking payment status
* Calculating outstanding dues
* Validating payment amounts
* Logging payment activities

The current monthly dues is:

```text
₦5,000
```

### `storage.py`

Handles saving and loading application data.

Member and payment information is stored in `data.json`.

The application can also handle cases where:

* `data.json` does not exist
* `data.json` contains invalid or corrupted JSON

### `logger.py`

Handles activity logging.

Important actions are recorded in `diary.txt` with the date and time.

For example:

```text
2026-08-25 12:11:02 - Member registered: John
2026-08-25 12:15:30 - Payment recorded: John, August, ₦5,000.00
```

## Running the Project

You need Python 3 installed on your computer.

Open your terminal in the project folder and run:

```bash
python main.py
```

The application will display:

```text
=================================
      ESTATE UNION DUES TRACKER
=================================
1. Register member
2. Record payment
3. View payment history
4. Check payment status
5. Exit
```

Enter the number that matches the action you want to perform.

## Example

A member can be registered with their name and phone number:

```text
Enter member's name: John
Enter member's phone number: 08012345678

John has been registered.
```

A payment can then be recorded:

```text
Enter member's name: John
Enter payment month: August
Enter payment amount: 5000

Payment recorded for John.
```

The payment can later be checked:

```text
Payment status for August:
John: Up to date
```

## Error Handling

The application checks for common mistakes instead of crashing.

For example, entering text instead of a payment amount:

```text
Enter payment amount: abc
Invalid amount. Please enter a number.
```

It also prevents:

* Empty member names
* Empty phone numbers
* Empty payment months
* Unknown members
* Duplicate members
* Duplicate payments for the same month
* Zero or negative payment amounts

## Data Storage

Member and payment information is saved in `data.json`, so the information remains available after the application is closed.

Example:

```json
{
    "members": [
        {
            "name": "John",
            "phone": "08012345678",
            "payments": [
                {
                    "month": "August",
                    "amount": 5000
                }
            ]
        }
    ]
}
```

The project also uses `diary.txt` to keep a record of important activities.

## Future Improvements

Some things that could be added later include:

* Editing member information
* Removing members
* Payment receipts
* Monthly payment reports
* CSV export
* Automatic backups
* A graphical user interface
* Admin authentication

## Author

Built as a Python project for managing estate union dues and learning practical Python application development.
