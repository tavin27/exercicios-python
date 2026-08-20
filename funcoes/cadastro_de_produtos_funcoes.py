stock = []

def add_product(name, price, quantity):
   product = {"Name": name,"Price": price, "Quantity": quantity}
   stock.append(product)

def list_stock():
    for item in stock:
        print(item)


add_product("Mouse", 50.00, 5)
add_product("Veja", 10.00, 10)

list_stock()