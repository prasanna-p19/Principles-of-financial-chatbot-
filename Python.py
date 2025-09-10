# Personal Finance Chatbot - Simple CLI Version
# No external libraries needed

def budget_summary(income, expenses):
    """Generate a simple budget summary."""
    savings = income - expenses
    print("\n📊 --- Budget Summary ---")
    print(f"💰 Income   : {income}")
    print(f"💸 Expenses : {expenses}")
    print(f"📈 Savings  : {savings}")

    if savings < (0.2 * income):
        print("⚠️ Warning: Your savings are less than 20% of your income. Try reducing non-essential expenses.")
    else:
        print("✅ Good job! You're saving a healthy portion of your income.")
    print("-------------------------\n")


def chatbot():
    """Simple interactive chatbot loop."""
    print("🤖 Personal Finance Chatbot: Intelligent Guidance for Savings, Taxes, and Investments")
    print("Type 'exit' anytime to quit.\n")

    while True:
        user_input = input("👤 You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("🤖 Bot: Goodbye! Stay financially healthy 💰")
            break

        elif "budget" in user_input.lower():
            try:
                income = int(input("Enter your monthly income: "))
                expenses = int(input("Enter your monthly expenses: "))
                budget_summary(income, expenses)
            except ValueError:
                print("🤖 Bot: Please enter valid numbers for income and expenses.")

        elif "spending" in user_input.lower():
            print("🤖 Bot: Tracking spending helps you find where most money goes. Try reducing unnecessary expenses.")

        elif "taxes" in user_input.lower():
            print("🤖 Bot: For tax-saving, consider options like ELSS funds, NPS, or Section 80C deductions.")

        elif "invest" in user_input.lower():
            print("🤖 Bot: Based on your risk level, you can explore mutual funds, stocks, or fixed deposits.")

        elif "savings" in user_input.lower():
            print("🤖 Bot: A good rule is to save at least 20% of your income every month.")

        else:
            print("🤖 Bot: I can help with budgets, savings, taxes, and investments. Try asking about those!")


# Run chatbot
if __name__ == "__main__":
    chatbot()
