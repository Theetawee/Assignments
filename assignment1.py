# Python program for SmartFit


age = int(input("Please enter your age: "))

medical_condition = (
    input("Do you have any medical conditions? (yes/no): ").lower().strip()
)

if medical_condition == "yes" or medical_condition == "no":

    if age >= 40 and medical_condition == "yes":
        print("Medical clearance required before joining.")
    else:
        print("You can proceed with registration.")

    # Membership selection
    membership = input("Choose your membership (Basic/Premium): ").lower().strip()

    personal_training = "no"
    monthly_fee = 0

    if membership == "basic":
        personal_training = (
            input("Do you want personal training? (yes/no): ").lower().strip()
        )

        if personal_training == "yes":
            monthly_fee = 45
            print("Basic plan with personal training: $45 per month.")

        elif personal_training == "no":
            monthly_fee = 30
            print("Basic plan: $30 per month.")

        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

    elif membership == "premium":
        monthly_fee = 60
        print("Premium plan: $60 per month.")

    else:
        print("Invalid membership selection.")

    # Special offers and recommendations
    if membership == "premium" and age < 30:
        print("You qualify for a youth discount! 10% off your plan.")
        monthly_fee = monthly_fee * 0.90

    if membership == "basic" and personal_training == "no":
        print("Consider upgrading to Premium for more benefits!")

    if medical_condition == "yes" and membership == "premium":
        print("We recommend a free consultation before starting.")

    if monthly_fee > 0:
        print(f"Your monthly fee after applicable discounts is: ${monthly_fee:.2f}")

else:
    print("Invalid input. Please enter 'yes' or 'no'.")
