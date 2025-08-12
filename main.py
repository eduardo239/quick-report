from src.clean_data import clean_sales_data
from src.analyze_data import analyze_sales
from src.visualize_data import plot_sales_analysis

import pandas as pd

# executa o pipeline completo
clean_sales_data("data/raw/retail_sales.csv", "data/processed/sales_clean.csv")
df = pd.read_csv("data/processed/sales_clean.csv")
analyze_sales(df)
plot_sales_analysis(df)
# plot_sales_analysis(df, start_date='2010-05-01', end_date='2010-08-01')
# plot_sales_analysis(df, start_date='2010-01-01', end_date='2010-10-31')

