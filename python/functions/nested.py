def greet_user(name):
    def format_name(raw_name):
        return raw_name.strip().title()
    
    clean_name = format_name(name)
    return f"Welcome, {clean_name}!"

print(greet_user("  chinedu  "))  


def calculate_total(price):
    tax_rate = 0.075  
    
    def add_tax():
        return price + (price * tax_rate)
        
    return add_tax()

print(calculate_total(1000))  
