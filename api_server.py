from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import io
import base64
import pandas as pd
from src.visualization import (
    top_senders,
    email_network_graph,
    email_timeline,
    entity_frequency,
    email_sentiment_heatmap,
    animated_sentiment_trend,
    wordcloud_by_sender,
    keyword_trend
)
from src.stories import story_builder

app = FastAPI()

# Allow frontend access from localhost
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CSV_PATH = "data/cleaned/emails_tagged.csv"

@app.get("/top-senders")
def get_top_senders():
    buf = io.BytesIO()
    top_senders.draw_top_senders(CSV_PATH, save_path=buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.get("/email-network")
def get_email_network():
    buf = io.BytesIO()
    email_network_graph.draw_email_network(CSV_PATH, save_path=buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.get("/email-timeline")
def get_email_timeline():
    df = pd.read_csv(CSV_PATH, parse_dates=["date"])
    df_grouped = df.groupby(df["date"].dt.to_period("M")).size().reset_index(name="count")
    df_grouped["date"] = df_grouped["date"].astype(str)
    return JSONResponse(content=df_grouped.to_dict(orient="records"))

@app.get("/entity-frequency")
def get_entity_frequency():
    buf = io.BytesIO()
    entity_frequency.draw_top_entities(CSV_PATH, save_path=buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.get("/sentiment-heatmap")
def get_sentiment_heatmap():
    buf = io.BytesIO()
    email_sentiment_heatmap.draw_sentiment_heatmap(CSV_PATH, save_path=buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.get("/sentiment-gif")
def get_sentiment_gif():
    animated_sentiment_trend.draw_sentiment_gif(CSV_PATH, output_path="sentiment.gif")
    with open("sentiment.gif", "rb") as f:
        return StreamingResponse(f, media_type="image/gif")

@app.get("/wordcloud")
def get_wordcloud(sender: str):
    buf = wordcloud_by_sender.draw_wordcloud_by_sender(CSV_PATH, sender)
    if buf:
        return StreamingResponse(buf, media_type="image/png")
    return JSONResponse(status_code=404, content={"message": "Sender not found"})

@app.get("/keyword-trend")
def get_keyword_trend(keywords: str):
    keyword_list = [k.strip() for k in keywords.split(",") if k.strip()]
    buf = io.BytesIO()
    keyword_trend.draw_keyword_trend_area_chart(CSV_PATH, keyword_list, buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.get("/story")
def get_story(keyword: str):
    story = story_builder.build_story(CSV_PATH, keyword)
    return {"story": story}
