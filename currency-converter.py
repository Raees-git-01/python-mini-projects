

currency_to_inr = {
    "US Dollar": 91,
    "Euro": 99,
    "British Pound": 115,
    "Canadian Dollar": 67,
    "Australian Dollar": 60,
    "Singapore Dollar": 68,
    "UAE Dirham": 25,
    "Saudi Riyal": 24,
    "Japanese Yen": 0.61,
    "Chinese Yuan": 12.7,
    "Russian Ruble": 1.0,
    "South Korean Won": 0.068,
    "Swiss Franc": 104,
    "New Zealand Dollar": 56,
    "South African Rand": 4.8,
    "Thai Baht": 2.6,
    "Malaysian Ringgit": 19.5,
    "Indonesian Rupiah": 0.0059,
    "Philippine Peso": 1.6,
    "Bangladeshi Taka": 0.83,
    "Pakistani Rupee": 0.32,
    "Sri Lankan Rupee": 0.30,
    "Nepalese Rupee": 0.63
}

amount = float(input("Enter amount in INR: "))

print("\nAvailable currencies:")
for currency in currency_to_inr:
    print("-", currency)

user_input = input("\nEnter currency name: ").title()

if user_input in currency_to_inr:
    converted = amount / currency_to_inr[user_input]
    print(f"\n{amount} INR = {converted:.2f} {user_input}")
else:
    print("\nEnter a valid currency name!")

