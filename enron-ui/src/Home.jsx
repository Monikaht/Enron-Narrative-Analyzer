import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const Home = () => {
  const navigate = useNavigate();
  const [darkMode, setDarkMode] = useState(true);
  const [language, setLanguage] = useState('EN');

  const toggleTheme = () => {
    setDarkMode(!darkMode);
  };

  const handleLanguageChange = () => {
    setLanguage(language === 'EN' ? 'FR' : 'EN'); // example toggle
  };

  const themeStyles = {
    backgroundColor: darkMode ? '#1e2126' : '#f5f5f5',
    color: darkMode ? 'white' : '#333',
    minHeight: '100vh',
    display: 'flex',
    flexDirection: 'column',
    justifyContent: 'center',
    alignItems: 'center',
    fontFamily: 'Georgia, serif',
    padding: '2rem',
    position: 'relative',
    transition: 'all 0.4s ease'
  };

  const topRightControls = {
    position: 'absolute',
    top: '20px',
    right: '20px',
    display: 'flex',
    gap: '10px'
  };

  const buttonStyle = {
    padding: '6px 12px',
    fontSize: '14px',
    cursor: 'pointer',
    borderRadius: '4px',
    border: '1px solid #ccc',
    backgroundColor: darkMode ? '#eee' : '#444',
    color: darkMode ? '#000' : '#fff'
  };

  const handleStart = () => {
    navigate('/graphs');
  };

  return (
    <div style={themeStyles}>
      {/* Top-right controls */}
      <div style={topRightControls}>
        <button style={buttonStyle}>Login</button>
        <button style={buttonStyle}>Settings</button>
        <button onClick={toggleTheme} style={buttonStyle}>
          {darkMode ? '☀️' : '🌙'}
        </button>
        <button onClick={handleLanguageChange} style={buttonStyle}>
          {language}
        </button>
      </div>

      {/* Main Title */}
      <h1 style={{ fontSize: '48px', fontWeight: 'bold', marginBottom: '0.3em' }}>
        MailNetX
      </h1>
      {/* Subtitle */}
      <h2 style={{
        fontSize: '22px',
        fontWeight: 'bold',
        opacity: 0.9,
        marginBottom: '1.5em',
        marginLeft: '10%'
      }}>
        Email Network Exploration Engine
      </h2>

      {/* Get Started Button */}
      <button
        onClick={handleStart}
        style={{
          padding: '12px 20px',
          fontSize: '16px',
          cursor: 'pointer',
          backgroundColor: darkMode ? '#fff' : '#333',
          color: darkMode ? '#000' : '#fff',
          border: '1px solid #ccc',
          borderRadius: '5px',
          transition: '0.3s ease'
        }}
      >
        Let's Get Started
      </button>
    </div>
  );
};

export default Home;
