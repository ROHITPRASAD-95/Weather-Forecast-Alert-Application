def generate_alerts(df):

    alerts = []

    if df["Temperature"].max() > 40:
        alerts.append("🔥 Heat Wave Alert")

    if df["Rain"].max() > 5:
        alerts.append("🌧️ Heavy Rain Alert")

    if df["Humidity"].mean() > 85:
        alerts.append("💧 High Humidity Alert")

    return alerts