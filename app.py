
import os
import requests
import urllib3
from flask import Flask, request, jsonify

# Отключаем предупреждения о небезопасном соединении
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# ВАЖНО: Вставьте ваш токен вместо ВАШ_ТОКЕН_ЗДЕСЬ
BOT_TOKEN = "f9LHodD0cOLd4SgcadOC5pEqOADNFxRIUSfLfJ2I6HT6RWQ-H6mWMSDxKpp6g4sypiefto6pqttvHYkxYJUo"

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
        
        # Пытаемся получить имя автора комментария
        sender = message.get('sender', {})
        user_name = sender.get('name', sender.get('first_name', sender.get('username', 'Пользователь')))
        
        # Формируем спокойный текст с обращением по имени
        my_text = f"Ачинтья, на вашем канале новый комментарий от {user_name}:\n\n{text}"
        
        send_url = f"https://platform-api2.max.ru/messages?chat_id={YOUR_CHAT_ID}"
        headers = {"Authorization": BOT_TOKEN}
        payload = {"text": my_text}
        
        try:
            # Отправляем сообщение в MAX
            response = requests.post(send_url, headers=headers, json=payload, timeout=5, verify=False)
            return jsonify({
                "status": "ok", 
                "max_status": response.status_code, 
                "max_body": response.text
            }), 200
        except Exception as e:
            return jsonify({"status": "error", "error": str(e)}), 200
            
    return jsonify({"status": "ignored"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
