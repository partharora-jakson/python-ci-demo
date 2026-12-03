def calculate_total_sales(sales):
    return sum(sales)
 
 
def calculate_average_sales(sales):
    if not sales:
        return 0
 
    return sum(sales) / len(sales)
 
 
def calculate_sales_count(sales):
    return len(sales)

def calculate_max_sales(sales):
    if not sales:
        return 0
    return max(sales)