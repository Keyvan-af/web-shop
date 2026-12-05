class Product:
    def __init__(self, sku, name, price):
        if not sku:
            raise ValueError("sku is required")
        self.sku = sku
        self.name = name
        self.price = price
        
    def find_by_name(products, text):
        return [p for p in products if text.lower() in p.name.lower()]
        
    def total(prices):
        """Return the sum of a sequence of prices (0 for an empty sequence)."""
        return sum(prices)

    def apply_discount(price, percent):
        percent = max(min(percent, 100), 0)  # Ensure percent is not greater than 100
        return price * (100 - percent) / 100 

    def add_tax(price, rate=0.15):
        return price * (1 + rate)  # feature: add tax to price, default rate is 20%

    def search_by_name(products, text):
        return [p for p in products if text.lower() in p.name.lower()]

def add_tax(price, rate=0.25):
    return price * (1 + rate)

def apply_coupon(price):
    return max(price - 5, 0) 
p1 = Product(sku="2", name="apple", price="3000")
print(p1.price)

def sort_by_price(products):
    return sorted(products, key=lambda p: p.price)

def in_stock(stock, sku):
    return stock.get(sku, 0) > 0

def format_price(price):
    return f"{price:,} Toman"

def list_names(products):
    return [p.name for p in products]

def count_products(products):
    return len(products)

def low_stock(stock, limit=5):
    return [sku for sku, qty in stock.items() if qty < limit]
  
def out_of_stock(stock):
    return [sku for sku, qty in stock.items() if qty == 0]
