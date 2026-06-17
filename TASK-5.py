import urllib.request
import urllib.error
import json

def fetch_live_exchange_rates():
    """Fetches real-time exchange rates against USD using an open access endpoint."""
    url = "https://open.er-api.com/v6/latest/USD"
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            raw_data = response.read().decode("utf-8")
            data = json.loads(raw_data)
            
            if data.get("result") == "success":
                return data.get("rates")
            else:
                print("API Error: Exchange data service returned an invalid state.")
                return None
                
    except urllib.error.URLError as e:
        print(f" Network Connection Error: Unable to access live rates ({e.reason}).")
        print("   Please make sure your internet is working.")
        return None
    except Exception as e:
        print(f"JSON Parsing Error: Failed to unpack exchange data ({e}).")
        return None


def get_valid_currency_choice(prompt_message, available_rates):
    """Ensures user inputs are cleanly stripped, capitalized, and match active database codes."""
    while True:
        currency = input(prompt_message).strip().upper()
        if currency in available_rates:
            return currency
        print(f" '{currency}' is not a recognized ticker code. Use standard global types (e.g. USD, EUR, GBP, INR).")


def get_valid_amount():
    """Enforces absolute numeric formatting checks for input transaction balances."""
    while True:
        try:
            user_input = input("Enter the amount you wish to convert: ").strip()
            amount = float(user_input)
            if amount <= 0:
                print(" Transaction values must be a positive number greater than zero.")
                continue
            return amount
        except ValueError:
            print(" Formatting Error: Input contains text or letters. Please specify an exact decimal or integer.")


def main():
    print("=========================================")
    print("💱 Real-Time Global Currency Converter 💱")
    print("=========================================")
    print("Syncing exchange variables from API endpoints... Please wait.\n")
    
   
    rates = fetch_live_exchange_rates()
    
    if not rates:
        print("Fatal: Could not initialize converter system framework due to API blockages. Exiting.")
        return
    print("System successfully synchronized with current global market tickers!")
    print(f"Sample Supported Codes: {', '.join(list(rates.keys())[:10])}, etc.\n")
    source_currency = get_valid_currency_choice("Enter the origin currency code (FROM): ", rates)
    target_currency = get_valid_currency_choice("Enter the destination currency code (TO): ", rates)
    amount = get_valid_amount()
    amount_in_usd = amount / rates[source_currency]
    converted_result = amount_in_usd * rates[target_currency]
    unit_exchange_rate = rates[target_currency] / rates[source_currency]
    print("\n-----------------------------------------")
    print(" Conversion Results:")
    print(f"   {amount:,.2f} {source_currency}  ==>  {converted_result:,.2f} {target_currency}")
    print(f"   (Current Market Rate: 1 {source_currency} = {unit_exchange_rate:.4f} {target_currency})")
    print("-----------------------------------------")


if __name__ == "__main__":
    main()
