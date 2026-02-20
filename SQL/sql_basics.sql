-- Tabla: sales(id, sale_date, category, region, amount)
-- categories: electronics, books, sports
-- regions: north, south, east, west


Select * FROM sales

Select sale_date, category, amount FROM sales

Select * From sales Where amount <= 50

Select * From sales Where category = 'electronic' AND amount <= 100

Select * FROM sales Where region IN ('north', 'west')

Select * FROM sales Where category LIKE 'ELEC%'

Select * FROM sales ORDER BY AMOUNT Desc;