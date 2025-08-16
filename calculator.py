#
# A function to calculate the final price after a discount.
#
# The function applies a discount only if the discount percentage is 20% or higher.
# Otherwise, it returns the original price.
#
# Parameters:
#   price (float): The original price of the item.
#   discount_percent (float): The discount percentage.
#
# Returns:
#   float: The final price after applying the discount, or the original price if
#          the discount is less than 20%.
#
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price: The original price.
        discount_percent: The percentage of the discount.

    Returns:
        The final price. If the discount is less than 20%, it returns the
        original price.
    """
    if discount_percent >= 20:
        # Calculate the amount to be discounted
        discount_amount = price * (discount_percent / 100)
        # Calculate the final price
        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is less than 20%, return the original price
        return price

# --- Main part of the script ---

if __name__ == "__main__":
    try:
        # Prompt the user to enter the original price
        original_price = float(input("Enter the original price of the item: $"))
        
        # Prompt the user to enter the discount percentage
        discount = float(input("Enter the discount percentage: %"))

        # Calculate the final price using the function
        final_price = calculate_discount(original_price, discount)

        # Check if a discount was applied and print the appropriate message
        if final_price != original_price:
            print(f"\nA discount was applied!")
            print(f"The final price after a {discount}% discount is: ${final_price:.2f}")
        else:
            print(f"\nNo discount was applied as the discount percentage is less than 20%.")
            print(f"The price remains: ${final_price:.2f}")

    except ValueError:
        # Handle cases where the user enters non-numeric input
        print("\nInvalid input. Please enter valid numbers for the price and discount.")
