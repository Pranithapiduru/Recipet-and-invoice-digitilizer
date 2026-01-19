import plotly.express as px

def merchant_spending_pie(df):
    pie_df = df.groupby("merchant", as_index=False)["total"].sum()

    fig = px.pie(
        pie_df,
        names="merchant",
        values="total",
        hole=0.45
    )

    fig.update_traces(textinfo="percent+label")
    fig.update_layout(title="Spending by Merchant")

    return fig
