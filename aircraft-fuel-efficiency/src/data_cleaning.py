import pandas as pd

def load_and_clean_data(path="../data/aircraft_fuel_efficiency_wiki.csv"):
    """Load dataset and clean fuel burn values."""
    df = pd.read_csv(path)

    # Extract numeric values
    df["FuelBurn_kg_per_km"] = df["Fuel burn"].str.extract(r"([\d\.]+)").astype(float)
    df["FuelPerSeat_L_per_100km"] = df["Fuel per seat"].str.extract(r"([\d\.]+)").astype(float)

    # Derived metric
    df["FuelBurn_perSeat_per1000km"] = (df["FuelBurn_kg_per_km"] * 1000) / df["Seats"]

    # Drop missing values
    df = df.dropna(subset=["FuelBurn_kg_per_km", "FuelPerSeat_L_per_100km", "Seats"])
    return df
