# Customer Greeting Formatter

def format_greeting(name, title="Customer"):
    cleaned = name.strip()
    
    if cleaned == "":
        return "Hello, Valued Customer!"
    
    titled = cleaned.title()
    first_name = titled.split(" ")[0]
    return f"Hello, {first_name} ({title})!"

full_name = input("What's your full name? ")
print(format_greeting(full_name))
