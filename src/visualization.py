import matplotlib.pyplot as plt

def create_chart(df):

    plt.figure(figsize=(12,5))

    plt.plot(
        df["Time"],
        df["Temperature"],
        marker='o'
    )

    plt.xticks(rotation=90)

    plt.title("24-Hour Temperature Forecast")

    plt.xlabel("Time")
    plt.ylabel("Temperature °C")

    plt.tight_layout()

    plt.savefig("outputs/forecast_chart.png")

    print("✅ Chart Saved")