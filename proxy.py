import os
import time
import requests
from datetime import datetime

# Thông tin Telegram API
TOKEN = '8875373427:AAHU9IKlMeKaOxM-2QDzm2OTTZexM-Uk050'
CHAT_ID = '-8485910088'
TELEGRAM_API_URL = f'https://api.telegram.org/bot{TOKEN}/sendDocument'

# URL của file proxy cần kiểm tra
url = "https://deewpn.com/proxy.txt"

# Biến lưu nội dung file trước đó
previous_content = None

while True:
    try:
        # Tải nội dung hiện tại của file từ URL
        response = requests.get(url)
        current_content = response.text
        lines = len(current_content.split('\n'))
        # Kiểm tra sự thay đổi nội dung
        if previous_content is None:
            previous_content = current_content
        elif previous_content != current_content:
            # Tạo file với nội dung mới và tên timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            new_file_name = f"proxy_{timestamp}.txt"
            with open(new_file_name, 'w') as file:
                file.write(current_content)
            with open('proxy.txt', 'w') as file:
                file.write(current_content)
            # Gửi file qua Telegram
            with open(new_file_name, 'rb') as new_file:
                data = {
                    'chat_id': CHAT_ID,
                    'caption': f"File proxy name: {new_file_name}\nNumber of proxies: {lines}\nTime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                }
                files = {'document': new_file}
                telegram_response = requests.post(TELEGRAM_API_URL, data=data, files=files)

            # Kiểm tra phản hồi từ Telegram API
            if telegram_response.status_code == 200:
                print("File sent successfully.")
            else:
                print("Failed to send file:", telegram_response.text)

            # Cập nhật nội dung đã gửi và xóa file tạm
            previous_content = current_content
            os.remove(new_file_name)

        # Kiểm tra lại mỗi phút
        time.sleep(5)
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
