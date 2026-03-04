Supply Chain & Inventory Analytics (ABC & Reorder Analysis)

    Project Overview
        This project implements an inventory analytics workflow combining ABC classification and reorder prioritization based on historical demand patterns.

    Goal
        Identify high-priority products for replenishment and support data-driven inventory management decisions.

    Tech Stack
        - Python  
        - SQL (SQLite)  
        - Git  

    Data Model
        Source data:
            - vw_order_enriched  
            - dim_products  

        Analytical views:
            - vw_product_demand_monthly  
            - vw_abc_products  

        Analytical outputs:
            - reorder_candidates_top20.csv  

    Pipeline
        1. Aggregate product demand by month  
        2. Calculate total revenue per product  
        3. Perform ABC classification using cumulative revenue share  
        4. Compute demand statistics (mean, standard deviation, volatility)  
        5. Build reorder priority score  
        6. Generate ranked reorder candidate list  

    Key Business Insights
        - High-revenue (A-class) products dominate reorder priorities.  
        - Demand volatility is a key risk driver for stockouts.  
        - Products with few active months but high sales require special attention.  

    Recommendations
        - Apply differentiated inventory strategies by ABC class.  
        - Increase safety stock for volatile high-demand products.  
        - Use reorder ranking as input for purchasing and planning.  

    How to run
        python python/00_test_db.py
        python python/01_apply_sql.py
        python python/02_check_abc.py
        python python/03_reorder_candidates.py

    Project Structure
        project-04-supply-chain-inventory/
        │
        ├── data/
        │   └── processed/
        ├── python/
        ├── sql/
        └── README.md

    What this project demonstrates
        - product-level demand aggregation
        - ABC classification
        - volatility-based prioritization
        - supply chain analytics logic
        - business-oriented scoring models

    Next Steps
        - integrate lead time and stock levels
        - simulate safety stock
        - build dashboard for inventory control