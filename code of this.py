#if the vender announces a discount, the discount will be applied to the total price of the items in the cart.
#  The discount can be a percentage or a fixed amount, and it will be calculated based on the original price of the items. 
# The final price after applying the discount will be displayed to the user before they proceed to checkout.

a = int(input("enter the total bill ruppes: "))
discount_type = input("Enter the discount type (percentage/fixed): ")
discount_value = float(input("Enter the discount value: "))
if discount_type == "percentage":
    discount_amount = a * (discount_value / 100)
    final_price = a - discount_amount
elif discount_type == "fixed":
    discount_amount = discount_value
    final_price = a - discount_amount

print("The final price after applying the discount is:", final_price)
