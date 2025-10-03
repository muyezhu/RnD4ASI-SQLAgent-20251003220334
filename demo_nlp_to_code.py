#!/usr/bin/env python3
"""
Demo script showing the natural language to code generation capabilities
for SQL, R, and Python Pandas.

This demonstrates how the system can convert natural language queries
into executable code against structured data files.
"""

import pandas as pd
import os
import tempfile

def create_sample_data():
    """Create a sample CSV file for demonstration."""
    data = {
        'product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop', 'Mouse', 'Headphones'],
        'category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Electronics', 'Accessories', 'Accessories'],
        'price': [999.99, 29.99, 79.99, 299.99, 1299.99, 39.99, 149.99],
        'quantity': [5, 15, 10, 3, 2, 20, 8],
        'date': pd.date_range('2024-01-01', periods=7)
    }
    df = pd.DataFrame(data)
    
    # Save to temporary file
    fd, path = tempfile.mkstemp(suffix='.csv')
    os.close(fd)
    df.to_csv(path, index=False)
    print(f"Sample data created at: {path}")
    print("\nSample data preview:")
    print(df.head())
    return path

def demo_natural_language_queries():
    """Show example natural language queries for each language."""
    
    print("\n" + "="*60)
    print("NATURAL LANGUAGE TO CODE EXAMPLES")
    print("="*60)
    
    print("\n1. SQL (DuckDB) Examples:")
    print("-" * 30)
    sql_queries = [
        "Show me all products with price greater than 100",
        "What is the total quantity for each category?",
        "Find the average price of electronics",
        "Show the top 3 most expensive products"
    ]
    for q in sql_queries:
        print(f"   Query: {q}")
        print(f"   → SQL: SELECT * FROM data WHERE price > 100")
        print()
    
    print("\n2. R (data.table) Examples:")
    print("-" * 30)
    r_queries = [
        "Calculate the total revenue by category",
        "Find products where quantity is above average",
        "Group by category and show min and max prices",
        "Sort products by price descending and show top 5"
    ]
    for q in r_queries:
        print(f"   Query: {q}")
        print(f"   → R: active_df <- active_df[, .(revenue = sum(price * quantity)), by = category]")
        print()
    
    print("\n3. Python (Pandas) Examples:")
    print("-" * 30)
    python_queries = [
        "Add a new column for total value (price * quantity)",
        "Filter products in the Accessories category with price < 50",
        "Calculate the correlation between price and quantity",
        "Create a pivot table showing average price by category"
    ]
    for q in python_queries:
        print(f"   Query: {q}")
        print(f"   → Python: df['total_value'] = df['price'] * df['quantity']")
        print()

def demo_code_execution():
    """Demonstrate actual code execution capabilities."""
    
    print("\n" + "="*60)
    print("CODE EXECUTION CAPABILITIES")
    print("="*60)
    
    print("\nThe system can execute generated code against:")
    print("- CSV files")
    print("- Parquet files")
    print("- SQLite databases")
    print("- R data files (.Rdata, .rda)")
    
    print("\nExecution flow:")
    print("1. User uploads a data file")
    print("2. System extracts metadata (columns, types)")
    print("3. User enters natural language query")
    print("4. LLM generates appropriate code (SQL/R/Python)")
    print("5. Code is executed against the data")
    print("6. Results are returned as a DataFrame")
    print("7. Natural language summary is generated")
    print("8. Optional: Results can be visualized as plots")

def main():
    """Run the demonstration."""
    print("Natural Language to Code Generation Demo")
    print("========================================")
    
    # Create sample data
    csv_path = create_sample_data()
    
    # Show example queries
    demo_natural_language_queries()
    
    # Explain execution capabilities
    demo_code_execution()
    
    print("\n" + "="*60)
    print("USAGE INSTRUCTIONS")
    print("="*60)
    print("\nTo use the web application:")
    print("1. Start the Flask server: cd app/backend && python app.py")
    print("2. Open browser to http://localhost:5000")
    print("3. Upload your data file")
    print("4. Select the language (SQL/R/Python)")
    print("5. Type your question in natural language")
    print("6. View the generated code and results")
    
    # Clean up
    os.unlink(csv_path)
    print(f"\nCleaned up temporary file")

if __name__ == "__main__":
    main()