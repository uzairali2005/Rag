# RAG Chatbot on WhatsApp: Class Tutorial

Ask questions on WhatsApp and get answers from a restaurant knowledge base, searched with ChromaDB. These steps are for Debian/Ubuntu (Intel/AMD).

## What is RAG?

RAG (Retrieval-Augmented Generation) means finding the right text in your own documents first, then using it to answer. This project does the **retrieval** part: it replies with the matching text and does not use an AI model to rewrite it.

## How It Works

1. `ingest.py` splits the knowledge base into chunks, one per topic.
2. ChromaDB turns each chunk into an embedding (numbers that represent meaning) and stores it.
3. You send `!ask your question` on WhatsApp.
4. `bot.js` passes the question to `app.py`.
5. ChromaDB finds the 2 closest chunks, and the bot sends them back.

## Project Files

| File | Purpose |
|---|---|
| `spice_garden_knowledge_base.md` | The knowledge source (a fictional restaurant) |
| `ingest.py` | Stores the chunks in ChromaDB |
| `query.py` | Tests the search in the terminal |
| `app.py` | Local search server |
| `bot.js` | WhatsApp Web bot |

## Step 1: Pull the Project

Replace `YOUR_REPO_URL` with the repository link.

```bash
sudo apt update
sudo apt install -y git
git clone https://github.com/uzairali2005/Rag rag
cd rag
```

Already cloned it? Run `git pull` inside the folder instead.

## Step 2: Set Up Python and ChromaDB

```bash
sudo apt install -y python3 python3-venv python3-pip curl wget
python3 -m venv venv
source venv/bin/activate
pip install chromadb "tokenizers<1.0"
```

## Step 3: Load the Knowledge Base

```bash
python ingest.py
```

Expected output: `Stored 44 chunks`. The first run downloads a small model, so you need internet.

## Step 4: Test the Search

```bash
python query.py
```

Ask `What time do you close on Friday?`. You will see the 3 closest chunks. Type `exit` to stop.

## Step 5: Install Google Chrome

```bash
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt install -y ./google-chrome-stable_current_amd64.deb
```

## Step 6: Install Node.js

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | bash
source ~/.nvm/nvm.sh
nvm install --lts
```

## Step 7: Install the WhatsApp Library

```bash
PUPPETEER_SKIP_DOWNLOAD=true npm install --allow-remote=all https://github.com/wwebjs/whatsapp-web.js/archive/38eb45b2759450cc6fccb6a7a3f2cbc3bdb87db2.tar.gz qrcode-terminal
```

This installs a specific unreleased version, because the normal release may not show the QR code.

## Step 8: Run the Chatbot

Terminal 1 (inside the `rag` folder):

```bash
source venv/bin/activate
python app.py
```

Terminal 2 (inside the `rag` folder):

```bash
node bot.js
```

On your phone, open WhatsApp, go to **Linked devices**, tap **Link a device** and scan the QR code. Wait for `Bot is ready!`.

## Step 9: Ask Questions

Send these to your "Message yourself" chat:

- `!ask How much is the delivery fee?`
- `!ask Do you accept Easypaisa?`
- `!ask Can I cancel my order?`

Press `Ctrl+C` in both terminals to stop.

## Troubleshooting

| Problem | Fix |
|---|---|
| `externally-managed-environment` | Run `source venv/bin/activate` first |
| `No module named chromadb` | Activate `venv`, then run `pip install chromadb "tokenizers<1.0"` |
| `node: command not found` | Run `source ~/.nvm/nvm.sh` |
| Bot says it could not search | Check that `python app.py` is still running |
| Knowledge base was edited | Delete the `chroma_db` folder, run `ingest.py` again and restart `app.py` |

## Safety Notes

- `whatsapp-web.js` is unofficial, so WhatsApp may block the account. Use a spare number if possible.
- Anyone who sends `!ask` to the linked account gets a reply while the bot is running.
- Never upload `.wwebjs_auth/`. It holds your WhatsApp login.
