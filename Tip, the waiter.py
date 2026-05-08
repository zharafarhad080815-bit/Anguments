#Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), this function calculates the total amount you should pay.
def total_calc(bill_amount, tip_perc):
    tip_amount = bill_amount * (tip_perc / 100)
    total_amount = bill_amount + tip_amount
    print(f"Bill Amount: ${bill_amount:.2f}")
    print(f"Tip Percentage: {tip_perc}%")
    print(f"Tip Amount: ${tip_amount:.2f}")
    print(f"Total Amount to Pay: ${total_amount:.2f}")
#Example usage:
total_calc(50, 15)