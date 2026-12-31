amount = float(input("Enter amount in Naira: "))

usd = amount / 1550
eur = amount / 1650
gbp = amount / 1950

print(f"₦{amount:,.2f} is:")
print(f"${usd:,.2f} USD")
print(f"€{eur:,.2f} EUR")
print(f"£{gbp:,.2f} GBP")
