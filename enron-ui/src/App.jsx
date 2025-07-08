// src/App.jsx
import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Home from './Home';
import Graphs from './Graphs';
import StoryBuilder from "./components/StoryBuilder";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/graphs" element={<Graphs />} />
      <Route path="/story" element={<StoryBuilder />} />
    </Routes>
  );
}

export default App;
