few_shots = [
    {
        "Question": "How many total white t shirts are there?",
        "SQLQuery": """
        SELECT SUM(stock_quantity) AS "Total White T-Shirts"
        FROM t_shirts
        WHERE color = 'White'   
        """,
        "Answer": "There are X white t-shirts available in total."
    },
    {
        "Question": "Which brand has the highest stock?",
        "SQLQuery": """
        SELECT brand, SUM(stock_quantity) AS "Total Stock"
        FROM t_shirts
        GROUP BY brand
        ORDER BY "Total Stock" DESC
        LIMIT 1
        """,
        "Answer": "The brand with the highest stock is X."
    },
    {
        "Question": "What is the total inventory value?",
        "SQLQuery": """
        SELECT SUM(price * stock_quantity) AS "Total Inventory Value"
        FROM t_shirts
        """,
        "Answer": "The total inventory value is X."
    },
    {
        "Question": "How much revenue will Levi's generate after discounts?",
        "SQLQuery": """
        SELECT SUM(
            t.price * t.stock_quantity * (100 - COALESCE(d.pct_discount, 0)) / 100
        ) AS "Projected Revenue"
        FROM t_shirts t
        LEFT JOIN discounts d ON t.t_shirt_id = d.t_shirt_id
        WHERE t.brand = 'Levi'
        """,
        "Answer": "Levi's total revenue after discounts is X."
    },
    {
        "Question": "What is the average price of Nike t-shirts?",
        "SQLQuery": """
        SELECT AVG(price) AS "Average Price"
        FROM t_shirts
        WHERE brand = 'Nike'
        """,
        "Answer": "The average price of a Nike t-shirt is X."
    },
    {
        "Question": "List all brands and their current discounts.",
        "SQLQuery": """
        SELECT DISTINCT t.brand, COALESCE(d.pct_discount, 0) AS "Discount Percentage"
        FROM t_shirts t
        LEFT JOIN discounts d ON t.t_shirt_id = d.t_shirt_id
        ORDER BY t.brand
        """,
        "Answer": "Here are the brands and their current discount rates."
    },
    {
        "Question": "Which brand has the highest inventory value after discounts?",
        "SQLQuery": """
        SELECT t.brand, 
               SUM(t.price * t.stock_quantity * (100 - COALESCE(d.pct_discount, 0)) / 100) AS "Discounted Value"
        FROM t_shirts t
        LEFT JOIN discounts d ON t.t_shirt_id = d.t_shirt_id
        GROUP BY t.brand
        ORDER BY "Discounted Value" DESC
        LIMIT 1
        """,
        "Answer": "The brand with the highest discounted inventory value is X."
    },
    {
        "Question": "Show me items with low stock (less than 10 units).",
        "SQLQuery": """
        SELECT brand, color, size, stock_quantity AS "Remaining Units"
        FROM t_shirts
        WHERE stock_quantity < 10 AND stock_quantity > 0
        """,
        "Answer": "Here are the items that are running low on stock."
    },
    {
        "Question": "Which t-shirt has the highest discount percentage?",
        "SQLQuery": """
        SELECT t.brand, t.color, t.size, d.pct_discount AS "Max Discount"
        FROM t_shirts t
        JOIN discounts d ON t.t_shirt_id = d.t_shirt_id
        ORDER BY d.pct_discount DESC
        LIMIT 1
        """,
        "Answer": "The t-shirt with the highest discount is X."
    },
    {
        "Question": "How many Nike t-shirts are available in size L?",
        "SQLQuery": """
        SELECT SUM(stock_quantity) AS "Nike L Stock"
        FROM t_shirts
        WHERE brand = 'Nike'
          AND size = 'L'
        """,
        "Answer": "There are X Nike t-shirts available in size L."
    },
    {
        "Question": "What sizes are available for each brand?",
        "SQLQuery": """
        SELECT brand,
               ARRAY_AGG(DISTINCT size ORDER BY size) AS "Available Sizes"
        FROM t_shirts
        GROUP BY brand
        """,
        "Answer": "Here are the available sizes for each brand."
    },
    {
        "Question": "Which t-shirts are currently out of stock?",
        "SQLQuery": """
        SELECT brand, color, size, stock_quantity AS "Stock Level"
        FROM t_shirts
        WHERE stock_quantity = 0
        """,
        "Answer": "These t-shirts are currently out of stock."
    }
]