import React, { useEffect, useState } from 'react';

const EmailTimeline = () => {
  const [imageUrl, setImageUrl] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/email-timeline')
      .then(response => response.blob())
      .then(blob => {
        const url = URL.createObjectURL(blob);
        setImageUrl(url);
      })
      .catch(error => console.error('Error fetching email timeline:', error));
  }, []);

  return (
    <div>
      <h2>Email Timeline</h2>
      {imageUrl ? <img src={imageUrl} alt="Email Timeline" style={{ maxWidth: '100%' }} /> : <p>Loading...</p>}
    </div>
  );
};

export default EmailTimeline;
