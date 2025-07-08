import dash
from dash import dcc, html, Input, Output, State, ctx
import dash_bootstrap_components as dbc
import base64
import io
import plotly.graph_objects as go
import pandas as pd
from src.visualization import (
    top_senders,
    email_network_graph,
    entity_frequency,
    email_sentiment_heatmap,
    animated_sentiment_trend,
    wordcloud_by_sender,
    keyword_trend
)
from src.stories import story_builder

app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server

THEMES = {
    "light": dbc.themes.MINTY,
    "dark": dbc.themes.CYBORG
}

app.layout = html.Div([
    dcc.Store(id="theme-store", data="light"),

    html.Div(id="app-content")
])

def get_layout(theme_name):
    return dbc.Container([
        dbc.NavbarSimple(
            brand="\U0001F4BC MailNetX - Enron Visualizer",
            color="primary",
            dark=True,
            className="mb-4",
            children=[
                dbc.Button("Toggle Theme", id="toggle-theme", color="light", size="sm")
            ]
        ),

        dbc.Tabs(id='tabs', active_tab='network', children=[
            dbc.Tab(label='Network & Communication', tab_id='network'),
            dbc.Tab(label='Topic & Trends', tab_id='topics'),
            dbc.Tab(label='Sentiment Insights', tab_id='sentiment'),
            dbc.Tab(label='Word Clouds & Keywords', tab_id='wordcloud'),
            dbc.Tab(label='Narrative Summary', tab_id='story')
        ]),

        html.Div(id='tabs-content', className='p-4')
    ], fluid=True)

def fig_to_base64(fig_buf):
    encoded = base64.b64encode(fig_buf.getvalue()).decode()
    return f"data:image/png;base64,{encoded}"

@app.callback(Output('app-content', 'children'), Input('theme-store', 'data'))
def update_theme(theme):
    app.external_stylesheets = [THEMES[theme]]
    return get_layout(theme)

@app.callback(Output("theme-store", "data"), Input("toggle-theme", "n_clicks"), State("theme-store", "data"), prevent_initial_call=True)
def toggle_theme(n, current):
    return "dark" if current == "light" else "light"

@app.callback(Output('tabs-content', 'children'), [Input('tabs', 'active_tab')])
def render_content(tab):
    if tab == 'network':
        return dbc.Container([
            dbc.Row([
                dbc.Col(dbc.Button("\U0001F465 Top Senders Network", id="btn-senders", color="info", className="mb-2"), width=6),
                dbc.Col(dbc.Button("\U0001F4EC Real Email Exchange Graph", id="btn-network", color="secondary", className="mb-2"), width=6)
            ]),
            dbc.Row([
                dbc.Col(html.Img(id="img-network", style={"width": "80%", "display": "block", "margin": "auto"}))
            ])
        ])

    elif tab == 'topics':
        return dbc.Container([
            dbc.Row([
                dbc.Col(dbc.Button("\U0001F3F7 Entity Frequency Chart", id="btn-entities", color="warning", className="mb-2"), width=6)
            ]),
            dbc.Row([
                dbc.Col(dcc.Graph(id="plot-timeline", config={"displayModeBar": True}, style={"height": "500px"}))
            ])
        ])

    elif tab == 'sentiment':
        return dbc.Container([
            dbc.Row([
                dbc.Col(dbc.Button("\U0001F9ED Sentiment Heatmap", id="btn-heatmap", color="success", className="mb-2"), width=6),
                dbc.Col(dbc.Button("\U0001F3A5 Animated Sentiment", id="btn-anim", color="danger", className="mb-2"), width=6)
            ]),
            dbc.Row([
                dbc.Col(html.Img(id="img-sentiment", style={"width": "80%", "display": "block", "margin": "auto"}))
            ])
        ])

    elif tab == 'wordcloud':
        return dbc.Container([
            dbc.Row([
                dbc.Col(dbc.Input(id='input-sender', placeholder='Enter sender email', type='text'), width=8),
                dbc.Col(dbc.Button("\u2601\ufe0f Generate Word Cloud", id='btn-wordcloud', color='primary'), width=4)
            ], className='mb-3'),
            dbc.Row([
                dbc.Col(html.Img(id='img-wordcloud', style={"width": "80%", "display": "block", "margin": "auto"}))
            ]),
            html.Hr(),
            dbc.Row([
                dbc.Col(dbc.Input(id='input-keywords', placeholder='Enter keywords, comma-separated', type='text'), width=8),
                dbc.Col(dbc.Button("\U0001F4CA Keyword Trend Over Time", id='btn-keywords', color='info'), width=4)
            ], className='mb-3'),
            dbc.Row([
                dbc.Col(html.Img(id='img-keywords', style={"width": "80%", "display": "block", "margin": "auto"}))
            ])
        ])

    elif tab == 'story':
        return dbc.Container([
            dbc.Row([
                dbc.Col(dbc.Input(id='input-topic', placeholder='Enter a topic keyword', type='text'), width=9),
                dbc.Col(dbc.Button("\U0001F4D6 Generate Email Story", id='btn-story', color='secondary'), width=3)
            ], className='mb-3'),
            dbc.Row([
                dbc.Col(dcc.Textarea(id='output-story', style={'width': '100%', 'height': 300}))
            ])
        ])

@app.callback(Output("img-network", "src"), [Input("btn-senders", "n_clicks"), Input("btn-network", "n_clicks")])
def update_network(btn1, btn2):
    trigger = ctx.triggered_id
    if not trigger:
        return dash.no_update
    buf = io.BytesIO()
    if trigger == "btn-senders":
        top_senders.draw_top_senders("data/cleaned/emails_tagged.csv", save_path=buf)
    elif trigger == "btn-network":
        email_network_graph.draw_email_network("data/cleaned/emails_tagged.csv", save_path=buf)
    buf.seek(0)
    return fig_to_base64(buf)

@app.callback(Output("plot-timeline", "figure"), Input("tabs", "active_tab"))
def update_timeline(tab):
    if tab != "topics":
        return dash.no_update
    df = pd.read_csv("data/cleaned/emails_tagged.csv", parse_dates=["date"])
    df_grouped = df.groupby(df["date"].dt.to_period("M")).size().reset_index(name="count")
    df_grouped["date"] = df_grouped["date"].astype(str)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_grouped["date"], y=df_grouped["count"], mode="lines+markers", fill="tozeroy"))
    fig.update_layout(title="Email Volume Over Time", xaxis_title="Date", yaxis_title="Emails", template="plotly")
    return fig

@app.callback(Output("img-sentiment", "src"), [Input("btn-heatmap", "n_clicks"), Input("btn-anim", "n_clicks")])
def update_sentiment(btn1, btn2):
    trigger = ctx.triggered_id
    if not trigger:
        return dash.no_update
    if trigger == "btn-anim":
        animated_sentiment_trend.draw_sentiment_gif("data/cleaned/emails_tagged.csv", output_path="sentiment.gif")
        with open("sentiment.gif", "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        return f"data:image/gif;base64,{encoded}"
    else:
        buf = io.BytesIO()
        email_sentiment_heatmap.draw_sentiment_heatmap("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        return fig_to_base64(buf)

@app.callback(Output("img-wordcloud", "src"), [Input("btn-wordcloud", "n_clicks")], [State("input-sender", "value")])
def update_wordcloud(n, sender):
    if not n or not sender:
        return dash.no_update
    buf = wordcloud_by_sender.draw_wordcloud_by_sender("data/cleaned/emails_tagged.csv", sender)
    if buf:
        return fig_to_base64(buf)
    return None

@app.callback(Output("img-keywords", "src"), [Input("btn-keywords", "n_clicks")], [State("input-keywords", "value")])
def update_keywords(n, keywords):
    if not n or not keywords:
        return dash.no_update
    keyword_list = [k.strip() for k in keywords.split(',') if k.strip()]
    buf = io.BytesIO()
    keyword_trend.draw_keyword_trend_area_chart("data/cleaned/emails_tagged.csv", keyword_list, buf)
    buf.seek(0)
    return fig_to_base64(buf)

@app.callback(Output("output-story", "value"), [Input("btn-story", "n_clicks")], [State("input-topic", "value")])
def update_story(n, keyword):
    if not n or not keyword:
        return dash.no_update
    story = story_builder.build_story("data/cleaned/emails_tagged.csv", keyword)
    return story

if __name__ == '__main__':
    app.run(debug=True)
