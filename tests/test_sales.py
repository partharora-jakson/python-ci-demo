from src.sales import (
    calculate_max_sales,
    calculate_total_sales,
    calculate_average_sales,
    calculate_sales_count
)
 
 
def test_calculate_total_sales():
    sales = [100, 200, 300]
 
    assert calculate_total_sales(sales) == 600
 
 
def test_calculate_average_sales():
    sales = [100, 200, 300]
 
    assert calculate_average_sales(sales) == 200
 
 
def test_calculate_sales_count():
    sales = [100, 200, 300]
 
    assert calculate_sales_count(sales) == 3
 
 
def test_empty_sales():
    sales = []
 
    assert calculate_total_sales(sales) == 0
    assert calculate_average_sales(sales) == 0
    assert calculate_sales_count(sales) == 0

def test_calculate_max_sales():
    sales = [100, 200, 300]
    assert calculate_max_sales(sales) == 300
    