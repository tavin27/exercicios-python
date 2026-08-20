

products = [{"Name": "Rice 5kg", "Price": 25.00, "Category": "Food"},
{"Name" : "Dish Soap", "Price": 2.50, "Category": "Cleaning"},
{"Name" : "Bean 1kg", "Price": 9.00, "Category": "Food"},
{"Name" : "Fabric Softener", "Price": 18.00, "Category": "Cleaning"},
{"Name" : " Chocolate", "Price" : 6.00, "Category" : "Candy"},
{"Name" : "Washing Powder", "Price" : 22.00, "Category" : "Cleaning"}]

mapped_filtered_products = [ {**product, "Price" : product["Price"] * 1.10 } if product["Category"] == "Food" else {**product,"Price" : product["Price"] * 1.05}
    for product in products
    if product["Category"] != "Candy"

]

for product in mapped_filtered_products:
    print(f"Nome: {product['Name']} | Preço: R$ {product['Price']:.2f} | Categoria: {product['Category']}")

