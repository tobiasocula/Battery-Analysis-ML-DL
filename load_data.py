import pandas as pd
from pathlib import Path

# change these according to the path of the data
BATTERY_OBSERVATIONS_PATH = Path.cwd() / "battery_observations.csv"
BATTERY_METADATA_PATH = Path.cwd() / "battery_metadata.csv"
TRAIN_BATTERIES_PATH = Path.cwd() / "train_batteries.csv"
VALIDATION_BATTERIES_PATH = Path.cwd() / "validation_batteries.csv"

# path where to store images produced by outputs (model-contruction code, model comparisons, etc.)
SAVE_MODEL_OUTPUT_IMAGE_PATH = Path.cwd() / "images"

# path of saved data (change accordingly if needed)
BASE_MODEL_PATH = Path.cwd() / "saves"

def load_data():

    df = pd.read_csv(BATTERY_OBSERVATIONS_PATH, index_col=0)
    meta = pd.read_csv(BATTERY_METADATA_PATH, index_col=0)
    df2 = df.join(meta[["climate_zone", "chemistry"]])
    df2 = df2.sort_values(["battery_id", "cycle_index"])
    df2 = df2.reset_index()
    meta = meta.reset_index()
    g = lambda x: int(x.split('-')[-1])
    df2["battery_id"] = df2["battery_id"].apply(g)
    meta["battery_id"] = meta["battery_id"].apply(g)
    battery_ids = list(set(df2["battery_id"]))
    materials = list(set(meta["chemistry"]))
    climate_zones = list(set(meta["climate_zone"]))
    labels = list(set(df2["degradation_status"]))

    train_labels = pd.read_csv(TRAIN_BATTERIES_PATH)["battery_id"].apply(g)
    val_labels = pd.read_csv(VALIDATION_BATTERIES_PATH)["battery_id"].apply(g)

    # for student
    train = df2[df2["battery_id"].isin(train_labels)]
    val = df2[df2["battery_id"].isin(val_labels)]

    train_ids = list(set(train_labels.values))
    val_ids = list(set(val_labels.values))

    return (
        battery_ids,
        climate_zones,
        materials,
        labels,
        train,
        val,
        train_ids,
        val_ids,
        df2
    )