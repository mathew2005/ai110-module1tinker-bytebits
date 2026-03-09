# Models for ByteBites app backend:
# - Customer: Manages customer data with name and purchase history for user verification.
# - Item: Represents sellable food items with name, price, category, and popularity rating.
# - Collection: Handles the full catalog of items, supporting addition, removal, and category-based filtering.
# - Transaction: Groups selected items into a single purchase and computes the total cost.

from typing import List

class Customer:
    def __init__(self, name: str):
        self.name = name
        self.purchaseHistory: List[Transaction] = []

    def addPurchase(self, transaction):
        self.purchaseHistory.append(transaction)

    def getHistory(self) -> List:
        return self.purchaseHistory

    def isRealUser(self) -> bool:
        return len(self.purchaseHistory) > 0

    def getTotalSpent(self) -> float:
        return sum(transaction.getTotalCost() for transaction in self.purchaseHistory)


class Item:
    def __init__(self, name: str, price: float, category: str, popularityRating: int):
        self.name = name
        self.price = price
        self.category = category
        self.popularityRating = popularityRating

    def setPrice(self, newPrice: float):
        self.price = newPrice


class Collection:
    def __init__(self):
        self.items: List[Item] = []

    def addItem(self, item: Item):
        self.items.append(item)

    def removeItem(self, item: Item):
        if item in self.items:
            self.items.remove(item)

    def filterByCategory(self, category: str) -> List[Item]:
        return [item for item in self.items if item.category == category]

    def getAllItems(self) -> List[Item]:
        return self.items

    def filterByPriceRange(self, minPrice: float, maxPrice: float) -> List[Item]:
        return [item for item in self.items if minPrice <= item.price <= maxPrice]

    def filterByPopularity(self, minRating: int) -> List[Item]:
        return [item for item in self.items if item.popularityRating >= minRating]

    def sortByPrice(self, ascending: bool = True) -> List[Item]:
        return sorted(self.items, key=lambda item: item.price, reverse=not ascending)

    def sortByPopularity(self, ascending: bool = True) -> List[Item]:
        return sorted(self.items, key=lambda item: item.popularityRating, reverse=not ascending)

    def sortByName(self, ascending: bool = True) -> List[Item]:
        return sorted(self.items, key=lambda item: item.name, reverse=not ascending)

    def getTotalValue(self) -> float:
        return sum(item.price for item in self.items)


class Transaction:
    def __init__(self):
        self.selectedItems: List[Item] = []

    def addItem(self, item: Item):
        self.selectedItems.append(item)

    def removeItem(self, item: Item):
        if item in self.selectedItems:
            self.selectedItems.remove(item)

    def getTotalCost(self) -> float:
        return sum(item.price for item in self.selectedItems)


if __name__ == "__main__":
    # Create sample items
    burger = Item("Spicy Burger", 8.99, "Main", 9)
    soda = Item("Large Soda", 2.50, "Drinks", 7)
    dessert = Item("Ice Cream", 4.00, "Desserts", 8)

    # Create collection and add items
    menu = Collection()
    menu.addItem(burger)
    menu.addItem(soda)
    menu.addItem(dessert)

    # Sort menu by price (ascending)
    sorted_menu = menu.sortByPrice()
    print("Menu sorted by price:")
    for item in sorted_menu:
        print(f"- {item.name}: ${item.price}")

    # Filter by category "Drinks"
    drinks = menu.filterByCategory("Drinks")
    print("\nDrinks:")
    for item in drinks:
        print(f"- {item.name}")

    # Create transaction and add items
    order = Transaction()
    order.addItem(burger)
    order.addItem(soda)
    total = order.getTotalCost()
    print(f"\nOrder total: ${total}")

    # Create customer and add purchase
    customer = Customer("Alice")
    customer.addPurchase(order)
    spent = customer.getTotalSpent()
    print(f"Customer {customer.name} total spent: ${spent}")
