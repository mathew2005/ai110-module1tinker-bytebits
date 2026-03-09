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
