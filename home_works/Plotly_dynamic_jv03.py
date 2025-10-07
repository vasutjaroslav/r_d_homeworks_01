import pandas as pd
import dash
from dash import dcc, html, Input, Output
import plotly.graph_objs as go

# Načtení dat
df = pd.read_csv("datasets/cnc_mill_tool_wear/experiment_01.csv")
df["čas"] = df.index  # simulovaný čas

# Dostupné osy pro výběr
osy = ["X1", "Y1", "Z1", "S1", "M1"]
default_osa = "Y1"

# Inicializace Dash aplikace
app = dash.Dash(__name__)
app.title = "Dynamický proud v čase"

# Layout aplikace
app.layout = html.Div([
    html.H2("Dynamický průběh proudu v čase", style={"textAlign": "center"}),

    html.Div([
        html.Label("Vyber osu:", style={"marginRight": "10px"}),
        dcc.Dropdown(
            id="vyber-osa",
            options=[{"label": osa, "value": osa} for osa in osy],
            value=default_osa,
            clearable=False,
            style={"width": "200px"}
        )
    ], style={"display": "flex", "justifyContent": "center", "marginBottom": "20px"}),

    dcc.Graph(id="graf-proudu"),

    dcc.Interval(
        id="interval-update",
        interval=1000,  # 1 sekunda
        n_intervals=0
    )
])

# Callback pro aktualizaci grafu
@app.callback(
    Output("graf-proudu", "figure"),
    Input("interval-update", "n_intervals"),
    Input("vyber-osa", "value")
)

def update_graph(n, osa):
    max_index = min(n, len(df))
    data_slice = df.iloc[:max_index]
    sloupec = f"{osa}_CurrentFeedback"

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=data_slice["čas"],
        y=data_slice[sloupec],
        mode="lines+markers",
        line=dict(color="cyan"),
        name=f"Proud {osa}"
    ))
    fig.update_layout(
        xaxis_title="Čas (index)",
        yaxis_title=f"{sloupec}",
        template="plotly_dark",
        margin=dict(l=40, r=40, t=40, b=40)
    )

    return fig

# Spuštění aplikace
if __name__ == "__main__":
    app.run(debug=True)