import React, { useEffect, useState } from 'react';

const EmailNetworkGraph = () => {
  const [imageUrl, setImageUrl] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/email-network-graph')
      .then(response => response.blob())
      .then(blob => {
        const url = URL.createObjectURL(blob);
        setImageUrl(url);
      })
      .catch(error => console.error('Error fetching email network graph:', error));
  }, []);

  return (
    <div>
      <h2>Email Network Graph</h2>
      {imageUrl ? <img src={imageUrl} alt="Email Network Graph" style={{ maxWidth: '100%' }} /> : <p>Loading...</p>}
    </div>
  );
};

export default EmailNetworkGraph;
