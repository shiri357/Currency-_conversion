import requests

url = "https://open.er-api.com/v6/latest/USD"  
response = requests.get(url)
data = response.json()

rates = data["rates"]

print("Welcome to the Simple Currency Converter!")
print("Example: USD, INR, EUR, GBP, AUD, JPY")

while True:
    
    from_currency = input("\nEnter the currency you have (e.g. USD): ").upper()
    to_currency = input("Enter the currency you want (e.g. INR): ").upper()
    amount = input("Enter the amount to convert: ")

    
    if not amount.replace('.', '', 1).isdigit():
        print("Please enter a valid number!")
        continue
    amount = float(amount)

    
    if from_currency not in rates or to_currency not in rates:
        print("Invalid currency code. Try again!")
        continue

    
    usd_amount = amount / rates[from_currency]   
    converted_amount = usd_amount * rates[to_currency]  

    print(f"\n{amount} {from_currency} = {converted_amount:.2f} {to_currency}")

    
    choice = input("\nDo you want to convert again? (yes/no): ").lower()
    if choice != "yes":
        print("Thank you for using the Currency Converter!")
        break
