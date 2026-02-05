# Tax Bracket Determiner

def get_tax_bracket(income):
    if income < 0:
        return "Invalid income.", 0
    
    if income < 50000:
        return "Low (10%)", 0.10
    elif income < 100000:
        return "Medium (20%)", 0.20
    else:
        return "High (30%)", 0.30

income = float(input("What's your annual income? ").strip())

bracket, rate = get_tax_bracket(income)

if bracket == "Invalid income.":
    print("Invalid income.")
else:
    tax = income * rate
    print(f"Your bracket: {bracket}. Estimated tax: {tax:.2f}")
