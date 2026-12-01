customer_history = {
    "Customer A":[80, 120, 150, 100, 200, 130, 450],
    "Customer B": [20, 30, 25, 40, 35, 30, 20]
}

def check_transaction(amount, history):

    if len(history) == 0:
        return "UNABLE TO ASSESS", "No transaction history"

    average_amount = sum(history) / len(history)
    threshold = average_amount * 10

    if amount > threshold:
        return (
            "REVIEW",
            f"Transaction exceeds threshold of ${threshold:.2f} (average: ${average_amount:.2f})"
        )

    else:
        return "CLEAR", "No amount-based alert"

new_transaction = [
    {"id": "TXN001", "customer": "Customer A", "amount": 3500},
    {"id": "TXN002", "customer": "Customer B", "amount": 200},
    {"id": "TXN003", "customer": "Customer A", "amount": 180},
    {"id": "TXN004", "customer": "Customer B", "amount": 500},
    {"id": "TXN005", "customer": "Customer C", "amount": 500},
    {"id": "TXN006", "customer": "Customer A", "amount": 1757.142857142857}
]

print("====================================")
print(" BANKING TRANSACTION ANOMALY MONITOR")
print("====================================")
print()

review_count = 0
unable_to_assess_count = 0


transaction_results = []

for transaction in new_transaction:
    transaction_id = transaction["id"]
    customer = transaction["customer"]
    amount = transaction["amount"]

    history = customer_history.get(customer, [])
    
    status, reason = check_transaction(amount, history)

    transaction_record = {
    "id": transaction_id,
    "customer": customer,
    "amount": amount,
    "status": status,
    "reason": reason,
}

    transaction_results.append(transaction_record)

    if status == "REVIEW":
        review_count += 1

    if status == "UNABLE TO ASSESS":
        unable_to_assess_count += 1

    print("------------------------------------")
    print("TRANSACTION ID:", transaction_id)
    print("Customer:", customer)
    print(f"Amount: ${amount:,.2f}")
    print("Status:", status)
    print("Reason:", reason)
    

print("Transactions flagged for review:", review_count)
print ("Transactions unable to assess:", unable_to_assess_count)

if new_transaction:
    alert_rate = (review_count/ len(new_transaction)) * 100
else:
    alert_rate = 0

print(f"Alert rate: {alert_rate:.1f}%")
