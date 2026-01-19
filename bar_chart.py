import plotly.express as px

def merchant_spending_bar(df):
    bar_df = df.groupby("merchant", as_index=False)["total"].sum()

    fig = px.bar(
        bar_df,
        x="merchant",
        y="total",
        text="total"
    )

    fig.update_layout(
        title="Total Expenses per Merchant",
        xaxis_title="Merchant",
        yaxis_title="Amount"
    )

    return fig
