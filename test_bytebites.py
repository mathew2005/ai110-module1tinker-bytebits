from models import Customer, Item, Collection, Transaction

# Fixtures for common test data
def burger():
    return Item("Spicy Burger", 10.00, "Main", 9)

def soda():
    return Item("Large Soda", 5.00, "Drinks", 7)

def dessert():
    return Item("Ice Cream", 4.00, "Desserts", 8)

# Logic Test (Happy Path): Verify that adding multiple items calculates the correct total.
def test_calculate_total_with_multiple_items():
    order = Transaction()
    order.addItem(burger())
    order.addItem(soda())
    assert order.getTotalCost() == 15.00

# Edge Case: Verify that an empty transaction returns a total of 0.
def test_order_total_is_zero_when_empty():
    order = Transaction()
    assert order.getTotalCost() == 0.00

# Logic Test: Verify that filtering by "Drinks" returns only items in that category.
def test_filter_drinks_category():
    menu = Collection()
    menu.addItem(burger())
    menu.addItem(soda())
    menu.addItem(dessert())
    drinks = menu.filterByCategory("Drinks")
    assert len(drinks) == 1
    assert drinks[0].name == "Large Soda"