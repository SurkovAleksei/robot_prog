import json
import smtplib

data = {
    "from": "surkovalex01@gmail.com",
    "to": "surkovalex01@gmail.com",
    "text": "1q1q1"
}

with open('data.json', 'w') as f:
    json.dump(data, f)