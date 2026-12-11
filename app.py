import os
import requests
import urllib3
from flask import Flask, request, jsonify

# Отключаем предупреждения о небезопасном соединении
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# ВАЖНО: Вставьте ваш токен вместо ВАШ_ТОКЕН_ЗДЕСЬ (оставьте кавычки!)
BOT_TOKEN = "f9LHodD0cOLd4SgcadOC5pEqOADNFxRIUSfLfJ2I6HT6RWQ-H6mWMSDxKpp6g4sypiefto6pqttvHYkxYJUo"

# ID канала "Уведомления Meu Cerrado"
YOUR_CHAT_ID = "-82255440942483"

@app.route('/', methods=['GET'])
def health():
    return "Bot is running", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if data.get('update_type') == 'comment_created':
        message = data.get('message', {})
        text = message.get('body', {}).get('text', 'Текст отсутствует')
        
        # Достаем готовую ссылку на комментарий, которую прислал MAX
        comment_url = message.get('url', '')
        
        link_text = ""
        if comment_url:
            link_text = f"\n\n🔗 Открыть: {comment_url}"
        
        # Формируем красивый текст
        my_text = f"Ачинтья, на вашем канале новый комментарий:\n\n{text}{link_text}"
        
        send_url = f"https://platform-api2.max.ru/messages?chat_id={YOUR_CHAT_ID}"
        headers = {"Authorization": BOT_TOKEN}
        payload = {"text": my_text}
        
        try:
            requests.post(send_url, headers=headers, json=payload, timeout=5, verify=False)
        except Exception as e:
            print(f"Error: {e}")
            
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
