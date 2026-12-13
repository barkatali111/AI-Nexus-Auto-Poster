const QRCode = require('qrcode');
require('dotenv').config();
const country = process.argv[2] || 'SG';
const host = process.env[`${country}_HOST`];
const secret = process.env[`${country}_SECRET`];
if(host && secret) {
  const link = `tg://proxy?server=${host}&port=443&secret=${secret}`;
  QRCode.toString(link, {type:'terminal'}, function (err, url) {
    console.log(`QR Code for ${country}:`);
    console.log(url);
  });
} else {
  console.log("Missing config in .env");
}
