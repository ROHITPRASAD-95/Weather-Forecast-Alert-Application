def generate_report(df):

    df.to_csv(
        "reports/weather_report.csv",
        index=False
    )

    print("✅ Report Saved")