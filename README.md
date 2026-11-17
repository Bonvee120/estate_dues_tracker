[README.md](https://github.com/user-attachments/files/34974295/README.md)
# Estate Dues Tracker

A Python command-line application for managing estate-union members and tracking their monthly dues. It helps an estate administrator register members, record payments, review payment history, and identify outstanding balances.

## Features

- Register estate members with names and phone numbers.
- Validate member details and prevent duplicate registrations.
- Record monthly dues payments.
- Prevent duplicate payments for the same member and month.
- View an individual member's payment history.
- Check payment status for a selected month.
- Calculate outstanding dues.
- Store member and payment data in `data.json`.
- Record timestamped activity in `diary.txt`.
- Handle invalid input, missing data files, and corrupted JSON data.

The configured monthly dues amount is **₦5,000**.

## Tech stack

- Python 3
- JSON file storage
- Python standard library

## Project structure

```text
estate_dues_tracker/
├── estate_tracker/
│   ├── __init__.py
│   ├── logger.py
│   ├── members.py
│   ├── payments.py
│   └── storage.py
├── data.json
├── diary.txt
├── main.py
└── README.md
```

## Getting started

```bash
git clone https://github.com/DevBonavee/estate_dues_tracker.git
cd estate_dues_tracker
python main.py
```

Python 3 is required. No third-party packages are needed.

## Using the application

When the program starts, it displays a menu:

1. Register member
2. Record payment
3. View payment history
4. Check payment status
5. Exit

Follow the prompts to complete the selected action.

## Example

Register a member:

```text
Enter member's name: John
Enter member's phone number: 08012345678

John has been registered.
```

Record a payment:

```text
Enter member's name: John
Enter payment month: August
Enter payment amount: 5000

Payment recorded for John.
```

## Data storage

Member details and payment records are saved in `data.json`, so they remain available after the application closes. Important actions are written to `diary.txt` with timestamps.

## Design

The application separates responsibilities across modules:

- `main.py` — command-line menu and application flow.
- `members.py` — member registration, lookup, and validation.
- `payments.py` — payment recording, history, status, and outstanding dues.
- `storage.py` — loading and saving JSON data.
- `logger.py` — timestamped activity logging.

## Possible future improvements

- Edit or remove member records.
- Generate payment receipts and monthly reports.
- Export records to CSV.
- Add automatic backups.
- Add administrator authentication.
- Build a graphical or web interface.

## Author

Chukwuebuka Bonaventure — [@DevBonavee](https://github.com/DevBonavee)
