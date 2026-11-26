def check_voting_eligibility() -> bool:
    print("--- Voter Eligibility Check ---")
    
    
    full_name = input("Enter your full name: ").strip()
    
    
    while True:
        try:
            age = int(input("Enter your age: ").strip())
            if age < 0:
                print("Age cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number for your age.")

    
    citizenship = input("Are you a Nigerian citizen? (yes/no): ").strip().lower()
    is_citizen = citizenship in ("yes", "y")

    
    print("\n--- Result ---")
    if age >= 18 and is_citizen:
        print(f"Hello {full_name}, you are ELIGIBLE to vote.")
        return True
    else:
        print(f"Hello {full_name}, you are NOT eligible to vote.")
        if age < 18:
            print(f"- Reason: You must be at least 18 years old (you are {age}).")
        if not is_citizen:
            print("- Reason: You must be a citizen to vote.")
        return False


check_voting_eligibility()
