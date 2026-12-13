require('dotenv').config();
const fs = require('fs');
const countries = ['SG', 'US', 'CA'];
console.log("=== TELEGRAM PROXY LINKS ===");
countries.forEach(c => {
  const host = process.env[`${c}_HOST`];
  const port = process.env[`${c}_PROXY_PORT`] || 443;
  const secret = process.env[`${c}_SECRET`];
  if(host && secret) {
    console.log(`[${c}] tg://proxy?server=${host}&port=${port}&secret=${secret}`);
  } else {
    console.log(`[${c}] Missing config in .env`);
  }
});
