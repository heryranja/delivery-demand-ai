import folium
from folium.plugins import HeatMap
import seaborn as sns
import matplotlib.pyplot as plt
def create_heatmap(demand_city):
    m = folium.Map(location=[37, -95], zoom_start=4)
    heat_data = [
        [
            row["coords"][0],
            row["coords"][1],
            row["Quantity Ordered"]
        ]
        for _, row in demand_city.iterrows()
    ]
    HeatMap(heat_data).add_to(m)
    return m

def plot_monthly_trend(df):

    products = [
        "ThinkPad Laptop",
        "AAA Batteries (4-pack)"
    ]

    df_filtered = df[df["Product"].isin(products)]

    demand = (
        df_filtered
        .groupby(["month", "Product"])["Quantity Ordered"]
        .sum()
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(10,5))

    sns.lineplot(
        data=demand,
        x="month",
        y="Quantity Ordered",
        hue="Product",
        marker="o",
        ax=ax
    )

    ax.set_title("PROGRESSION DU MOIS")
    ax.legend(title="Product")

    plt.tight_layout()

    return fig