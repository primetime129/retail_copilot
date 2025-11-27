# KPI Definitions

## Average Order Value (AOV)

**Formula:**
```
AOV = SUM(UnitPrice * Quantity * (1 - Discount)) / COUNT(DISTINCT OrderID)
```

**Definition:** The average total value of orders placed during a specific period.

**Components:**
- `UnitPrice`: Price per unit of product
- `Quantity`: Number of units ordered
- `Discount`: Applied discount percentage (0-1)
- `OrderID`: Unique identifier for each order

**Use Case:** Measure average spending per transaction to assess order quality and purchasing behavior.

**Example:** During Winter Classics 1997, if total discounted revenue was $245,670 and there were 1,000 orders, AOV = $245.67

---

## Gross Margin

**Formula:**
```
GM = SUM((UnitPrice - CostOfGoods) * Quantity * (1 - Discount))
```

**Definition:** The total profit generated from sales after deducting cost of goods.

**Components:**
- `UnitPrice`: Selling price per unit
- `CostOfGoods`: Cost to acquire/produce the good
- `Quantity`: Number of units sold
- `Discount`: Applied discount percentage

**Cost Approximation:** If cost data is unavailable, use:
```
CostOfGoods ≈ 0.7 * UnitPrice
```
This assumes a 30% markup (70% cost baseline).

**Use Case:** Evaluate profitability by customer, product, or time period.

**Example:** Top customer Wolski Zajazd in 1997 generated margin of $48,392.15 using the 70% cost approximation.
