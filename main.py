import os
from dotenv import load_dotenv
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def main():
    load_dotenv()
    msg = MIMEMultipart()
    msg["From"] = "arseniy.merinow@yandex.by"
    msg["To"] = "arseniy.merinow@yandex.by"
    msg["Subject"] = "Тестовое письмо"
    completed_modules =["Пайтон Введение","Пайтон введение. Продолжение"]
    processed_modules =["Основы Пайтона","Командная строка","Github"]
    time = "2 года"
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_modules}! Сейчас я работаю над модулями {processed_modules}. Обучение мне нравится, я получил море знаний!"
    if not completed_modules:
        text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {processed_modules}. Пока что я улучшаю свои навыки и узнаю много нового!"
    msg.attach(MIMEText(text, "plain"))
    server = smtplib.SMTP_SSL('smtp.yandex.com:465')
    email = "arseniy.merinow@yandex.by"
    password = os.getenv("PASSWORD")
    server.login(email, password)
    server.sendmail(msg["From"], msg["To"],  msg.as_string())
    server.quit()


if __name__ == '__main__':
    main()
