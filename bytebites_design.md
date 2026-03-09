# Client Feature Request
1. Customer
2. Item
3. Collection
4. Transaction

```mermaid
classDiagram
    class Customer {
        +String name
        +List~Transaction~ purchaseHistory
        +addPurchase(transaction: Transaction) void
        +getHistory() List~Transaction~
        +isRealUser() bool
    }

    class Item {
        +String name
        +float price
        +String category
        +int popularityRating
        +setPrice(newPrice: float) void
    }

    class Collection {
        +List~Item~ items
        +addItem(item: Item) void
        +removeItem(item: Item) void
        +filterByCategory(category: String) List~Item~
        +getAllItems() List~Item~
    }

    class Transaction {
        +List~Item~ selectedItems
        +addItem(item: Item) void
        +removeItem(item: Item) void
        +getTotalCost() float
    }

    Customer "1" --> "many" Transaction : has
    Transaction "1" --> "many" Item : contains
    Collection "1" --> "many" Item : holds
```