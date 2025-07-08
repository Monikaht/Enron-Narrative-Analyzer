import React, { useEffect, useState } from 'react';

const TopSenders = () => {
  const [imageUrl, setImageUrl] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/top-senders')  // Updated to localhost
      .then(response => response.blob())
      .then(imageBlob => {
        const imageObjectURL = URL.createObjectURL(imageBlob);
        setImageUrl(imageObjectURL);
      })
      .catch(error => console.error("Error fetching image:", error));
  }, []);

  return (
    <div>
      <h2>Top Senders</h2>
      {imageUrl ? (
        <img
          src={imageUrl}
          alt="Top Senders Chart"
          style={{ maxWidth: '100%', height: 'auto', border: '1px solid #ccc', padding: '10px', borderRadius: '8px' }}
        />
      ) : (
        <p>Loading chart...</p>
      )}
    </div>
  );
};

export default TopSenders;
