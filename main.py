
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.validation import validate_data
from src.database import save_to_database
from src.analysis import run_sales_analysis
from src.visualization import create_visualizations
# 1. Extract
df = extract_data("data/raw/sales_data.csv")

# 2. Transform
df = transform_data(df)

# 3. Validate
validate_data(df)

# 4. Save CSV
load_data(df, "data/processed/sales_processed.csv")

# 5. Save SQL database
save_to_database(df)

print("\nETL PIPELINE COMPLETED!")
print("Total Sales:", df["total_sales"].sum())
# 6. SQL Sales Analysis
run_sales_analysis()
# Step 7: Create visualizations
create_visualizations()