import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.dates import DateFormatter # Para formatar datas no gráfico
import matplotlib.dates as mdates

def plot_sales_analysis(df, start_date=None, end_date=None):
    """
    Plota vendas semanais com filtro por período.

    Parâmetros:
        df: DataFrame com os dados.
        start_date (str): Data inicial no formato 'YYYY-MM-DD' (opcional).
        end_date (str): Data final no formato 'YYYY-MM-DD' (opcional).
    """
    # Filtra por período se as datas forem fornecidas
    if start_date and end_date:
        mask = (df['Date'] >= start_date) & (df['Date'] <= end_date)
        df_filtered = df.loc[mask]
    else:
        df_filtered = df  # Usa todos os dados se não houver filtro

    # Configura o gráfico
    plt.figure(figsize=(15, 6))
    sns.set_style("whitegrid") # Fundo com grid
    # barplot ou lineplot
    sns.lineplot(
        data=df_filtered,
        x='Date',
        y='Weekly_Sales',
        # hue='Store',  # Opcional: remove se quiser apenas a soma total
        estimator='sum',
        errorbar=None
    )

    # Formata o eixo X para mostrar datas de forma legível
    plt.gca().xaxis.set_major_formatter(DateFormatter('%d-%m-%Y'))  # Formato DD-MM-AAAA
    # Mostra uma label a cada 2 semanas (ou ajuste conforme necessidade)
    plt.gca().xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    plt.xticks(
        rotation=45,
        fontsize=10,
        ha='right' # alinhamento horizontal
    )
    plt.title(f'Vendas Semanais ({start_date} a {end_date})' if start_date else 'Vendas Semanais (Todo o Período)')
    plt.tight_layout()

    # Salva o gráfico
    if start_date and end_date:
        plt.savefig(f"outputs/graficos/vendas_semanais_filtradas_{start_date}_{end_date}.png")
    else:
        plt.savefig("outputs/graficos/vendas_totais.png")
    plt.close()

    # gráfico 2: impacto de feriados nas vendas
    plt.figure(figsize=(12,6))
    sns.boxplot(data=df, x="Holiday_Flag", y="Weekly_Sales")

    plt.title("Vendas em feriados vs. não feriados")
    plt.savefig("outputs/graficos/impacto_feriados.png", dpi=300)
    plt.close()

    # gráfico 3: corelação entre variáveis
    plt.figure(figsize=(12,6))
    sns.heatmap(
        df[['Weekly_Sales',
            'Temperature',
            'Fuel_Price',
            'CPI',
            'Unemployment']]
            .corr(), annot=True, cmap="coolwarm")

    plt.title("Correlação entre Variáveis")
    plt.savefig("outputs/graficos/correlacao.png", dpi=300)
    plt.close()

# uso
df = pd.read_csv("data/processed/sales_clean.csv")
plot_sales_analysis(df)