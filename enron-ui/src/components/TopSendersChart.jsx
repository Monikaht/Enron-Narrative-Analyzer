import React from "react";

const TopSendersChart = () => {
  return (
    <div>
      <h2 className="text-xl font-semibold mb-2">Top 20 Email Senders</h2>
      <img src="http://localhost:8000/top-senders" alt="Top Senders Chart" className="w-full" />
    </div>
  );
};

export default TopSendersChart;
