import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# ВАЖНО: Вставьте ваш токен вместо ВАШ_ТОКЕН_ЗДЕСЬ
BOT_TOKEN = "f9LHodD0cOLd4SgcadOC5pEqOADNFxRIUSfLfJ2I6HT6RWQ-H6mWMSDxKpp6g4sypiefto6pqttvHYkxYJUo"

# ID канала для уведомлений (уже вписан правильный)
YOUR_CHAT_ID = "-81259143206291"

@app.route('/', methods=['GET'])
def health():
    return "Bot is running", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if data.get('update_type') == 'comment_created':
        message = data.get('message', {})
        text = message.get('body', {}).get('text', 'Новый комментарий')
        
        send_url = f"https://platform-api2.max.ru/messages?chat_id={YOUR_CHAT_ID}"
        headers = {"Authorization": BOT_TOKEN}
        payload = {"text": f"💬 Новый комментарий: {text}"}
        
        try:
            response = requests.post(send_url, headers=headers, json=payload, timeout=5)
            print(f"ОТВЕТ ОТ MAX: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"ОШИБКА: {e}")
            
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
