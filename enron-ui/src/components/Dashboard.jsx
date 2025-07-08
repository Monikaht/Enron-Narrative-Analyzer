import React, { useEffect, useState } from 'react';
import {
  LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid,
  BarChart, Bar, Legend, ResponsiveContainer,
} from 'recharts';

export default function Dashboard() {
  const [timelineData, setTimelineData] = useState([]);
  const [sendersData, setSendersData] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/email-timeline')
      .then(res => res.json())
      .then(data => setTimelineData(data))
      .catch(err => console.error('Timeline fetch error:', err));

    fetch('http://localhost:8000/top-senders')
      .then(res => res.json())
      .then(data => setSendersData(data))
      .catch(err => console.error('Sender fetch error:', err));
  }, []);

  return (
    <div className="p-4 space-y-10 bg-gray-50 min-h-screen">
      <h1 className="text-2xl font-bold text-center">📊 Email Dashboard</h1>

      {/* Email Timeline */}
      <div className="bg-white shadow-md p-4 rounded">
        <h2 className="text-lg font-semibold mb-2">📈 Email Timeline</h2>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={timelineData}>
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <CartesianGrid stroke="#e5e7eb" />
            <Line type="monotone" dataKey="count" stroke="#6366f1" />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Top Senders */}
      <div className="bg-white shadow-md p-4 rounded">
        <h2 className="text-lg font-semibold mb-2">📬 Top Senders</h2>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={sendersData}>
            <XAxis dataKey="sender" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="count" fill="#60a5fa" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
