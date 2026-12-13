const express = require('express');
const path = require('path');
const cors = require('cors');
const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

app.get('/api/status', (req, res) => {
  res.json({
    servers: [
      { country: 'Singapore', flag: '🇸🇬', status: 'Online', cpu: '12%', ram: '45MB' },
      { country: 'USA', flag: '🇺🇸', status: 'Online', cpu: '8%', ram: '40MB' },
      { country: 'Canada', flag: '🇨🇦', status: 'Online', cpu: '15%', ram: '50MB' }
    ]
  });
});
module.exports = app;
