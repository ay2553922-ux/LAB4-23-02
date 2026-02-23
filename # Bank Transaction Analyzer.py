# Bank Transaction Analyzer

# Sample list of transactions
# Positive = Deposit, Negative = Withdrawal
transactions = [15000, -2000, 5000, -12000, 25000, -3000, 8000, 12000, -7000]

print("Transactions:")
print(transactions)

# 1️⃣ Calculate total balance
total_balance = sum(transactions)
print("\nTotal Balance: ₹", total_balance)

# 2️⃣ Find largest withdrawal
withdrawals = [t for t in transactions if t < 0]

if withdrawals:
    largest_withdrawal = min(withdrawals)  # Most negative value
    print("Largest Withdrawal: ₹", largest_withdrawal)
else:
    print("No withdrawals found.")

# 3️⃣ Count number of deposits greater than ₹10,000
large_deposits = len([t for t in transactions if t > 10000])
print("Number of Deposits Greater Than ₹10,000:", large_deposits)