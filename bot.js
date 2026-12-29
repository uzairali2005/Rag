// Connects to WhatsApp Web and answers messages that start with !ask
const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

const client = new Client({
  authStrategy: new LocalAuth(), // remembers your login
  puppeteer: { executablePath: "/usr/bin/google-chrome-stable" }, // use installed Chrome
});

client.on("qr", (qr) => {
  console.log("Scan this QR code with WhatsApp on your phone:");
  qrcode.generate(qr, { small: true });
});

client.on("ready", () => console.log("Bot is ready!"));

client.on("message_create", async (msg) => {
  // Ignore everything except !ask, so your normal chats are not answered
  if (!msg.body.toLowerCase().startsWith("!ask ")) return;

  const question = msg.body.slice(5).trim();
  try {
    const res = await fetch("http://127.0.0.1:8000", {
      method: "POST",
      body: question,
    });
    if (!res.ok) throw new Error("Search server error " + res.status);
    await msg.reply(await res.text());
  } catch (error) {
    console.error(error);
    await msg.reply("Sorry, I could not search the document right now.");
  }
});

client.initialize();