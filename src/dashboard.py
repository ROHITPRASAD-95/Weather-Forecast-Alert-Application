from IPython.display import display, HTML

def show_dashboard(df, alerts):

    display(HTML("""

    <h1 style='color:#1E90FF;text-align:center;'>
    🌦️ Weather Forecast Dashboard
    </h1>

    """))

    display(df.head())

    for alert in alerts:

        display(HTML(f"""

        <div style="
        background:#ffcccc;
        padding:15px;
        margin:10px;
        border-left:8px solid red;
        border-radius:10px;">

        <h3>{alert}</h3>

        </div>

        """))