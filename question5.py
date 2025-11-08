product_name = input("Enter the product name: ")
product_price = int(input("Enter the product price: "))

if product_price > 10000:
    discounted_price = (0.8 * product_price)
    print(f"The {product_name} now costs {discounted_price} after discount.")
elif 5000 <= product_price <= 10000:
    discounted_price = (0.9 * product_price)
    print(f"The {product_name} now costs {discounted_price} after discount.")
elif product_price < 5000:
    print("No discount")
    print(f"The {product_name} costs {product_price}.")
