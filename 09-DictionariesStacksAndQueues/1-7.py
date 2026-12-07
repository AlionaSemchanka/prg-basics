products={
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}
for key, value in products.items():
    print(f'{key}: {value}')
for value in products.items():
    total=sum(products.values())
print('the total number of products in the store: ', total)