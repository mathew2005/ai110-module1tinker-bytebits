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
        +isVerified() bool
    }

    class Item {
        +String name
        +float price
        +String category
        +float popularityRating
    }

    class Collection {
        +List~Item~ items
        +addItem(item: Item) void
        +filterByCategory(category: String) List~Item~
    }

    class Transaction {
        +List~Item~ selectedItems
        +computeTotal() float
    }

    Customer "1" --> "many" Transaction : has
    Transaction "1" --> "many" Item : contains
    Collection "1" --> "many" Item : holds
```