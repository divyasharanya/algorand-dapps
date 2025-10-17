# hello_algo.py
from algosdk import account

# Generate a new Algorand account (for testing purposes)
private_key, address = account.generate_account()
print("Generated Address:", address)
