import React, { useState } from 'react';
import axios from 'axios';

const StoryBuilder = () => {
  const [keyword, setKeyword] = useState('');
  const [summary, setSummary] = useState('');
  const [highlight, setHighlight] = useState('');
  const [loading, setLoading] = useState(false);

  const splitParagraphs = (text) => {
    return text
      .split(/(?<=[.?!])\s+(?=[A-Z])/)
      .reduce((acc, sentence, i) => {
        const index = Math.floor(i / 15); // 15 sentences per paragraph
        if (!acc[index]) acc[index] = sentence;
        else acc[index] += " " + sentence;
        return acc;
      }, []);
  };

  const handleGenerate = async () => {
    setLoading(true);
    setSummary('');
    setHighlight('');
    try {
      const response = await axios.post('http://127.0.0.1:8000/generate_story', { keyword });
      const story = response.data.story;

      const paragraphs = splitParagraphs(story);
      const trimmedSummary = paragraphs.slice(0, 3).join('\n\n');
      const highlightText = story.split('\n').find(p => p.includes('**🧠 Highlights:**')) || '';

      setSummary(trimmedSummary);
      setHighlight(highlightText);
    } catch (error) {
      console.error('Error fetching story:', error);
      setSummary('❌ Failed to generate story. Please check the server.');
    } finally {
      setLoading(false);
    }
  };

  const speakText = (text) => {
    const synth = window.speechSynthesis;
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 1;
    utterance.pitch = 1;
    utterance.lang = 'en-US';
    synth.speak(utterance);
  };

  return (
    <div style={{ backgroundColor: '#0f172a', color: '#fff', minHeight: '100vh', padding: '2rem' }}>
      <h1 style={{ fontSize: '2rem', fontWeight: 'bold' }}>MailNetX - Story Generator</h1>

      <div style={{ marginTop: '1rem' }}>
        <input
          type="text"
          value={keyword}
          onChange={(e) => setKeyword(e.target.value)}
          placeholder="Enter keyword..."
          style={{ padding: '0.5rem', width: '300px', marginRight: '0.5rem' }}
        />
        <button
          onClick={handleGenerate}
          style={{ padding: '0.5rem 1rem', backgroundColor: '#1e3a8a', color: '#fff', border: 'none' }}
        >
          Generate Story
        </button>
      </div>

      {loading && (
        <div style={{ marginTop: '1rem', color: '#facc15' }}>
          ⏳ Generating story, please wait...
        </div>
      )}

      {summary && (
        <div style={{ backgroundColor: '#1e293b', padding: '1rem', marginTop: '1rem', borderRadius: '0.5rem' }}>
          <h2><strong>📌 Generated Summary for keyword</strong>: <em>{`*${keyword}*`}</em></h2>
          <p style={{ whiteSpace: 'pre-wrap', marginTop: '1rem' }}>{summary}</p>

          <button
            onClick={() => speakText(summary)}
            style={{
              marginTop: '1rem',
              padding: '10px 15px',
              backgroundColor: '#4ade80',
              color: 'white',
              border: 'none',
              borderRadius: '5px',
              cursor: 'pointer',
              fontWeight: 'bold'
            }}
          >
            🎧 Listen to Podcast
          </button>

          <button
            onClick={() => window.speechSynthesis.cancel()}
            style={{
              marginLeft: '1rem',
              marginTop: '1rem',
              padding: '10px 15px',
              backgroundColor: '#ef4444',
              color: 'white',
              border: 'none',
              borderRadius: '5px',
              cursor: 'pointer',
              fontWeight: 'bold'
            }}
          >
            ⏹ Stop
          </button>
        </div>
      )}

      {highlight && (
        <div style={{ backgroundColor: '#1e293b', padding: '1rem', marginTop: '1rem', borderRadius: '0.5rem' }}>
          <h3>🧠 Highlights</h3>
          <p>{highlight}</p>
        </div>
      )}
    </div>
  );
};

export default StoryBuilder;
