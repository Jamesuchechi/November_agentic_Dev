age = int(input("Enter your age: "))

if age <= 17:
    print("You are a minor, wait till you turn 18")
elif age >= 18:
    print("You are eligible to vote")
    vote = input("Are you sure you want to vote (yes/no): ").lower()
    
    if vote == "yes":
        candidate = input("Type the name of your candidate: ")
        print("You have successfully voted for", candidate)
    elif vote == "no":
        print("We understand you, but know that voting is your civic right")
    else:
        print("Invalid input, you can only answer with either yes or no!")
else:
    print("...........")
