import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
import requests

# ---------------- CONFIG ----------------
API_URL = "http://127.0.0.1:8000/sales/"

app = dash.Dash(__name__)
app.title = "E-Commerce Sales Dashboard"


# ---------------- STYLES ----------------
CARD_STYLE = {
    "padding": "20px",
    "borderRadius": "12px",
    "backgroundColor": "#ffffff",
    "boxShadow": "0px 4px 12px rgba(0,0,0,0.1)",
    "width": "45%",
    "textAlign": "center",
    "fontSize": "18px",
}

TITLE_STYLE = {
    "textAlign": "center",
    "marginBottom": "30px"
}


# ---------------- LOAD DATA ----------------
def load_sales():
    response = requests.get(API_URL)
    df = pd.DataFrame(response.json())

    if df.empty:
        return df

    # Clean & normalize data
    df["category"] = df["category"].astype(str).str.strip().str.title()
    df = df[df["category"] != "String"]

    df["sale_date"] = pd.to_datetime(df["sale_date"])
    df["revenue"] = df["price"] * df["quantity"]

    return df


# ---------------- LAYOUT ----------------
app.layout = html.Div(
    style={"padding": "30px", "fontFamily": "Arial", "backgroundColor": "#f4f6f9"},
    children=[

        html.H1("📊 E-Commerce Sales Dashboard", style=TITLE_STYLE),

        dcc.Interval(id="refresh", interval=5 * 1000, n_intervals=0),

        # KPI Cards
        html.Div(
            style={
                "display": "flex",
                "justifyContent": "space-between",
                "marginBottom": "40px"
            },
            children=[
                html.Div(id="total-revenue", style=CARD_STYLE),
                html.Div(id="total-items", style=CARD_STYLE),
            ]
        ),

        # Charts
        dcc.Graph(id="bar-chart"),
        dcc.Graph(id="pie-chart"),
        dcc.Graph(id="line-chart"),
    ]
)


# ---------------- CALLBACK ----------------
@app.callback(
    [
        Output("total-revenue", "children"),
        Output("total-items", "children"),
        Output("bar-chart", "figure"),
        Output("pie-chart", "figure"),
        Output("line-chart", "figure"),
    ],
    Input("refresh", "n_intervals"),
)
def update_dashboard(_):

    df = load_sales()
    empty_fig = px.scatter(title="No data available")

    if df.empty:
        return (
            html.Div([html.Div("💰 Total Revenue"), html.B("₹0")]),
            html.Div([html.Div("📦 Total Items Sold"), html.B("0")]),
            empty_fig,
            empty_fig,
            empty_fig,
        )

    total_revenue = df["revenue"].sum()
    total_items = df["quantity"].sum()

    # Bar Chart: Quantity by Category
    bar_fig = px.bar(
        df,
        x="category",
        y="quantity",
        color="category",
        title="📦 Quantity Sold by Category"
    )
    bar_fig.update_layout(showlegend=False)

    # Pie Chart: Product Contribution
    pie_fig = px.pie(
        df,
        names="product_name",
        values="quantity",
        title="🧩 Product Contribution"
    )

    # Line Chart: Revenue Trend
    line_fig = px.line(
        df,
        x="sale_date",
        y="revenue",
        markers=True,
        title="📈 Revenue Trend Over Time"
    )

    return (
        html.Div([
            html.Div("💰 Total Revenue"),
            html.B(f"₹{total_revenue:,.2f}")
        ]),
        html.Div([
            html.Div("📦 Total Items Sold"),
            html.B(f"{total_items}")
        ]),
        bar_fig,
        pie_fig,
        line_fig,
    )


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
