price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}
for key, value in price_list.items():
    print(f"{key}: {value}")
for value in price_list.items():
    total=sum(price_list.values())
print("The total value of the products before the discount: ", total)
for key,value in price_list.items():
    new_value= value-value/10
    print(f'{key}: {new_value}')
    for new_value in price_list.items():
        total1=sum(new_value)
print(total1)