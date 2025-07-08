import React, { useEffect, useState } from 'react';

const EntityFrequency = () => {
  const [imageUrl, setImageUrl] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/entity-frequency')
      .then(response => response.blob())
      .then(blob => {
        const url = URL.createObjectURL(blob);
        setImageUrl(url);
      })
      .catch(error => console.error('Error fetching entity frequency chart:', error));
  }, []);

  return (
    <div>
      <h2>Entity Frequency</h2>
      {imageUrl ? <img src={imageUrl} alt="Entity Frequency Chart" style={{ maxWidth: '100%' }} /> : <p>Loading...</p>}
    </div>
  );
};

export default EntityFrequency;
