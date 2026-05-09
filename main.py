from src.fetch_weather import fetch_weather
from src.alerts import generate_alerts
from src.visualization import create_chart
from src.report_generator import generate_report
from src.dashboard import show_dashboard

# Fetch weather data
weather_df = fetch_weather()

# Generate alerts
alerts = generate_alerts(weather_df)

# Show dashboard
show_dashboard(weather_df, alerts)

# Create chart
create_chart(weather_df)

# Generate CSV report
generate_report(weather_df)

print("✅ Project Executed Successfully")