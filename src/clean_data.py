import pandas as pd

def clean_sales_data(input_path, output_path):
    # carrega os dados
    df = pd.read_csv(input_path, parse_dates=["Date"])

    # remove linhas com valores nulos
    df.dropna(inplace=True)

    # converte colunas para o tipo correto (ex: datas)
    # df["Date"] = pd.to_datetime(df["Date"])

    # filtrar outliers (ex: vendas com valores negativos)
    df = df[df["Weekly_Sales"] > 0]

    # salva os dados processados
    # df.to_csv(output_path, index=False)

    # converte 'Holiday_Flag' para booleano (opcional)
    df['Holiday_Flag'] = df['Holiday_Flag'].astype(bool)

    # salva os dados processados
    df.to_csv(output_path, index=False)

    print("Dados processados com sucesso!")

# uso
clean_sales_data("data/raw/retail_sales.csv", "data/processed/sales_clean.csv")