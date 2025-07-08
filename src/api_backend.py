from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi import Request
from pydantic import BaseModel
import matplotlib.pyplot as plt
import io
from visualization.email_timeline import draw_email_timeline
from visualization.top_senders import draw_top_senders
from visualization.email_network_graph import draw_email_network
from visualization.email_sentiment_heatmap import draw_sentiment_heatmap
from visualization.entity_frequency import draw_top_entities
from stories.story_builder import build_story 

import os

app = FastAPI()

# Allow frontend (Vite or others) to access this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Common paths
DATA_PATH = "./data/cleaned/emails.csv"
data_path = "./data/cleaned/emails_tagged.csv"
CHARTS_DIR = "./charts"
os.makedirs(CHARTS_DIR, exist_ok=True)

@app.get("/email-timeline")
async def get_email_timeline_chart():
    try:
        output_path = os.path.join(CHARTS_DIR, "email_timeline.png")
        draw_email_timeline(DATA_PATH, output_path)
        return FileResponse(output_path, media_type="image/png")
    except Exception as e:
        return {"error": str(e)}

@app.get("/top-senders")
async def get_top_senders_chart():
    try:
        output_path = os.path.join(CHARTS_DIR, "top_senders.png")
        draw_top_senders(DATA_PATH, output_path)
        return FileResponse(output_path, media_type="image/png")
    except Exception as e:
        return {"error": str(e)}

@app.get("/email-network-graph")
async def get_email_network_graph():
    try:
        output_path = os.path.join(CHARTS_DIR, "email_network_graph.png")
        draw_email_network(DATA_PATH, output_path)
        return FileResponse(output_path, media_type="image/png")
    except Exception as e:
        return {"error": str(e)}

@app.get("/email-sentiment-heatmap")
async def get_sentiment_heatmap():
    try:
        output_path = os.path.join(CHARTS_DIR, "sentiment_heatmap.png")
        draw_sentiment_heatmap(data_path, output_path)
        return FileResponse(output_path, media_type="image/png")
    except Exception as e:
        return {"error": str(e)}
    
@app.get("/entity-frequency")
async def get_entity_frequency_chart():
    try:
        output_path = os.path.join(CHARTS_DIR, "entity_frequency.png")
        draw_top_entities(data_path, output_path)
        return FileResponse(output_path, media_type="image/png")
    except Exception as e:
        return {"error": str(e)}
    
class StoryRequest(BaseModel):
    keyword: str

@app.post("/generate_story")
async def generate_story(request: StoryRequest):
    result = build_story(request.keyword)
    return {"story": result}


