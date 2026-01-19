import plotly.express as px

def spending_timeline(df):
    df = df.sort_values("date")

    fig = px.line(
        df,
        x="date",
        y="total",
        markers=True
    )

    fig.update_layout(
        title="Spending Over Time",
        xaxis_title="Date",
        yaxis_title="Amount"
    )

    return fig
