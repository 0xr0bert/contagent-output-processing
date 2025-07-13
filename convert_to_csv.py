#!/usr/bin/env python3

import pandas as pd
import sys

run = sys.argv[1]
alpha = sys.argv[2]

df = pd.read_json(f"output_{run}.json.zst", compression="zstd")
df_beliefs = pd.read_json(f"beliefs_{run}.json")

def map_names(uuid):
    return df_beliefs.loc[df_beliefs["uuid"] == uuid].iloc[0]["name"]

df_mean_acts = pd.DataFrame.from_records(
    [ {map_names(k): v for k, v in e.items()} for e in df["mean_activations"] ]
)
df_mean_acts["run"] = run
df_mean_acts["alpha"] = alpha
df_mean_acts.to_csv(f"output_mean_acts_{run}_{alpha}.csv", index=True,index_label="day")

df_median_acts = pd.DataFrame.from_records(
    [ {map_names(k): v for k, v in e.items()} for e in df["median_activations"] ]
)
df_median_acts["run"] = run
df_median_acts["alpha"] = alpha
df_median_acts.to_csv(f"output_median_acts_{run}_{alpha}.csv", index=True,index_label="day")

df_sd_acts = pd.DataFrame.from_records(
    [ {map_names(k): v for k, v in e.items()} for e in df["sd_activations"] ]
)
df_sd_acts["run"] = run
df_sd_acts["alpha"] = alpha
df_sd_acts.to_csv(f"output_sd_acts_{run}_{alpha}.csv", index=True,index_label="day")

df_behaviours = pd.read_json("behaviours.json")

def map_behaviours(uuid):
    return df_behaviours.loc[df_behaviours["uuid"] == uuid].iloc[0]["name"]

df_n_performers = pd.DataFrame.from_records(
    [ {map_behaviours(k): v for k, v in e.items()} for e in df["n_performers"] ]
)
df_n_performers["run"] = run
df_n_performers["alpha"] = alpha
df_n_performers.to_csv(f"output_n_performers_{run}_{alpha}.csv", index=True,index_label="day")
