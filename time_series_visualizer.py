import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

# Importar datos
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    index_col="date",
    parse_dates=True
)

# Limpiar datos eliminando el 2.5% más bajo y el 2.5% más alto
df = df[
    (df["value"] >= df["value"].quantile(0.025)) &
    (df["value"] <= df["value"].quantile(0.975))
]


def draw_line_plot():
    # Crear gráfico de línea
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(df.index, df["value"])

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.savefig("line_plot.png")

    return fig


def draw_bar_plot():
    # Copiar y preparar datos
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month_name()

    # Agrupar por año y mes
    df_bar = df_bar.groupby(["year", "month"])["value"].mean().unstack()

    # Ordenar los meses correctamente
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    df_bar = df_bar[month_order]

    # Crear gráfico de barras
    fig = df_bar.plot(kind="bar", figsize=(12, 8)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    fig.savefig("bar_plot.png")

    return fig


def draw_box_plot():
    # Preparar datos para boxplots
    df_box = df.copy()
    df_box.reset_index(inplace=True)

    df_box["year"] = [d.year for d in df_box.date]
    df_box["month"] = [d.strftime("%b") for d in df_box.date]
    df_box["month_num"] = [d.month for d in df_box.date]

    df_box = df_box.sort_values("month_num")

    # Crear figura con dos gráficos
    fig, axes = plt.subplots(1, 2, figsize=(20, 6))

    # Boxplot por año
    sns.boxplot(
        x="year",
        y="value",
        data=df_box,
        ax=axes[0]
    )

    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Boxplot por mes
    sns.boxplot(
        x="month",
        y="value",
        data=df_box,
        ax=axes[1]
    )

    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.savefig("box_plot.png")

    return fig
