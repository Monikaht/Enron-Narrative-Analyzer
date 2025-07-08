import streamlit as st
import io
import os
import pandas as pd
from src.visualization import (
    topic_barchart,
    email_timeline,
    entity_frequency,
    email_sentiment_heatmap,
    animated_sentiment_trend,
    wordcloud_by_sender,
    keyword_trend,
    email_network_graph,
    top_senders
)
from src.stories import story_builder
from dotenv import load_dotenv
load_dotenv()

# Set page config immediately
st.set_page_config(page_title="📊 Enron Analyzer Dashboard", layout="wide")

# Dark mode toggle in sidebar
with st.sidebar:
    st.title("Settings")
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False
    if st.button("🌓 Toggle Dark Mode"):
        st.session_state.dark_mode = not st.session_state.dark_mode

# Apply dark or light theme styling
if st.session_state.dark_mode:
    st.markdown("""
        <style>
        .stApp { background-color: #1e1e1e; color: #f0f0f0; }
        .stTextInput > div > div > input, .stTextArea > div > textarea {
            background-color: #2e2e2e !important;
            color: #f0f0f0 !important;
            border: 1px solid #555 !important;
        }
        .stButton>button {
            background-color: #333 !important;
            color: #fff !important;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp { background-color: #f7f9fb; color: #222; }
        </style>
    """, unsafe_allow_html=True)

st.title("💼 MailNetX - Email Network Exploration Engine")
st.markdown("Explore visual insights from the Enron email dataset")
st.markdown("Choose a category to begin:")

# --- Network & Communication Patterns ---
with st.expander("📡 Network & Communication Patterns"):
    cols = st.columns(2)
    if cols[0].button("👥 Top Senders Network"):
        buf = io.BytesIO()
        top_senders.draw_top_senders("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        st.image(buf, caption="Top 30 People Email Exchange Network")

    if cols[1].button("📬 Real Email Exchange Graph"):
        buf = io.BytesIO()
        email_network_graph.draw_email_network("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        st.image(buf)



# --- Topic & Trends Analysis ---
with st.expander("📚 Topic & Trends Analysis"):
    cols = st.columns(2)
    if cols[0].button("📈 Email Timeline"):
        buf = io.BytesIO()
        email_timeline.draw_email_timeline("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        st.image(buf)

    if cols[1].button("🏷️ Entity Frequency Chart"):
        buf = io.BytesIO()
        entity_frequency.draw_top_entities("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        st.image(buf)

# --- Sentiment Insights ---
with st.expander("🧠 Sentiment Insights"):
    cols = st.columns(2)
    if cols[0].button("🧭 Sentiment Heatmap"):
        buf = io.BytesIO()
        email_sentiment_heatmap.draw_sentiment_heatmap("data/cleaned/emails_tagged.csv", save_path=buf)
        buf.seek(0)
        st.image(buf)

    if cols[1].button("📽️ Animated Sentiment"):
        animated_sentiment_trend.draw_sentiment_gif("data/cleaned/emails_tagged.csv", output_path="sentiment.gif")
        st.image("sentiment.gif")

# --- Word Cloud & Keyword Trends ---
with st.expander("☁️ Word Cloud & Keyword Trends"):
    sender = st.text_input("Enter sender email", key="sender_input")
    if st.button("☁️ Generate Word Cloud"):
        buf = wordcloud_by_sender.draw_wordcloud_by_sender("data/cleaned/emails_tagged.csv", sender)
        if buf:
            st.image(buf, use_container_width=True)
        else:
            st.warning("No emails found or empty text for the selected sender.")

    keywords = st.text_input("Enter keywords", key="keyword_input")
    if st.button("📊 Keyword Trend Over Time"):
        keyword_list = [k.strip() for k in keywords.split(",") if k.strip()]
        buf = io.BytesIO()
        keyword_trend.draw_keyword_trend_area_chart("data/cleaned/emails_tagged.csv", keyword_list, buf)
        buf.seek(0)
        st.image(buf, use_container_width=True)


#---narrative summary
st.subheader("📖 Narrative Summary")
keyword = st.text_input("Enter a topic keyword")
if st.button("📖 Generate Email Story"):
    story = story_builder.build_story("data/cleaned/emails_tagged.csv", keyword)
    st.text_area("Generated Story", story, height=400)

