
# BankAccount-OOP
## Bank Account Management System Using Python

### Project Description
This project is a simple bank account management system developed using Python and Object-Oriented Programming (OOP).

The main purpose of this project is to demonstrate encapsulation, properties, data validation, and exception handling.

### Features
- Create a bank account with an owner and initial balance.
- Store the account balance securely.
- Use @property to access the balance.
- Use a setter to validate balance changes.
- Deposit money into the account.
- Withdraw money from the account.
- Prevent negative balances.
- Handle invalid inputs using TypeError and ValueError.

### OOP Concepts
- Classes and Objects
- Constructors (__init__)
- Encapsulation
- Private Attributes
- Getters and Setters
- Properties
- Exception Handling

### Project Structure

```text
BankAccount-OOP/
│
├── bank_account.py
├── test_bank_account.py
└── README.md
```

### How to Run

Run the main program:

```bash
python bank_account.py
```

Run the tests:

```bash
python -m unittest test_bank_account.py
```

### Example

```python
account = BankAccount("Ali", 5000)

print(account.balance)

account.deposit(2000)
account.withdraw(1000)

print(account.balance)
```

### Expected Output

```text
5000
6000
```

### Technologies
- Python 3
- Object-Oriented Programming
- Unit Testing

### Author
Mahsa Mohammadkhani
