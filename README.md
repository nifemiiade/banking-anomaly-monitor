# Banking Transaction Anomaly Monitor

A Python-based banking transaction anomaly monitor that flags unusually large transactions for review using customer transaction history.

## Overview

This beginner cybersecurity project uses synthetic banking transaction data to demonstrate a simple transaction-monitoring approach. It compares each transaction amount with the customer's historical average and assigns a status.

## How It Works

- Calculates the average transaction amount for customers with available history.
- Sets a review threshold at 10 times the customer's historical average.
- Flags transactions above the threshold as `REVIEW`.
- Marks transactions below the threshold as `CLEAR`.
- Marks transactions for customers without history as `UNABLE TO ASSESS`.

## Run the Project

Requires Python 3.

```bash
python3 main.py
```

## Sample Output

The program displays each transaction's ID, customer, amount, status, and reason, followed by a summary of transactions flagged for review and transactions that could not be assessed.

## Limitations

This is a learning project using synthetic data. The threshold is a simple demonstration rule, not a production banking fraud-detection system. A `CLEAR` result does not guarantee that a transaction is legitimate.

## Technologies

- Python
- Git and GitHub
