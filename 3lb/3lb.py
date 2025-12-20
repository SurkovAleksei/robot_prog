'''А, Г, В, Б, Г
Вариант A: Gmail (через SMTP/IMAP с App Password)
Вариант Г: Письмо с вложением и HTML-форматированием
Вариант В: Чтение данных из JSON-файла
Вариант Б: Поиск непрочитанных писем за последние 24 часа
Вариант Г: Переслать письмо другому адресату
smtplib email imaplib python-dotenv

'''
import smtplib
import os
import imaplib
import json
import datetime

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from platform import python_version
#A Gmail (через SMTP/IMAP с App Password)
passw = 'ngze dbbe yfnd hpjx'
email = 'surkovalex01@gmail.com'
letter = """
From: surkovalex01@gmail.com
To: surkovalex01@gmail.com
Subject: Важно!
Content-Type: text/plain; charset="UTF-8";

Привет!"""
letter = letter.encode("UTF-8")
#print(letter)
server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login(email, passw)
server.sendmail(email, email, letter)
server.quit()

#Г: Письмо с вложением и HTML-форматированием
text = '1q1q1'
html = '<html><head></head><body><p>'+text+'</p></body></html>'
letter = f"""Content-Type: text/html; charset="UTF-8"
From: surkovalex01@gmail.com
To: surkovalex01@gmail.com
Subject: HTML письмо
{html}"""

server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login(email, passw)
server.sendmail(email, email, letter.encode('utf-8'))
server.quit()

#В: Чтение данных из JSON-файла
with open('data.json', 'r') as f:
    data = json.load(f)

text = data['text']

html = '<html><head></head><body><p>'+text+'</p></body></html>'
letter = f"""Content-Type: text/html; charset="UTF-8"
From: surkovalex01@gmail.com
To: surkovalex01@gmail.com
Subject: HTML письмо
{data}"""

server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login(email, passw)
server.sendmail(email, email, letter.encode('utf-8'))
server.quit()

#Б: Поиск непрочитанных писем за последние 24 часа
imap = imaplib.IMAP4_SSL('imap.gmail.com', 993)
imap.login(email, passw)
imap.select('INBOX')

date = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%d-%b-%Y")
status, result = imap.search(None, f'(UNSEEN SINCE "{date}")')

ids = result[0].split()
print(f"Непрочитанных за сутки: {len(ids)}")

#Г: Переслать письмо другому адресату
# последнее переслать
status, data = imap.fetch(ids[-1], '(RFC822)')

new_to = 'mestersurkov@yandex.ru'

letter = f"""Content-Type: text/plain; charset=utf-8
From: {email}
To: {new_to}
Subject: Пересланное письмо
ID письма: {ids[-1]}
"""
server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login(email, passw)
server.sendmail(email, new_to, letter.encode('utf-8'))
server.quit()