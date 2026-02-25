import pandas as pd

def extract_city_state(df):

    df = df.dropna(subset=["Purchase Address"])
    df["City"] = df["Purchase Address"].apply(
        lambda x: str(x).split(",")[1].strip()
        if "," in str(x) else None
    )

    df["State"] = df["Purchase Address"].apply(
        lambda x: str(x).split(",")[2].split(" ")[1]
        if "," in str(x) else None
    )
    return df
    
def create_zone(df):
    df["zone"] = df["City"] + " (" + df["State"] + ")"
    return df


def prepare_data(df):
    df = extract_city_state(df)
    df = create_zone(df)
    df["Quantity Ordered"] = pd.to_numeric(
        df["Quantity Ordered"],
        errors="coerce"
    )
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )
    df["month"] = df["Order Date"].dt.month

    df = df.dropna()

    return df