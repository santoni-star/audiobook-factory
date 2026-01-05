#!/bin/bash

# 1. Залежності
pip install flask edge-tts

# 2. Папки
mkdir -p storage .n8n public

# 3. Запуск сервісів
python3 tts_app.py &
node server.js &

# 4. Налаштування n8n (працює в фоні для Telegram)
export N8N_PORT=5678
export N8N_BLOCK_FS_WRITE_ACCESS=false
export NODES_EXCLUDE="[]"
export N8N_USER_FOLDER=$(pwd)/.n8n

echo "Starting n8n engine..."
./node_modules/.bin/n8n start
