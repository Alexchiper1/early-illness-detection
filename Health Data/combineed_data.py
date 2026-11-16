import pandas as pd

rhr = pd.read_csv("resting_heart_rate.csv")
hrv = pd.read_csv("hrv.csv")
rr = pd.read_csv("respiratory_rate.csv")
sleep = pd.read_csv("sleep.csv")
steps = pd.read_csv("steps.csv")
temp = pd.read_csv("wrist_temperature.csv")

for df in [rhr, hrv, rr, sleep, steps, temp]:
    df["source"] = (df["source"].str.replace("\u00a0", " ", regex=False).str.strip())

#date to datetime format
rhr["start_date"] = pd.to_datetime(rhr["start_date"], utc=True)
hrv["start_date"] = pd.to_datetime(hrv["start_date"], utc=True)
rr["start_date"] = pd.to_datetime(rr["start_date"], utc=True)
sleep["start_date"] = pd.to_datetime(sleep["start_date"], utc=True)
sleep["end_date"] = pd.to_datetime(sleep["end_date"], utc=True)
steps["start_date"] = pd.to_datetime(steps["start_date"], utc=True)
temp["start_date"] = pd.to_datetime(temp["start_date"], utc=True)