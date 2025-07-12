#!/usr/bin/env python3

import sqlite3
import pandas as pd
import sys

conn = sqlite3.connect(sys.argv[1])

def do_files(run, alpha):
    print(f"Processing run {run} at alpha {alpha}")
    df1 = pd.read_csv(f"out-{alpha}/output_mean_acts_{run}_{alpha}.csv")
    df2 = pd.read_csv(f"out-{alpha}/output_sd_acts_{run}_{alpha}.csv")
    df3 = pd.read_csv(f"out-{alpha}/output_median_acts_{run}_{alpha}.csv")
    df4 = pd.read_csv(f"out-{alpha}/output_n_performers_{run}_{alpha}.csv")
    df1.to_sql("mean_acts", conn, if_exists="append", index=False)
    df2.to_sql("sd_acts", conn, if_exists="append", index=False)
    df3.to_sql("median_acts", conn, if_exists="append", index=False)
    df4.to_sql("n_performers", conn, if_exists="append", index=False)

for i in range(0, sys.argv[2]):
    do_files(i, sys.argv[3])
