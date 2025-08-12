import pandas as pd

def analyze_sales(df):
    # estatísticas descritivas
    print(df[["Weekly_Sales", "Temperature", "Fuel_Price"]].describe())

    # filtro por condições (ex: top 10 vendas por loja)
    sales_by_store = df.groupby("Store")["Weekly_Sales"].sum().sort_values(ascending=False).head(10)

    # média de vendas em feriados vs. não feriados
    holiday_sales = df.groupby("Holiday_Flag")["Weekly_Sales"].mean()

    # correlação entre variáveis
    correlation_matrix = df[['Weekly_Sales', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment']].corr()

    return {
        "sales_by_store": sales_by_store,
        "holiday_sales": holiday_sales,
        "correlation_matrix": correlation_matrix
    }


# carrega os dados limpos
df = pd.read_csv("data/processed/sales_clean.csv")
results = analyze_sales(df)


# Salva resultados
results['sales_by_store'].to_csv("outputs/relatorios/top_stores.csv")
results['correlation_matrix'].to_csv("outputs/relatorios/correlation.csv")