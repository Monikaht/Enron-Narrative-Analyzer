import React, { useEffect, useState } from 'react';

const EmailSentimentHeatmap = () => {
  const [imageUrl, setImageUrl] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/email-sentiment-heatmap')
      .then(response => response.blob())
      .then(blob => {
        const url = URL.createObjectURL(blob);
        setImageUrl(url);
      })
      .catch(error => console.error('Error fetching sentiment heatmap:', error));
  }, []);

  return (
    <div>
      <h2>Email Sentiment Heatmap</h2>
      {imageUrl ? <img src={imageUrl} alt="Email Sentiment Heatmap" style={{ maxWidth: '100%' }} /> : <p>Loading...</p>}
    </div>
  );
};

export default EmailSentimentHeatmap;
