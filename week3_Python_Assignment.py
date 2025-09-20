def calculate_discount(price, discount_percent):
    
    """The function takes a price and a discount percent then calculates the final price after discount is applied."""

    if discount_percent >= 20 :
        discount_amount = (discount_percent/100)*price
        final_price = price - discount_amount
    else :
        final_price = price
    return final_price
    
# prompt user for price
original_price = float(input("Enter the original price of item: "))

# prompt user for discount percent
discount = float(input("Enter the discount percent(eg. 20): "))

# call function to compute new price
result = calculate_discount(original_price, discount)

# print the final price
print(f"The final price is {result:,.0f}.")