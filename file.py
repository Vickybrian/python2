def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    Applies discount only if discount percentage is 20% or higher.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

# Get user input
price = float(input("Enter the original price of the item: $"))
discount = float(input("Enter the discount percentage: "))

# Calculate final price
final_price = calculate_discount(price, discount)

# Display result
if discount >= 20:
    print(f"The final price after {discount}% discount is: ${final_price:.2f}")
else:
    print(f"No discount applied. The price is: ${final_price:.2f}")