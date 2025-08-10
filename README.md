# Bank Agent Mini Project

This is a simple interactive Bank Agent built using Python and Google Gemini API (2.5-flash).  
The project demonstrates:

- Proper **input guardrails** to validate user inputs (PIN, amounts, banking keywords)  
- Proper **output formatting** and polite responses  
- **At least two handoff agents** concepts implemented via classes:  
  - **BankAgent**: Handles balance inquiries, deposits, withdrawals  
  - **SecurityAgent**: Verifies user PIN before sensitive operations  
- A **clear and meaningful context**: a user-friendly command-line banking assistant  
- Use of **environment variables** to securely store Gemini API key with `.env` and `python-dotenv`  
- Integration with **Google Gemini API** using `google-generativeai` package for humanized responses



## Features

- Create a user account by entering name and 4-digit PIN  
- Check account balance  
- Deposit money (after PIN verification)  
- Withdraw money (after PIN verification)  
- Input validation that accepts amounts with `$` sign or commas (e.g. `$1,000`)  
- Gemini AI generates natural language responses for better user experience  
- Exit option to end the program gracefully



## Setup Instructions

1. Clone or download the project files.  
2. Create a `.env` file in the project root with your Gemini API key:

