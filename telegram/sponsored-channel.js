// Official Telegram MTProxybot Tag integration
require('dotenv').config();
const tag = process.env.SPONSORED_TAG;
if (tag) {
  console.log(`[+] Sponsored Channel Tag configured: ${tag}`);
  console.log(`[!] Note: Telegram controls the visibility of sponsored channels.`);
} else {
  console.log(`[-] No sponsored channel tag configured.`);
}
