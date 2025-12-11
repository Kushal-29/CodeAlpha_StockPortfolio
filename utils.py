# utils.py

def is_valid_stock(name, stock_list):
    return name.upper() in stock_list

def is_valid_quantity(q):
    return q.isdigit() and int(q) > 0
