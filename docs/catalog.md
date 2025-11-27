# Catalog Snapshot

## Product Categories

The Northwind catalog is organized into 8 main product categories:

### 1. **Beverages**
- Soft drinks, juices, mineral water, iced tea
- Premium juices and exotic beverages
- Wine and alcoholic beverages
- Example Products: Chai, Chang, Chartreuse verte

### 2. **Condiments**
- Sauces, vinegars, spreads, seasonings
- Dressings and marinades
- Spice blends and specialty seasonings
- Example Products: Aniseed Syrup, Chef Anton's Cajun Seasoning

### 3. **Confections**
- Candies, chocolates, desserts
- Sweet treats and specialty candies
- Baked goods and pastries
- Example Products: NuNuCa Nuß-Nougat-Creme, Gumbär Gummibärchen

### 4. **Dairy Products**
- Milk, cheese, butter
- Yogurt and cream products
- Premium dairy selections
- Example Products: Queso Cabrales, Emmental Schmid

### 5. **Grains/Cereals**
- Rice, pasta, flour, grains
- Cereal products and starches
- Specialty grain blends
- Example Products: Gnocchi di nonna Alice, Gustaf's Knäckebröd

### 6. **Meat/Poultry**
- Fresh and processed meats
- Chicken, beef, pork, lamb
- Specialty meat products
- Example Products: Thüringer Rostbratwurst, Manjimup Dried Apples

### 7. **Produce**
- Fresh vegetables and fruits
- Organic produce
- Seasonal items
- Example Products: Escargots de Bourgogne, Tourtière

### 8. **Seafood**
- Fish and shellfish
- Fresh and frozen options
- Premium seafood selections
- Example Products: Côte de Blaye, Northwoods Cranberry Sauce

## Product Mapping

All products in the Northwind database are mapped to these 8 categories via the `Products` table:
- `CategoryID`: Unique category identifier (1-8)
- `CategoryName`: Category name
- `ProductName`: Individual product names

## Seasonal Availability

- **Summer (Jun-Aug):** Beverages, Condiments, Produce
- **Winter (Dec-Feb):** Dairy, Confections, Meat/Poultry
- **Year-round:** Grains/Cereals, Seafood
