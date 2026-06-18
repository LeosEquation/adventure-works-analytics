import pandas as pd


def add_calendar_features(df):

    df = df.copy()

    df["Year"] = df["Date"].dt.year

    df["Quarter"] = df["Date"].dt.quarter

    df["MonthNumber"] = df["Date"].dt.month

    df["Month"] = df["Date"].dt.month_name()

    df["WeekdayNumber"] = df["Date"].dt.weekday + 1

    df["Weekday"] = df["Date"].dt.day_name()

    df["IsWeekend"] = (
        df["Date"].dt.weekday >= 5
    )

    return df