import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# ===== Guardrails =====
def pin_guardrail(pin):
    """Check if PIN is exactly 4 digits."""
    return pin.isdigit() and len(pin) == 4

def amount_guardrail(amount):
    """Check if amount is a positive number."""
    try:
        value = float(amount)
        return value > 0
    except:
        return False

# ===== Agents =====
class BankAgent:
    def __init__(self, name, pin, balance=5000):
        self.name = name
        self.pin = pin
        self.balance = balance

    def get_balance(self):
        return f"{self.name}, your current balance is ${self.balance:.2f}."

    def deposit(self, amount):
        self.balance += amount
        return f"${amount:.2f} deposited successfully. New balance: ${self.balance:.2f}."

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds."
        self.balance -= amount
        return f"${amount:.2f} withdrawn successfully. Remaining balance: ${self.balance:.2f}."

class SecurityAgent:
    def __init__(self, stored_pin):
        self.stored_pin = stored_pin

    def verify_pin(self, entered_pin):
        return entered_pin == self.stored_pin

# ===== Gemini Response Helper =====
def gemini_reply(prompt):
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text.strip()

# ===== Main Program =====
if __name__ == "__main__":
    print("🏦 Welcome to the Bank Agent")
    
    # Ask for name
    name = input("Enter your name: ")

    # Ask for PIN with guardrail
    while True:
        pin = input("Set a 4-digit PIN: ")
        if pin_guardrail(pin):
            break
        else:
            print("❌ Invalid PIN. Please enter exactly 4 digits.")

    # Create agents
    bank_agent = BankAgent(name, pin)
    security_agent = SecurityAgent(pin)

    print(f"✅ Account created for {name} with $5000 starting balance.")

    while True:
        print("\n--- Main Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            print(gemini_reply(bank_agent.get_balance()))

        elif choice == "2":
            entered_pin = input("Enter your PIN: ")
            if not security_agent.verify_pin(entered_pin):
                print("❌ Incorrect PIN.")
                continue
            amount = input("Enter amount to deposit: ")
            if amount_guardrail(amount):
                print(gemini_reply(bank_agent.deposit(float(amount))))
            else:
                print("❌ Invalid amount.")

        elif choice == "3":
            entered_pin = input("Enter your PIN: ")
            if not security_agent.verify_pin(entered_pin):
                print("❌ Incorrect PIN.")
                continue
            amount = input("Enter amount to withdraw: ")
            if amount_guardrail(amount):
                print(gemini_reply(bank_agent.withdraw(float(amount))))
            else:
                print("❌ Invalid amount.")

        elif choice == "4":
            print("👋 Thank you for using Bank Agent!")
            break

        else:
            print("❌ Invalid option. Please choose 1-4.")
