import React, { useState } from 'react';
import EmailNetworkGraph from './components/EmailNetworkGraph';
import TopSenders from './components/TopSenders';
import EmailTimeline from './components/EmailTimeline';
import EntityFrequency from './components/EntityFrequency';
import EmailSentimentHeatmap from './components/EmailSentimentHeatmap';
import { useNavigate } from "react-router-dom"; 

const Graphs = () => {
  const [selectedGraph, setSelectedGraph] = useState(null);
  const navigate = useNavigate();

  const renderSelectedGraph = () => {
    switch (selectedGraph) {
      case 'network':
        return <EmailNetworkGraph />;
      case 'senders':
        return <TopSenders />;
      case 'timeline':
        return <EmailTimeline />;
      case 'entities':
        return <EntityFrequency />;
      case 'sentiment':
        return <EmailSentimentHeatmap />;
      default:
        return <p className="text-white mt-4">Please select a graph to view.</p>;
    }
  };

  return (
    <div style={{
      background: 'linear-gradient(to bottom right, #0f2027, #203a43, #2c5364)',
      minHeight: '100vh',
      padding: '40px',
      color: 'white',
      fontFamily: 'Arial, sans-serif',
    }}>
      <h1 style={{ textAlign: 'center', fontSize: '3rem', marginBottom: '20px' }}>MailNetX Graphs Dashboard</h1>
      
      <div style={{
        display: 'flex',
        justifyContent: 'center',
        flexWrap: 'wrap',
        gap: '20px',
        marginBottom: '30px'
      }}>
        <button onClick={() => setSelectedGraph('network')} className="graph-btn">Email Network</button>
        <button onClick={() => setSelectedGraph('senders')} className="graph-btn">Top Senders</button>
        <button onClick={() => setSelectedGraph('timeline')} className="graph-btn">Email Timeline</button>
        <button onClick={() => setSelectedGraph('entities')} className="graph-btn">Entity Frequency</button>
        <button onClick={() => setSelectedGraph('sentiment')} className="graph-btn">Sentiment Heatmap</button>
        <button onClick={() => navigate("/story")}>📚 Generate Story</button> 
      </div>

      <div style={{
        background: 'rgba(255,255,255,0.05)',
        borderRadius: '10px',
        padding: '20px',
        textAlign: 'center'
      }}>
        {renderSelectedGraph()}
      </div>
    </div>
  );
};

export default Graphs;
