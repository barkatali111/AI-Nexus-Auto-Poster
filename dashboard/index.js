const express = require('express');
const app = require('./server');
const PORT = process.env.DASHBOARD_PORT || 3000;
app.listen(PORT, '127.0.0.1', () => {
  console.log(`Admin Dashboard securely running on http://127.0.0.1:${PORT}`);
});
